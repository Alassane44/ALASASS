#!/usr/bin/env python3
"""Classe des voix d'un catalogue (extraits gratuits) de la plus proche à la plus lointaine d'une voix d'origine
(étape 7 du skill copier-pub-ugc). Gratuit, en local, rien n'est généré.

Mesures : hauteur médiane (Hz), variations de hauteur (voix expressive ou plate), voix plus ou moins « soufflée / éraillée »
(netteté des vibrations), brillance (son plus clair ou plus sourd). L'oreille tranche : c'est un premier tri.

    python voix_proches.py <extrait_origine.mp3> <dossier des extraits> [--top 6] [--json sortie.json]
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

from chemins import FF
SR = 16000


def lire(f, debut=None, fin=None):
    cmd = [f"{FF}/ffmpeg", "-v", "error"]
    if debut is not None:
        cmd += ["-ss", str(debut), "-to", str(fin)]
    cmd += ["-i", str(f), "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, dtype=np.int16).astype(float) / 32768
    return x[: SR * 25]


def mesures(x):
    fr = 640
    f0, nette, brill = [], [], []
    for i in range(0, len(x) - fr, fr // 2):
        f = x[i:i + fr] - x[i:i + fr].mean()
        if np.sqrt((f ** 2).mean()) < 0.02:
            continue
        ac = np.correlate(f, f, "full")[fr - 1:]
        lo, hi = SR // 400, SR // 70
        k = lo + int(np.argmax(ac[lo:hi]))
        r = ac[k] / ac[0]
        if r > 0.4:
            f0.append(SR / k)
            nette.append(r)
            sp = np.abs(np.fft.rfft(f * np.hanning(fr)))
            fq = np.fft.rfftfreq(fr, 1 / SR)
            brill.append((sp * fq).sum() / sp.sum())
    if len(f0) < 10:
        return None
    f0 = np.array(f0)
    st = 12 * np.log2(f0 / np.median(f0))
    return {"hauteur_hz": round(float(np.median(f0)), 1), "variations_demi_tons": round(float(np.std(st)), 2),
            "nettete": round(float(np.mean(nette)), 3), "brillance_hz": round(float(np.median(brill)), 0)}


def distance(a, b):
    return (abs(12 * np.log2(a["hauteur_hz"] / b["hauteur_hz"])) / 2.0            # 2 demi-tons = 1 point
            + abs(a["variations_demi_tons"] - b["variations_demi_tons"]) / 1.0
            + abs(a["nettete"] - b["nettete"]) / 0.05
            + abs(a["brillance_hz"] - b["brillance_hz"]) / 400)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("origine")
    ap.add_argument("dossier")
    ap.add_argument("--top", type=int, default=6)
    ap.add_argument("--json")
    a = ap.parse_args()
    ref = mesures(lire(a.origine))
    print("ORIGINE", ref)
    res = []
    for f in sorted(Path(a.dossier).iterdir()):
        if f.suffix.lower() not in (".mp3", ".wav"):
            continue
        m = mesures(lire(f))
        if m:
            res.append({"voix": f.stem, "fichier": str(f), **m, "distance": round(float(distance(ref, m)), 2)})
    res.sort(key=lambda r: r["distance"])
    for r in res[: a.top]:
        print(f"{r['voix']:10s} distance {r['distance']:5.2f} · {r['hauteur_hz']} Hz · variations {r['variations_demi_tons']} · "
              f"netteté {r['nettete']} · brillance {r['brillance_hz']}")
    if a.json:
        Path(a.json).write_text(json.dumps({"origine": ref, "classement": res}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
