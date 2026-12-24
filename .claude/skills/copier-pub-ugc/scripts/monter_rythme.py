#!/usr/bin/env python3
"""Monte une pub en VOIX OFF au rythme de l'original (étape 9 du skill copier-pub-ugc). Gratuit, rien n'est regénéré.

Appris en pratique : « c'est fort lent, pas aussi dynamique que la vidéo originale ». Le français est plus long que
l'anglais, et chaque plan avait été étiré à sa phrase française + 0,8 s de marge : des gestes joués à 50-60 % de leur vitesse.
Ici :
1. la voix française complète est accélérée (sans changer le timbre) pour durer autant que l'original (×1,05 en général) ;
2. chaque plan garde SA durée d'origine — mêmes coupes, même rythme que la pub copiée ;
3. des points d'ancrage tiennent l'image et la voix ensemble là où ça compte : l'arrivée du produit, un plan où elle parle
   face caméra (lèvres) — entre deux ancrages, la voix glisse un peu sur les images (normal en voix off) ;
4. chaque geste est joué à sa vitesse naturelle (on défait le ralenti du clip d'origine envoyé à Kie) : plan trop long =
   coupé ; trop court = très légèrement ralenti (à vérifier : rester au-dessus de ×0,9).
Écrit generation/voix/voix-rythme.mp3, generation/sous-titres-rythme.ass, generation/videos/COPIE.mp4 et
COMPARAISON COMPLETE.mp4. Lit analyse/plans.json, generation/videos-devis.json et generation/montage.json (« plans » de chaque
segment = « 03-05 », la vidéo fabriquée de ces plans).

    python3 monter_rythme.py <dossier> --ancres 13 19 --levres 19
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import json
import subprocess
import sys
from pathlib import Path

from chemins import FF
ICI = Path(__file__).resolve().parent


def duree(f):
    return float(subprocess.run([f"{FF}/ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True).stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("--ancres", type=int, nargs="*", default=[], help="plans dont le début reste calé sur leur phrase")
    ap.add_argument("--levres", type=int, nargs="*", default=[], help="plans aux lèvres calées : vidéo finale accélérée comme la voix")
    a = ap.parse_args()
    d = Path(a.dossier)
    g = d / "generation"
    plans = {p["plan"]: p for p in json.loads((d / "analyse/plans.json").read_text())}
    devis = json.loads((g / "videos-devis.json").read_text())
    fr = {p["plan"]: p for p in devis["plans"]}
    m = json.loads((g / "montage.json").read_text())
    fin_en = max(p["fin"] for p in plans.values())
    fin_fr = max(p["a"] for p in fr.values())
    k = fin_fr / fin_en
    print(f"voix : {fin_fr:.2f} s → {fin_en:.2f} s (×{k:.3f})")
    voix = g / "voix/voix-rythme.mp3"
    subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", "-i", str(d / devis["voix"]), "-af", f"atempo={k:.4f}",
                    "-ar", "44100", "-ac", "1", "-codec:a", "libmp3lame", "-b:a", "192k", str(voix)], check=True)
    # correspondance temps de l'original → temps de la voix accélérée, droite par morceaux entre les ancrages
    pts = [(0.0, 0.0)] + [(plans[n]["debut"], fr[n]["de"] / k) for n in sorted(a.ancres)] + [(fin_en, fin_en)]

    def f(t):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if t <= x1 + 1e-6:
                return y0 + (t - x0) * (y1 - y0) / (x1 - x0)
        return pts[-1][1]

    entrees, filtres, lignes = [], [], []
    for i, s in enumerate(m["segments"]):
        nums = [int(x) for x in s["plans"].split("-")]
        n1, n2 = nums[0], nums[-1]
        t0, t1 = plans[n1]["debut"], plans[n2]["fin"]
        slot = f(t1) - f(t0)
        tag = s["plans"]
        if n1 in a.levres:
            src, vitesse = g / f"videos/plan-{tag}-final.mp4", k          # lèvres calées sur la voix : même accélération
        elif (g / f"videos/plan-{tag}-gestes.mp4").exists():
            src = g / f"videos/plan-{tag}-gestes.mp4"
            ral = g / f"references/clips/original-plan-{tag}-ralenti.mp4"
            vitesse = duree(ral) / (t1 - t0) if ral.exists() else 1.0       # on défait le ralenti envoyé à Kie
        else:
            src, vitesse = d / s["video"], 1.0                              # image animée : déjà à vitesse naturelle
        naturel = duree(src) / vitesse
        rel = min(1.0, naturel / slot)                                      # 1 = vitesse naturelle du geste
        if naturel < slot:                                                  # trop court : très léger ralenti
            vitesse = duree(src) / slot
        lignes.append(f"{tag:>6} : original {t1 - t0:4.2f} s → {slot:4.2f} s · geste joué à ×{rel:.2f} ({src.name})")
        entrees += ["-i", str(src)]
        filtres.append(f"[{i}:v]setpts=PTS/{vitesse:.5f},trim=0:{slot:.3f},setpts=PTS-STARTPTS,scale=720:1280,setsar=1,fps=30[v{i}]")
    n = len(m["segments"])
    filtres.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[vc]")
    st = g / "sous-titres-rythme.ass"
    subprocess.run([sys.executable, str(ICI / "sous_titres.py"), str(d), "--vitesse", f"{k:.5f}", "--sortie", str(st)], check=True,
                   capture_output=True)
    filtres.append(f"[vc]ass={st}[v]")
    entrees += ["-i", str(voix)]
    filtres.append(f"[{n}:a]apad,atrim=0:{fin_en:.3f},afade=t=out:st={fin_en - 0.12:.3f}:d=0.12[a]")
    copie = g / "videos/COPIE.mp4"
    subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", *entrees, "-filter_complex", ";".join(filtres), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", str(copie)], check=True)
    comp = g / "videos/COMPARAISON COMPLETE.mp4"
    subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", "-i", str(d / "original.mp4"), "-i", str(copie), "-filter_complex",
                    f"[0:v]scale=540:960,setsar=1,fps=30[a];[1:v]scale=540:960,setsar=1,fps=30[b];[a][b]hstack=inputs=2,trim=0:{fin_en:.2f}[v]",
                    "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", str(comp)], check=True)
    print("\n".join(lignes))
    print(f"ok → {copie} ({duree(copie):.1f} s) · {comp}")


if __name__ == "__main__":
    main()
