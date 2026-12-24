#!/usr/bin/env python3
"""Repère les plans qui viennent d'une MÊME PRISE CONTINUE, à générer d'un seul coup (étape 3 du skill copier-pub-ugc).

Une prise continue générée d'un seul coup est bien plus fluide qu'une suite de plans de 1 à 3 s. Le découpage automatique coupe aussi quand elle bouge vite (doigt devant l'objectif, bras qui passe) :
ce ne sont pas de vraies coupes.

Pour chaque coupe entre deux plans qui se suivent :
- le best-of (decoupe.json) : deux plans pris dans deux passages différents de la pub complète = vraie coupe ;
- sinon on compare le fond (le haut de l'image, là où la personne passe peu) juste avant et juste après la coupe :
  même fond, même cadrage = même prise ; fond qui saute = vraie coupe (changement de cadrage, « jump cut »).
Écrit <dossier>/analyse/prises.json et affiche les séquences à générer d'un seul coup (ex. « 6-8 »).

    python prises.py <dossier> [--seuil 12]
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

from chemins import FF


def image(video, t):
    raw = subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", str(video), "-frames:v", "1",
                          "-vf", "scale=90:160,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.uint8).reshape(160, 90).astype(float) if len(raw) == 160 * 90 else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("--seuil", type=float, default=12, help="écart moyen du fond (0-255) au-delà duquel ce n'est plus la même prise")
    ap.add_argument("--seuil-jump", type=float, default=25, help="entre les deux : « jump cut » (même décor, léger saut de cadrage)")
    a = ap.parse_args()
    d = Path(a.dossier)
    plans = json.loads((d / "analyse/plans.json").read_text(encoding="utf-8"))
    # passages du best-of (s'il y en a un) : bornes dans la vidéo copiée
    bornes = []
    if (d / "decoupe.json").exists():
        t = 0
        for p in json.loads((d / "decoupe.json").read_text(encoding="utf-8"))["passages"]:
            t += p["a"] - p["de"]
            bornes.append(t)
    coupes = []
    for p, q in zip(plans, plans[1:]):
        c = p["fin"]
        passage = any(abs(c - b) < 0.25 for b in bornes)
        x, y = image(d / "original.mp4", c - 0.12), image(d / "original.mp4", c + 0.12)
        ecart = float(np.abs(x[:55] - y[:55]).mean()) if x is not None and y is not None else 999   # le haut de l'image
        meme = (not passage) and ecart < a.seuil
        jump = (not passage) and a.seuil <= ecart < a.seuil_jump
        coupes.append({"entre": [p["plan"], q["plan"]], "a": round(c, 2), "changement_de_passage": passage,
                       "ecart_fond": round(ecart, 1), "meme_prise": meme, "jump_cut": jump})
    # regrouper
    seqs, cur = [], [plans[0]["plan"]]
    for c in coupes:
        if c["meme_prise"]:
            cur.append(c["entre"][1])
        else:
            seqs.append(cur); cur = [c["entre"][1]]
    seqs.append(cur)
    dur = {p["plan"]: p["fin"] - p["debut"] for p in plans}
    out = [{"plans": s, "nom": f"{s[0]}" if len(s) == 1 else f"{s[0]}-{s[-1]}", "duree": round(sum(dur[k] for k in s), 2)} for s in seqs]
    (d / "analyse/prises.json").write_text(json.dumps({"coupes": coupes, "sequences": out}, ensure_ascii=False, indent=1), encoding="utf-8")
    for c in coupes:
        print(f"coupe {c['entre'][0]}→{c['entre'][1]} à {c['a']:5.2f} s : "
              + ("autre passage de la pub" if c["changement_de_passage"] else f"écart du fond {c['ecart_fond']:5.1f}")
              + (" → MÊME PRISE" if c["meme_prise"] else " → jump cut (même décor, léger saut)" if c["jump_cut"] else " → vraie coupe"))
    print("À générer :", " · ".join(f"{s['nom']} ({s['duree']:.1f} s)" for s in out))
    for c in coupes:
        if c["jump_cut"]:
            print(f"Possible aussi : rattacher {c['entre'][1]} à la séquence d'avant (jump cut à {c['a']:.2f} s, comme dans "
                  "l'original) si le plan seul est trop court — à vérifier à l'œil sur la comparaison.")


if __name__ == "__main__":
    main()
