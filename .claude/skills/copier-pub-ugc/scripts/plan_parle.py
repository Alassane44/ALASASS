#!/usr/bin/env python3
"""Un plan parlé de la copie, de bout en bout sur Kie.ai (étape 8 du skill copier-pub-ugc) — méthode :
1. les MÊMES gestes que l'original : Kling 3.0 Motion Control en 720p (clip d'origine du plan + image de départ validée) ;
2. la copie remise à la durée de SA réplique française ;
3. les lèvres calées sur la réplique (Volcengine) ;
4. COMPARAISON (original | copie) à lui envoyer dans Claude.

MARGE (règle) : chaque plan dure sa réplique + une marge muette (0,8 s par défaut), pour ne jamais couper
pile sur le dernier mot (« il faut un laps de temps pour remodeler la vidéo » ; on recoupe au montage).
--garder-gestes : réutilise plan-XX-gestes.mp4 déjà payé (on ne refait que la durée et les lèvres).

Kie veut un clip d'origine de 3 s minimum : un plan plus court est RALENTI jusqu'à 3,1 s (pas élargi aux plans voisins,
qui ont d'autres cadrages), puis la copie est remise à la bonne vitesse.
Lit analyse/plans.json (horaires de l'original), generation/videos-devis.json (horaires de la voix française),
generation/images-depart/plan-XX.png, generation/voix/voix-fr-*.mp3. Sans --go : prix seulement.

    python3 plan_parle.py <dossier> <n° du plan> --prompt "…" [--go]
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import json
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
from chemins import FF
KIE = ICI / "kie.py"
T = json.loads((ICI / "tarifs.json").read_text(encoding="utf-8"))["kie"]
MIN_REF = 3.1


def ff(*args):
    subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", *args], check=True)


def duree(f):
    return float(subprocess.run([f"{FF}/ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True).stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("plan", help="un plan (6) ou une séquence de plans d'une même prise continue (6-8)")
    ap.add_argument("--muet", action="append", default=[], help="passage de la voix à ne pas mimer (autre personne hors champ), ex. 10.30-11.80")
    ap.add_argument("--prompt", default="")
    ap.add_argument("--marge", type=float, default=0.8)
    ap.add_argument("--garder-gestes", action="store_true")
    ap.add_argument("--boucle", action="store_true", help="clip court : aller-retour à vitesse normale au lieu du ralenti (ex. refus de modération Kie)")
    ap.add_argument("--voix-off", action="store_true", help="la personne ne parle pas à l'image (gros plan main, produit) : pas de lèvres, la réplique est posée par-dessus")
    ap.add_argument("--go", action="store_true")
    a = ap.parse_args()
    d = Path(a.dossier)
    n1, n2 = (int(x) for x in (a.plan.split("-") + [a.plan])[:2])
    n = n1
    tag = f"{n1:02d}" if n1 == n2 else f"{n1:02d}-{n2:02d}"
    plans = json.loads((d / "analyse/plans.json").read_text())
    p1, p2 = (next(x for x in plans if x["plan"] == k) for k in (n1, n2))
    p = {"debut": p1["debut"], "fin": p2["fin"]}           # la prise d'origine, du 1er au dernier plan
    devis = json.loads((d / "generation/videos-devis.json").read_text())
    v1, v2 = (next(x for x in devis["plans"] if x["plan"] == k) for k in (n1, n2))
    v = {"de": v1["de"], "a": v2["a"]}                      # les répliques françaises de ces plans
    voix = devis["voix"]   # la voix française validée
    image = d / f"generation/images-depart/plan-{n1:02d}.png"   # image de départ = celle du 1er plan
    clips = d / "generation/references/clips"
    vids = d / "generation/videos"
    clips.mkdir(parents=True, exist_ok=True)
    vids.mkdir(parents=True, exist_ok=True)

    d_orig = p["fin"] - p["debut"]
    d_fr = v["a"] - v["de"] + a.marge   # réplique + marge muette
    lent = max(1.0, MIN_REF / d_orig)
    queue = max(0.0, min(1.0, d_fr / 1.2 - d_orig)) if lent == 1.0 else 0.0
    if queue > 0.1:
        # séquence plus courte que sa réplique française : on prolonge la prise par un retour en arrière de sa fin
        # (pas plus de ×1,2 de ralenti ensuite) — cette fin tombe dans la marge, recoupée au montage
        ref = clips / f"original-plan-{tag}-prolonge.mp4"
        ff("-ss", f"{p['debut']:.3f}", "-t", f"{d_orig:.3f}", "-i", str(d / "original.mp4"), "-an", "-filter_complex",
           f"[0:v]fps=30,split=2[x][y];[y]trim=start={d_orig - queue:.3f},setpts=PTS-STARTPTS,reverse[r];[x][r]concat=n=2:v=1[v]",
           "-map", "[v]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(ref))
    elif a.boucle and lent > 1:
        # aller-retour (aller, retour, aller…) à vitesse normale jusqu'à 3,1 s
        ref = clips / f"original-plan-{tag}-boucle.mp4"
        tours = int(MIN_REF / d_orig) + 2
        ff("-ss", f"{p['debut']:.3f}", "-t", f"{d_orig:.3f}", "-i", str(d / "original.mp4"), "-an", "-filter_complex",
           f"[0:v]fps=30,split=2[x][y];[y]reverse[r];[x][r]concat=n=2:v=1[aller];[aller]loop=loop={tours}:size=9999,trim=0:{MIN_REF:.2f},setpts=PTS-STARTPTS[v]",
           "-map", "[v]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(ref))
        lent = 1.0
    else:
        ref = clips / f"original-plan-{tag}{'-ralenti' if lent > 1 else ''}.mp4"
        ff("-ss", f"{p['debut']:.3f}", "-t", f"{d_orig:.3f}", "-i", str(d / "original.mp4"), "-an",
           "-vf", f"setpts={lent:.4f}*PTS,fps=30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(ref))
    # la réplique française du plan, à sa durée exacte (le silence d'Anna est géré à part pour le plan 7)
    rep = d / f"generation/voix/plans/plan-{tag}-fr.mp3"
    rep.parent.mkdir(parents=True, exist_ok=True)
    muets = "".join(f"volume=enable='between(t,{float(m.split('-')[0]) - v['de']:.2f},{float(m.split('-')[1]) - v['de']:.2f})':volume=0,"
                    for m in a.muet)   # la réplique d'une autre personne (hors champ) : elle ne doit pas la mimer
    ff("-ss", f"{v['de']:.3f}", "-to", f"{v['a']:.3f}", "-i", str(d / voix), "-af", muets + f"afade=t=out:st={max(0, v['a'] - v['de'] - 0.03):.3f}:d=0.03,apad=pad_dur={a.marge:.2f}", "-ar", "44100", "-ac", "1", "-codec:a", "libmp3lame", "-b:a", "192k", str(rep))
    d_ref = duree(ref)
    gestes = vids / f"plan-{tag}-gestes.mp4"
    deja = a.garder_gestes and gestes.exists()
    prix = (0 if deja else round(d_ref) * T["kling30_motion_control_720p_par_s"]) + (0 if a.voix_off else round(duree(rep)) * T["levres_volcengine_par_s"])
    print(f"Plan {tag} : original {d_orig:.2f} s (ralenti ×{lent:.2f} → {d_ref:.2f} s), réplique française + marge {d_fr:.2f} s"
          + (" · gestes déjà faits, réutilisés" if deja else ""))
    print(f"≈ {prix} crédits Kie ≈ {prix * T['usd_par_credit']:.2f} $ (gestes + lèvres)")
    if not a.go:
        print("Devis seulement. Ajouter --go après son OK.")
        return
    if not deja:
      subprocess.run([sys.executable, str(KIE), "gestes", "--image", str(image), "--video", str(ref), "--prompt", a.prompt,
                    "--sortie", str(gestes), "--go"], check=True)
    # remise à la durée de la réplique française — sans jamais ACCÉLÉRER les gestes de plus de ×1,15 : si la réplique
    # est plus courte que les gestes de l'original, le plan garde ses gestes à vitesse naturelle et la réplique est suivie
    # d'un silence (bouche fermée) ; on recoupe au montage.
    cale = vids / f"plan-{tag}-gestes-cale.mp4"
    if a.boucle and d_orig < MIN_REF:
        naturel = d_orig                                   # aller-retour : la durée réelle du geste
    elif lent > 1:
        naturel = duree(gestes) / lent                     # clip ralenti : on revient à la vitesse naturelle
    else:
        naturel = duree(gestes) - (queue if queue > 0.1 else 0)
    cible = max(d_fr, naturel / 1.15)
    if cible > d_fr + 0.05:
        ff("-ss", f"{v['de']:.3f}", "-to", f"{v['a']:.3f}", "-i", str(d / voix), "-af", muets + f"afade=t=out:st={max(0, v['a'] - v['de'] - 0.03):.3f}:d=0.03,apad=whole_dur={cible:.2f}",
           "-ar", "44100", "-ac", "1", "-codec:a", "libmp3lame", "-b:a", "192k", str(rep))
        print(f"réplique plus courte que les gestes : plan de {cible:.2f} s (réplique {d_fr - a.marge:.2f} s + silence)")
    d_fr = cible
    f = d_fr / duree(gestes)
    ff("-i", str(gestes), "-an", "-vf", f"setpts={f:.4f}*PTS,fps=30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(cale))
    final = vids / f"plan-{tag}-final.mp4"
    if a.voix_off:
        ff("-i", str(cale), "-i", str(rep), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", str(final))
    else:
        subprocess.run([sys.executable, str(KIE), "levres", "--video", str(cale), "--voix", str(rep), "--sortie", str(final), "--go"], check=True)
    # comparaison : original (sa durée) | copie (durée de la réplique), la plus courte figée sur sa dernière image
    D = max(d_orig, duree(final))
    comp = vids / f"COMPARAISON plan {a.plan}.mp4"
    ff("-ss", f"{p['debut']:.3f}", "-t", f"{d_orig:.3f}", "-i", str(d / "original.mp4"), "-i", str(final), "-filter_complex",
       f"[0:v]scale=540:960,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=3,trim=0:{D:.3f}[a];"
       f"[1:v]scale=540:960,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=3,trim=0:{D:.3f}[b];"
       f"[a][b]hstack=inputs=2[v];[1:a]apad,atrim=0:{D:.3f}[au]",
       "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", str(comp))
    print("ok →", comp)


if __name__ == "__main__":
    main()
