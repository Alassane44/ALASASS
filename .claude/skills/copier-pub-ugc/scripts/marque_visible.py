#!/usr/bin/env python3
"""Repère les moments où la MARQUE du concurrent se voit à l'écran (produit en gros plan, emballage déballé, texte)
— étape 3 du skill copier-pub-ugc. Gratuit, sur le Mac (reconnaissance de texte intégrée au Mac, lire_texte.py).

Dit de telle seconde à telle seconde, à tel plan, où l'on voit le produit et sa marque (pour y mettre la nouvelle marque).

Lit 4 images par seconde de <dossier>/original.mp4, y cherche les mots donnés (le nom de la marque, ses produits) et
tout texte écrit sur le produit, puis regroupe en passages « de telle seconde à telle seconde » rattachés aux plans
(analyse/plans.json). Écrit <dossier>/analyse/marque.json + des images entourées en rouge dans analyse/marque/.
⚠️ Une étiquette floue, petite ou de biais peut échapper à la lecture : Claude vérifie aussi à l'œil chaque plan où le
produit est montré (fiche.json → « marque_visible »).

    python3 marque_visible.py <dossier> --mots "nom de la marque" "nom du produit"     (≈ 1 min par minute de vidéo)
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw

ICI = Path(__file__).resolve().parent
from chemins import FF


RACINE = ICI.parents[3]
from chemins import PY   # le Python qui a pyobjc-framework-Vision


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("--mots", nargs="+", required=True, help="nom de la marque et des produits (minuscules ou non)")
    ap.add_argument("--par-seconde", type=float, default=4)
    a = ap.parse_args()
    d = Path(a.dossier)
    tmp = d / "analyse/.images-marque"
    tmp.mkdir(parents=True, exist_ok=True)
    for f in tmp.glob("*.jpg"):
        f.unlink()
    subprocess.run([f"{FF}/ffmpeg", "-v", "error", "-y", "-i", str(d / "original.mp4"), "-vf", f"fps={a.par_seconde}",
                    "-q:v", "2", str(tmp / "i%05d.jpg")], check=True)
    imgs = sorted(tmp.glob("i*.jpg"))
    sortie = subprocess.run([str(PY), str(ICI / "lire_texte.py"), *map(str, imgs)], capture_output=True, text=True).stdout
    mots = [m.lower() for m in a.mots]
    plans = json.loads((d / "analyse/plans.json").read_text(encoding="utf-8")) if (d / "analyse/plans.json").exists() else []
    vus = []
    for ligne in sortie.splitlines():
        r = json.loads(ligne)
        t = (int(Path(r["image"]).stem[1:]) - 1) / a.par_seconde
        hits = [x for x in r.get("textes", []) if any(m in x["t"].lower() for m in mots)]
        if hits:
            vus.append({"t": round(t, 2), "image": r["image"], "textes": hits})
    # regrouper en passages (moins de 0,6 s entre deux détections)
    passages = []
    for v in vus:
        if passages and v["t"] - passages[-1]["a"] <= 0.6:
            passages[-1]["a"] = v["t"]; passages[-1]["vus"].append(v)
        else:
            passages.append({"de": v["t"], "a": v["t"], "vus": [v]})
    (d / "analyse/marque").mkdir(exist_ok=True)
    res = []
    for k, p in enumerate(passages, 1):
        a_ = p["a"] + 1 / a.par_seconde
        nums = sorted({q["plan"] for q in plans if q["debut"] < a_ and q["fin"] > p["de"]})
        meilleur = max(p["vus"], key=lambda v: max(x["h"] for x in v["textes"]))
        im = Image.open(meilleur["image"]).convert("RGB")
        dr = ImageDraw.Draw(im)
        W, H = im.size
        for x in meilleur["textes"]:
            dr.rectangle([x["x"] * W - 6, x["y"] * H - 6, (x["x"] + x["w"]) * W + 6, (x["y"] + x["h"]) * H + 6], outline=(255, 0, 0), width=5)
        nom = f"marque-{k:02d}_{p['de']:.1f}s.jpg"
        im.save(d / "analyse/marque" / nom, quality=88)
        taille = max(x["h"] for v in p["vus"] for x in v["textes"])
        res.append({"de": p["de"], "a": round(a_, 2), "plans": nums, "textes_lus": sorted({x["t"] for v in p["vus"] for x in v["textes"]}),
                    "taille": "gros plan (bien lisible)" if taille > 0.03 else "petit / de loin", "image": f"analyse/marque/{nom}"})
    (d / "analyse/marque.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    for f in tmp.glob("*.jpg"):
        f.unlink()
    tmp.rmdir()
    if not res:
        print("Marque lue nulle part (vérifier quand même à l'œil les plans où le produit est montré).")
    for r in res:
        print(f"{r['de']:.1f}–{r['a']:.1f} s · plan(s) {', '.join(map(str, r['plans'])) or '?'} · {r['taille']} · lu : {' / '.join(r['textes_lus'])}")


if __name__ == "__main__":
    main()
