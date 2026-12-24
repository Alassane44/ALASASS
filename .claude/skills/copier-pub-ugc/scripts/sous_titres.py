#!/usr/bin/env python3
"""Sous-titres de la copie, MOT PAR MOT, dans le style de l'original (étape 9 du skill copier-pub-ugc). Gratuit.

Les horaires viennent de la transcription de la voix française (faster-whisper, mots avec horaires) ; l'orthographe vient
du texte écrit (texte-fr.txt) — la transcription se trompe sur les noms (« Légéra » entendu « les GERA ») et les accords.
Écrit <dossier>/generation/sous-titres.ass, à brûler au montage (« sous_titres » dans montage.json, lu par assembler.py).
Style par défaut : un mot à la fois, blanc, gras, centré aux 2/3 de la hauteur, petite ombre.

    python3 sous_titres.py <dossier> [--mots generation/voix/mots-….json] [--texte generation/voix/texte-fr.txt]
                                    [--taille 58] [--hauteur 0.68] [--police "Arial Rounded MT Bold"]
                                    [--vitesse 1.053 --sortie generation/sous-titres-rythme.ass]   ← voix accélérée
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import difflib
import json
import re
import unicodedata
from pathlib import Path


def norm(m):
    m = unicodedata.normalize("NFD", m.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in m if unicodedata.category(c) != "Mn"))


def propre(m):
    return m.strip().strip(".,;:!?…\"«»").replace("...", "")


def hms(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("--mots")
    ap.add_argument("--texte", default="generation/voix/texte-fr.txt")
    ap.add_argument("--taille", type=int, default=58)
    ap.add_argument("--hauteur", type=float, default=0.68)
    ap.add_argument("--police", default="Arial Rounded MT Bold")
    ap.add_argument("--vitesse", type=float, default=1.0, help="voix accélérée de ce facteur (monter_rythme.py)")
    ap.add_argument("--sortie")
    a = ap.parse_args()
    d = Path(a.dossier)
    fm = Path(a.mots) if a.mots else sorted((d / "generation/voix").glob("mots-voix-fr*.json"))[-1]
    if not fm.is_absolute() and not fm.exists():
        fm = d / fm
    brut = [dict(w, debut=w["debut"] / a.vitesse, fin=w["fin"] / a.vitesse) for w in json.loads(fm.read_text(encoding="utf-8"))]
    # la transcription coupe « c'était » en « c » + « 'était » : on recolle
    mots = []
    for w in brut:
        if mots and w["mot"].startswith("'"):
            mots[-1] = {"mot": mots[-1]["mot"] + w["mot"], "debut": mots[-1]["debut"], "fin": w["fin"]}
        else:
            mots.append(dict(w))
    texte = [t for t in (d / a.texte).read_text(encoding="utf-8").split() if propre(t)]
    A, B = [norm(w["mot"]) for w in mots], [norm(t) for t in texte]
    sortie = []   # (mot écrit, début, fin)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op == "delete":
            continue
        if i2 > i1:
            t0, t1 = mots[i1]["debut"], mots[i2 - 1]["fin"]
        else:   # mot écrit absent de la transcription : on le colle au mot d'avant
            t0 = sortie[-1][2] if sortie else 0.0
            t1 = t0 + 0.25
        n = j2 - j1
        if op == "equal" or n == i2 - i1:
            for k in range(n):
                w = mots[i1 + k]
                sortie.append((propre(texte[j1 + k]), w["debut"], w["fin"]))
        else:
            for k in range(n):
                sortie.append((propre(texte[j1 + k]), t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n))
    y = int(1280 * a.hauteur)
    lignes = []
    for k, (m, t0, t1) in enumerate(sortie):
        suite = sortie[k + 1][1] if k + 1 < len(sortie) else t1 + 0.3
        fin = suite if suite - t1 < 0.35 else t1 + 0.15   # le mot reste affiché jusqu'au suivant, sauf vraie pause
        lignes.append(f"Dialogue: 0,{hms(t0)},{hms(max(fin, t0 + 0.12))},Mot,,0,0,0,,{{\\pos(360,{y})}}{m}")
    ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Mot,{a.police},{a.taille},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,0,2,5,20,20,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(lignes) + "\n"
    out = Path(a.sortie) if a.sortie else d / "generation/sous-titres.ass"
    out.write_text(ass, encoding="utf-8")
    print(f"ok → {out} ({len(sortie)} mots)")
    print(" ".join(m for m, _, _ in sortie))


if __name__ == "__main__":
    main()
