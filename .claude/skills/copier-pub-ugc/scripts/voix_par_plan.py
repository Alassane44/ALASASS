#!/usr/bin/env python3
"""Prépare les fichiers des étapes 8 et 9 à partir de la voix validée (étape 7 bis du skill copier-pub-ugc). Gratuit, en local.

Avant : Claude écrit <dossier>/generation/voix/texte-fr.json, la réplique traduite de CHAQUE plan, dans l'ordre :
    [{"plan": 1, "texte": "J'ai été ballonnée tous les jours pendant des années."},
     {"plan": 2, "texte": ""},                      ← plan sans parole (produit, mains…)
     …]
et la voix complète de ce texte est dans <dossier>/generation/voix/voix-fr.mp3 (ElevenLabs, ou le .mp3 de l'utilisateur).

Ce que l'outil écrit :
  generation/voix/mots-voix-fr.json   chaque mot de la voix avec son horaire (sous_titres.py) ;
  generation/voix/texte-fr.txt        le texte écrit en entier (orthographe des sous-titres) ;
  generation/videos-devis.json        la tranche de voix de chaque plan, coupée ENTRE deux mots (plan_parle.py, monter_rythme.py) ;
  generation/montage.json             la liste des vidéos à monter, une par prise (analyse/prises.json), pour assembler.py.

    python3 voix_par_plan.py <dossier> [--voix generation/voix/voix-fr.mp3] [--sequences 1 2 3-5 6]
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import difflib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from decortiquer import FF, transcrire   # même ffmpeg, même programme d'écoute que l'analyse


def norm(m):
    m = unicodedata.normalize("NFD", m.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in m if unicodedata.category(c) != "Mn"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("--voix", default="generation/voix/voix-fr.mp3")
    ap.add_argument("--modele", default="base")
    ap.add_argument("--sequences", nargs="*", help="prises à générer d'un coup (« 3-5 »), sinon celles de analyse/prises.json")
    a = ap.parse_args()
    d = Path(a.dossier)
    g = d / "generation"
    plans = json.loads((d / "analyse/plans.json").read_text(encoding="utf-8"))
    orig = {p["plan"]: p for p in plans}
    lignes = {x["plan"]: (x.get("texte") or "").strip()
              for x in json.loads((g / "voix/texte-fr.json").read_text(encoding="utf-8"))}
    manque = [p["plan"] for p in plans if p["plan"] not in lignes]
    if manque:
        sys.exit(f"texte-fr.json : il manque les plans {manque} (mettre \"texte\": \"\" pour un plan sans parole)")

    # 1. les mots de la voix, avec leurs horaires
    print("j'écoute la voix française…", flush=True)
    wav = g / "voix/voix-fr-16k.wav"
    subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", "-i", str(d / a.voix), "-ac", "1", "-ar", "16000", str(wav)], check=True)
    duree_voix = float(subprocess.run([f"{FF}/ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                       str(d / a.voix)], capture_output=True, text=True).stdout)
    mots = transcrire(wav, 0, a.modele)["mots"]
    wav.unlink()
    if not mots:
        sys.exit("aucun mot entendu dans la voix : vérifier le fichier")
    (g / "voix/mots-voix-fr.json").write_text(json.dumps(mots, ensure_ascii=False, indent=1), encoding="utf-8")

    # 2. le texte écrit, mot par mot, chaque mot rattaché à son plan
    ecrits = [(n, w) for n in sorted(lignes) for w in lignes[n].split() if norm(w)]
    (g / "voix/texte-fr.txt").write_text(" ".join(lignes[n] for n in sorted(lignes) if lignes[n]) + "\n", encoding="utf-8")

    # 3. chaque mot écrit reçoit l'horaire du mot entendu qui lui correspond
    A, B = [norm(m["mot"]) for m in mots], [norm(w) for _, w in ecrits]
    heure = [None] * len(ecrits)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op == "delete" or i2 == i1:
            continue
        for k in range(j2 - j1):   # bloc différent : on répartit les mots écrits sur les mots entendus
            i = i1 + min(i2 - i1 - 1, k * (i2 - i1) // max(1, j2 - j1))
            heure[j1 + k] = (mots[i]["debut"], mots[i]["fin"])
    for k in range(len(heure)):    # mot écrit jamais entendu : collé à son voisin
        if heure[k] is None:
            heure[k] = heure[k - 1] if k and heure[k - 1] else next((h for h in heure[k:] if h), (0.0, 0.0))
    debut, fin = {}, {}
    for (n, _), (t0, t1) in zip(ecrits, heure):
        debut.setdefault(n, t0)
        fin[n] = t1

    # 4. les coupes : au milieu du blanc entre le dernier mot d'un plan et le premier du plan parlé suivant
    parles = [n for n in sorted(lignes) if n in debut]
    coupe = {}
    for n, m in zip(parles, parles[1:]):
        coupe[n] = round((fin[n] + debut[m]) / 2, 3) if debut[m] >= fin[n] else round(debut[m], 3)
    tranches, t = [], 0.0
    for p in plans:
        n = p["plan"]
        if n in debut:
            a_ = coupe.get(n, round(min(duree_voix, fin[n] + 0.3), 3))
            tranches.append({"plan": n, "de": round(t, 3), "a": a_, "dit": lignes[n]})
            t = a_
        else:                      # plan sans parole : aucune voix
            tranches.append({"plan": n, "de": round(t, 3), "a": round(t, 3), "dit": ""})
    devis = {"voix": a.voix, "_aide": "tranche de la voix française de chaque plan, coupée entre deux mots (voix_par_plan.py)",
             "plans": tranches}
    (g / "videos-devis.json").write_text(json.dumps(devis, ensure_ascii=False, indent=1), encoding="utf-8")

    # 5. le montage : une vidéo par prise, dans l'ordre de l'original
    if a.sequences:
        seqs = [[int(x) for x in s.split("-")] for s in a.sequences]
        seqs = [list(range(s[0], s[-1] + 1)) for s in seqs]
    elif (d / "analyse/prises.json").exists():
        seqs = [s["plans"] for s in json.loads((d / "analyse/prises.json").read_text(encoding="utf-8"))["sequences"]]
    else:
        seqs = [[p["plan"]] for p in plans]
    fr = {x["plan"]: x for x in tranches}
    segments = []
    for s in seqs:
        tag = f"{s[0]:02d}" if len(s) == 1 else f"{s[0]:02d}-{s[-1]:02d}"
        de, a_ = fr[s[0]]["de"], fr[s[-1]]["a"]
        seg = {"plans": tag, "video": f"generation/videos/plan-{tag}-final.mp4"}
        if a_ - de > 0.05:
            seg.update(son="voix", de=de, duree=round(a_ - de, 3))
        else:                      # prise sans parole : sa durée d'origine, sans voix
            seg.update(son="silence", duree=round(orig[s[-1]]["fin"] - orig[s[0]]["debut"], 3))
        segments.append(seg)
    montage = {"voix": a.voix, "sous_titres": "generation/sous-titres.ass", "segments": segments}
    (g / "montage.json").write_text(json.dumps(montage, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"{len(mots)} mots entendus · voix {duree_voix:.1f} s · {len(parles)} plans parlés sur {len(plans)}")
    for x in tranches:
        print(f"  plan {x['plan']:>2} : {x['de']:6.2f} → {x['a']:6.2f} s  {x['dit'][:60]}")
    print("ok → generation/videos-devis.json · generation/montage.json · generation/voix/mots-voix-fr.json · texte-fr.txt")


if __name__ == "__main__":
    main()
