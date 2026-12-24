#!/usr/bin/env python3
"""Coupe une pub de plus de 30 s en morceaux pour Higgsfield Ad Multiplier (4 à 30 s chacun). Gratuit.

Coupe toujours sur un changement de plan (analyse/plans.json), jamais au milieu d'un mot (analyse/script.json),
le plus près possible de 30 s. Une pub de 30 s ou moins = un seul morceau (l'original tel quel).
Écrit generation/parties/partie-1.mp4, partie-2.mp4… + parties.json (de quelle seconde à quelle seconde).

    python3 parties.py <dossier> [--max 30]
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from decortiquer import FF


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("--max", type=float, default=30.0)
    a = ap.parse_args()
    d = Path(a.dossier)
    plans = json.loads((d / "analyse/plans.json").read_text(encoding="utf-8"))
    mots = json.loads((d / "analyse/script.json").read_text(encoding="utf-8")).get("mots", [])
    fin = plans[-1]["fin"]

    def dans_un_mot(t):
        return any(m["debut"] + 0.03 < t < m["fin"] - 0.03 for m in mots)

    coupes, debut = [], plans[0]["debut"]
    while fin - debut > a.max:
        bonnes = [p["fin"] for p in plans if 4 <= p["fin"] - debut <= a.max and fin - p["fin"] >= 4 and not dans_un_mot(p["fin"])]
        if not bonnes:   # aucun changement de plan propre : le plus proche de la limite, même dans un mot
            bonnes = [p["fin"] for p in plans if 4 <= p["fin"] - debut <= a.max and fin - p["fin"] >= 4]
        if not bonnes:
            sys.exit(f"pas de coupe possible après {debut:.1f} s : faire d'abord une version courte (étape 3 bis)")
        coupes.append(max(bonnes))
        debut = coupes[-1]
    bornes = [plans[0]["debut"], *coupes, fin]
    out = d / "generation/parties"
    out.mkdir(parents=True, exist_ok=True)
    liste = []
    for k, (t0, t1) in enumerate(zip(bornes, bornes[1:]), 1):
        f = out / f"partie-{k}.mp4"
        subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", str(d / "original.mp4"),
                        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(f)], check=True)
        liste.append({"partie": k, "fichier": str(f.relative_to(d)), "de": round(t0, 2), "a": round(t1, 2), "duree": round(t1 - t0, 2)})
        print(f"partie {k} : {t0:5.1f} → {t1:5.1f} s ({t1 - t0:.1f} s) → {f.relative_to(d)}")
    (out / "parties.json").write_text(json.dumps(liste, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
