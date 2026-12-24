#!/usr/bin/env python3
"""Lit le texte visible sur des images avec la reconnaissance de texte intégrée au Mac (Vision), sans internet ni crédit.
Utilisé par marque_visible.py. Il faut pyobjc-framework-Vision (pip3 install pyobjc-framework-Vision), sur Mac.
Sortie : une ligne JSON par image {"image", "textes": [{"t", "conf", "x", "y", "w", "h"}]} (x, y = coin haut-gauche, 0-1).
    python3 lire_texte.py image1.jpg image2.jpg …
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
    req = Vision.VNRecognizeTextRequest.alloc().init()
    req.setRecognitionLevel_(Vision.VNRequestTextRecognitionLevelAccurate)
    req.setUsesLanguageCorrection_(False)
    req.setMinimumTextHeight_(0.012)
    h = Vision.VNImageRequestHandler.alloc().initWithCGImage_options_(img, None)
    h.performRequests_error_([req], None)
    textes = []
    for o in req.results() or []:
        c = o.topCandidates_(1)
        if c and len(c):
            b = o.boundingBox()
            textes.append({"t": str(c[0].string()), "conf": float(c[0].confidence()), "x": b.origin.x,
                           "y": 1 - b.origin.y - b.size.height, "w": b.size.width, "h": b.size.height})
    print(json.dumps({"image": chemin, "textes": textes}, ensure_ascii=False))
    sys.stdout.flush()
