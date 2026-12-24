#!/usr/bin/env python3
"""Décortique une pub vidéo UGC, sans rien dépenser (tout en local) : les plans, la voix, le son, le script.

Ce que l'outil sort dans <dossier> :
  - infos.json      durée, format, images/seconde, son ;
  - plans.json      les coupes (changements de plan) avec leurs horaires ;
  - plans/          une image au milieu de chaque plan + PLANCHE-plans.jpg (Claude les regarde : personne, décor,
                    produit, textes à l'écran, animations) ;
  - script.json     la transcription mot à mot avec l'horaire de chaque mot (faster-whisper « small », en local) ;
  - script.md       le script lisible, découpé en phrases avec leur horaire + le débit (mots par seconde) ;
  - son.json        la voix (hauteur moyenne → grave / aiguë), le volume, et s'il y a une musique ou des bruits
                    sous la voix (on mesure le son dans les silences entre les mots).

    python3 ~/.claude/skills/copier-pub-ugc/scripts/decortiquer.py video.mp4 <dossier> [--debut 0 --fin 30]
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

from chemins import FF
from chemins import MODELES


def lancer(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def infos(video):
    r = lancer([f"{FF}/ffprobe", "-v", "error", "-show_entries",
                "format=duration:stream=codec_type,width,height,r_frame_rate,sample_rate,channels", "-of", "json", video])
    d = json.loads(r.stdout)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    n, dd = v["r_frame_rate"].split("/")
    return {"duree": round(float(d["format"]["duration"]), 2), "largeur": v["width"], "hauteur": v["height"],
            "images_par_seconde": round(int(n) / int(dd), 2),
            "son": bool(a), "frequence_son": a and int(a["sample_rate"]), "canaux": a and a["channels"]}


def coupes(video, debut, fin, seuil=0.30):
    """Changements de plan : filtre « scene » de ffmpeg (0 = identique, 1 = image totalement différente)."""
    r = lancer([f"{FF}/ffmpeg", "-hide_banner", "-ss", str(debut), "-to", str(fin), "-i", video,
                "-vf", f"select='gt(scene,{seuil})',showinfo", "-an", "-f", "null", "-"])
    t = []
    for ligne in r.stderr.splitlines():
        if "pts_time:" in ligne:
            t.append(round(debut + float(ligne.split("pts_time:")[1].split()[0]), 2))
    return t


def images_des_plans(video, bornes, dossier):
    (dossier / "plans").mkdir(parents=True, exist_ok=True)
    sorties = []
    for i, (a, b) in enumerate(zip(bornes[:-1], bornes[1:]), 1):
        milieu = (a + b) / 2
        f = dossier / "plans" / f"plan-{i:02d}.jpg"
        lancer([f"{FF}/ffmpeg", "-v", "error", "-y", "-ss", f"{milieu:.2f}", "-i", video, "-frames:v", "1",
                "-vf", "scale=-2:640", str(f)])
        sorties.append({"plan": i, "debut": round(a, 2), "fin": round(b, 2), "duree": round(b - a, 2), "image": f.name})
    return sorties


def planche(dossier, plans):
    from PIL import Image, ImageDraw, ImageFont
    f = None
    for police in ("/System/Library/Fonts/SFNS.ttf", "/System/Library/Fonts/Helvetica.ttc",   # Mac
                   "C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf",              # Windows
                   "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):                   # Linux
        try:
            f = ImageFont.truetype(police, 22)
            break
        except OSError:
            pass
    f = f or ImageFont.load_default()
    ims = [Image.open(dossier / "plans" / p["image"]).convert("RGB") for p in plans]
    if not ims:
        return
    h = 420
    ims = [im.resize((int(im.width * h / im.height), h)) for im in ims]
    w = max(im.width for im in ims)
    cols = min(8, len(ims))
    rows = (len(ims) + cols - 1) // cols
    pl = Image.new("RGB", (cols * (w + 6), rows * (h + 6)), (25, 25, 28))
    d = ImageDraw.Draw(pl)
    for k, (im, p) in enumerate(zip(ims, plans)):
        x, y = (k % cols) * (w + 6), (k // cols) * (h + 6)
        pl.paste(im, (x, y))
        d.text((x + 6, y + 6), f"{p['plan']} · {p['debut']:.1f}-{p['fin']:.1f}s", font=f, fill="yellow", stroke_width=3, stroke_fill="black")
    pl.save(dossier / "PLANCHE-plans.jpg", quality=85)


def extraire_son(video, debut, fin, wav):
    lancer([f"{FF}/ffmpeg", "-v", "error", "-y", "-ss", str(debut), "-to", str(fin), "-i", video,
            "-ac", "1", "-ar", "16000", "-vn", str(wav)])


def transcrire(wav, debut, modele="small"):
    from faster_whisper import WhisperModel
    m = WhisperModel(modele, device="cpu", compute_type="int8", download_root=str(MODELES))
    segs, info = m.transcribe(str(wav), word_timestamps=True, vad_filter=False)
    mots, phrases = [], []
    for s in segs:
        phrases.append({"debut": round(debut + s.start, 2), "fin": round(debut + s.end, 2), "texte": s.text.strip()})
        for w in s.words or []:
            mots.append({"debut": round(debut + w.start, 2), "fin": round(debut + w.end, 2), "mot": w.word.strip()})
    return {"langue": info.language, "proba_langue": round(info.language_probability, 2), "phrases": phrases, "mots": mots}


def analyse_son(wav, mots, debut):
    with wave.open(str(wav)) as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    def rms(a):
        return float(np.sqrt(np.mean(a ** 2))) if len(a) else 0.0
    def db(v):
        return round(20 * np.log10(max(v, 1e-6)), 1)
    voix = np.zeros(len(x), bool)
    for m in mots:
        a, b = int((m["debut"] - debut) * sr), int((m["fin"] - debut) * sr)
        voix[max(0, a):max(0, b)] = True
    # silences entre les mots (> 0,25 s) : s'il y a encore du son, c'est une musique ou une ambiance
    trous, i = [], 0
    while i < len(voix):
        if not voix[i]:
            j = i
            while j < len(voix) and not voix[j]:
                j += 1
            if (j - i) / sr > 0.25:
                trous.append(x[i + int(0.05 * sr):j - int(0.05 * sr)])
            i = j
        else:
            i += 1
    # fond sonore : les moments les plus calmes de la vidéo (10 % des fenêtres de 50 ms les plus faibles). Plus fiable que
    # les silences entre les mots, qui manquent quand la personne parle sans s'arrêter (exemple : 0,8 dB d'écart
    # alors que la vidéo n'a aucune musique)
    n50 = int(0.05 * sr)
    fen = np.array([rms(x[k:k + n50]) for k in range(0, len(x) - n50, n50)]) if len(x) > n50 else np.array([rms(x)])
    fond = float(np.percentile(fen, 10)) if len(fen) else 0.0
    if trous and sum(len(t) for t in trous) / sr > 1.5:
        fond = min(fond, rms(np.concatenate(trous)))
    parole = float(np.median(fen[[voix[k:k + n50].mean() > 0.5 for k in range(0, len(x) - n50, n50)]])) if voix.any() else rms(x)
    # hauteur de la voix : autocorrélation sur des fenêtres de 40 ms pendant la parole
    f0 = []
    n = int(0.04 * sr)
    for k in range(0, len(x) - n, n):
        if not voix[k:k + n].all():
            continue
        s = x[k:k + n] - x[k:k + n].mean()
        if rms(s) < 0.01:
            continue
        c = np.correlate(s, s, "full")[n - 1:]
        lo, hi = int(sr / 400), int(sr / 70)
        p = lo + int(np.argmax(c[lo:hi]))
        if c[p] > 0.3 * c[0]:
            f0.append(sr / p)
    hz = float(np.median(f0)) if f0 else None
    duree_parole = sum(m["fin"] - m["debut"] for m in mots)
    total = len(x) / sr
    return {
        "hauteur_voix_hz": hz and round(hz),
        "voix": None if hz is None else ("grave (plutôt homme)" if hz < 155 else "aiguë (plutôt femme)" if hz > 175 else "entre les deux"),
        "volume_parole_db": db(parole),
        "volume_silences_db": db(fond),
        "ecart_db": round(db(parole) - db(fond), 1),
        # un fond plus fort que -36 dB entre les syllabes = une musique ou une ambiance ; en dessous = le bruit de la pièce
        "fond_sonore": ("musique ou ambiance sous la voix (à confirmer à l'écoute)" if db(fond) > -36 and db(parole) - db(fond) < 18
                        else "voix seule, pas de musique (à confirmer à l'écoute)"),
        "mots_par_seconde": round(len(mots) / total, 2) if total else None,
        "part_du_temps_parle": round(duree_parole / total, 2) if total else None,
    }


def script_md(dossier, infos_, plans, tr, son):
    lignes = [f"# Script détecté — {dossier.name}", "",
              f"Durée {infos_['duree']} s · {infos_['largeur']}×{infos_['hauteur']} · {infos_['images_par_seconde']} img/s · "
              f"langue {tr['langue']} ({tr['proba_langue']}) · {len(plans)} plans · {son['mots_par_seconde']} mots/s · "
              f"voix {son['voix']} ({son['hauteur_voix_hz']} Hz) · fond : {son['fond_sonore']} (écart {son['ecart_db']} dB)", "",
              "| Temps | Plan | Ce qui est dit |", "|---|---|---|"]
    for p in tr["phrases"]:
        n = next((q["plan"] for q in plans if q["debut"] <= p["debut"] < q["fin"]), "")
        lignes.append(f"| {p['debut']:.1f}–{p['fin']:.1f} s | {n} | {p['texte']} |")
    (dossier / "script.md").write_text("\n".join(lignes) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("dossier")
    ap.add_argument("--debut", type=float, default=0)
    ap.add_argument("--fin", type=float, default=None)
    ap.add_argument("--modele", default="base", help="modèle d'écoute : base (rapide, ≈ 140 Mo) ou small (plus précis, ≈ 460 Mo)")
    ap.add_argument("--seuil", type=float, default=0.10)   # 0.08-0.10 : voit les coupes dans le même cadre (face caméra) ; 0.30 : seulement les vrais changements de plan
    a = ap.parse_args()
    dossier = Path(a.dossier)
    dossier.mkdir(parents=True, exist_ok=True)
    inf = infos(a.video)
    fin = a.fin or inf["duree"]
    print("1/3 · je repère les plans…", flush=True)
    t = coupes(a.video, a.debut, fin, a.seuil)
    bornes = [a.debut]
    for x in t:                                     # pas de plan de moins de 0,4 s (fausses coupes, flashs)
        if x - bornes[-1] >= 0.4 and fin - x >= 0.4:
            bornes.append(x)
    bornes.append(fin)
    print(f"2/3 · {len(bornes) - 1} plans : une image par plan…", flush=True)
    plans = images_des_plans(a.video, bornes, dossier)
    planche(dossier, plans)
    wav = dossier / "son.wav"
    extraire_son(a.video, a.debut, fin, wav)
    print("3/3 · j'écoute la voix (la 1re fois, le programme d'écoute se télécharge : 1 à 3 min de plus)…", flush=True)
    tr = transcrire(wav, a.debut, a.modele)
    son = analyse_son(wav, tr["mots"], a.debut)
    for nom, obj in (("infos", inf), ("plans", plans), ("script", tr), ("son", son)):
        (dossier / f"{nom}.json").write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    script_md(dossier, inf, plans, tr, son)
    print(json.dumps({"duree": inf["duree"], "plans": len(plans), "mots": len(tr["mots"]), "langue": tr["langue"], **son}, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
