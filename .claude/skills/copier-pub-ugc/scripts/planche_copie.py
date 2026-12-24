#!/usr/bin/env python3
"""Planche « original | copie », plan par plan (étape 6 du skill copier-pub-ugc). Gratuit.

Pour chaque plan de analyse/plans.json : l'image du milieu du plan dans original.mp4 (à gauche) et l'image de départ
générée generation/images-depart/plan-XX.png (à droite), avec le numéro, les secondes et ce qui est dit.
Il valide plan par plan : un plan refusé est refait seul.

    python3 planche_copie.py <dossier>      → <dossier>/generation/PLANCHE-original-vs-copie.jpg
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from chemins import FF
H = 640           # hauteur d'une image
COLS = 4          # paires par ligne


def police(t):
    for f in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Helvetica.ttc"):
        try:
            return ImageFont.truetype(f, t)
        except OSError:
            pass
    return ImageFont.load_default()


def main():
    d = Path(sys.argv[1])
    plans = json.loads((d / "analyse/plans.json").read_text(encoding="utf-8"))
    fiche = json.loads((d / "fiche.json").read_text(encoding="utf-8")) if (d / "fiche.json").exists() else {"plans": []}
    dit = {p["plan"]: p.get("dit", "") for p in fiche.get("plans", [])}
    tmp = d / "generation/.planche"
    tmp.mkdir(parents=True, exist_ok=True)
    W = int(H * 9 / 16)
    paires = []
    for p in plans:
        n = p["plan"]
        orig = tmp / f"o{n:02d}.jpg"
        subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", "-ss", f"{(p['debut'] + p['fin']) / 2:.2f}", "-i",
                        str(d / "original.mp4"), "-frames:v", "1", "-q:v", "2", str(orig)], check=True)
        a = Image.open(orig).convert("RGB").resize((W, H))
        b = None
        # l'image en pleine taille, sinon son aperçu léger (generation/images-depart/apercus/, le « _min.webp » Higgsfield)
        for copie in (d / f"generation/images-depart/plan-{n:02d}.png", d / f"generation/images-depart/apercus/plan-{n:02d}.webp",
                      d / f"generation/images-depart/apercus/plan-{n:02d}.png"):
            try:
                im = Image.open(copie)
                im.load()
                b = im.convert("RGB").resize((W, H))
                break
            except Exception:
                continue
        paires.append((n, p, a, b or Image.new("RGB", (W, H), (60, 20, 20)), b is not None))
    marge, haut = 14, 74
    pw = 2 * W + 6
    lignes = (len(paires) + COLS - 1) // COLS
    planche = Image.new("RGB", (COLS * (pw + marge) + marge, lignes * (H + haut + marge) + marge), (18, 18, 20))
    dr = ImageDraw.Draw(planche)
    f1, f2 = police(26), police(17)
    for k, (n, p, a, b, ok) in enumerate(paires):
        x = marge + (k % COLS) * (pw + marge)
        y = marge + (k // COLS) * (H + haut + marge)
        dr.text((x, y), f"PLAN {n} · {p['debut']:.1f}-{p['fin']:.1f} s", fill=(255, 214, 0), font=f1)
        phrase = (dit.get(n) or "").strip()
        dr.text((x, y + 34), (phrase[:62] + "…") if len(phrase) > 63 else phrase, fill=(200, 200, 200), font=f2)
        planche.paste(a, (x, y + haut))
        planche.paste(b, (x + W + 6, y + haut))
        dr.text((x + 8, y + haut + 8), "ORIGINAL", fill=(255, 255, 255), font=f2)
        dr.text((x + W + 14, y + haut + 8), "COPIE" if ok else "PAS ENCORE", fill=(255, 214, 0), font=f2)
    sortie = d / "generation/PLANCHE-original-vs-copie.jpg"
    planche.save(sortie, quality=86)
    for f in tmp.glob("*.jpg"):
        f.unlink()
    tmp.rmdir()
    print(sortie)


if __name__ == "__main__":
    main()
