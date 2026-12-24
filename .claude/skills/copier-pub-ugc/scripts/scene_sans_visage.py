#!/usr/bin/env python3
"""Floute le visage (et les tatouages) de la personne d'origine sur l'image de scène, avant de l'envoyer comme référence
pour l'avatar (étape « références » du skill copier-pub-ugc). Gratuit, en local.

Appris en pratique : avec le visage d'origine visible dans la scène, l'IA le recopie (« le visage ressemble
trop »). Flouté, elle ne garde de la scène que le décor, le cadrage, la posture, les mains et la lumière.
--auto : les visages sont trouvés seuls (visages.py, reconnaissance du Mac), agrandis de 35 % (cheveux du front, menton).
--flou : zones en plus, en pixels (x, y, largeur, hauteur), repérées à l'œil (ex. un tatouage).

    python3 scene_sans_visage.py <image> <sortie> --auto [--flou 20,880,220,140 …]
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from chemins import PY


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("sortie")
    ap.add_argument("--flou", action="append", default=[], help="x,y,largeur,hauteur (pixels)")
    ap.add_argument("--auto", action="store_true", help="trouver et flouter les visages tout seul")
    a = ap.parse_args()
    im = Image.open(a.image).convert("RGB")
    zones = [tuple(int(v) for v in z.split(",")) for z in a.flou]
    if a.auto:
        venv = Path(PY)
        r = subprocess.run([str(venv), str(Path(__file__).with_name("visages.py")), a.image], capture_output=True, text=True)
        for x, y, l, h in json.loads(r.stdout.strip().splitlines()[-1])["visages"]:
            m, mh = int(l * 0.35), int(h * 0.35)
            zones.append((max(0, x - m // 2), max(0, y - mh), min(im.width, l + m), min(im.height, h + mh * 3 // 2)))
        print("visages :", len(zones) - len(a.flou))
    for x, y, l, h in zones:
        boite = (x, y, x + l, y + h)
        flou = im.crop(boite).filter(ImageFilter.GaussianBlur(radius=max(l, h) // 6))
        masque = Image.new("L", (l, h), 0)
        ImageDraw.Draw(masque).ellipse((0, 0, l - 1, h - 1), fill=255)
        im.paste(flou, boite, masque.filter(ImageFilter.GaussianBlur(radius=8)))
    im.save(a.sortie)
    print("ok →", a.sortie)


if __name__ == "__main__":
    main()
