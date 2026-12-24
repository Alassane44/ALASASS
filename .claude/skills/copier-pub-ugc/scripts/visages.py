#!/usr/bin/env python3
"""Trouve les visages sur des images avec la reconnaissance intégrée au Mac (Vision), sans internet ni crédit.
Sert à flouter le visage de la personne d'origine avant d'envoyer une scène à l'IA (scene_sans_visage.py).
Il faut pyobjc-framework-Vision (pip3 install pyobjc-framework-Vision), sur Mac.
Sortie : une ligne JSON par image {"image", "visages": [[x, y, l, h], …]} en pixels (coin haut-gauche).
    python3 visages.py image1.png image2.png …
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import json
import sys

import Quartz
import Vision
from Foundation import NSURL

for chemin in sys.argv[1:]:
    src = Quartz.CGImageSourceCreateWithURL(NSURL.fileURLWithPath_(chemin), None)
    img = Quartz.CGImageSourceCreateImageAtIndex(src, 0, None) if src else None
    if img is None:
        print(json.dumps({"image": chemin, "erreur": "illisible"}))
        continue
    w, h = Quartz.CGImageGetWidth(img), Quartz.CGImageGetHeight(img)
    req = Vision.VNDetectFaceRectanglesRequest.alloc().init()
    Vision.VNImageRequestHandler.alloc().initWithCGImage_options_(img, None).performRequests_error_([req], None)
    boites = []
    for o in req.results() or []:
        b = o.boundingBox()
        boites.append([int(b.origin.x * w), int((1 - b.origin.y - b.size.height) * h), int(b.size.width * w), int(b.size.height * h)])
    print(json.dumps({"image": chemin, "visages": boites}))
    sys.stdout.flush()
