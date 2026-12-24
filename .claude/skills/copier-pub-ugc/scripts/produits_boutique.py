#!/usr/bin/env python3
"""Retrouve la boutique concurrente et les produits vus dans la pub (étape 1 du skill copier-pub-ugc). Gratuit.

Donne toujours la boutique et chaque produit de la pub (nom, prix, adresse vérifiée de sa page) pour qu'on puisse vérifier.

On part de la page où la pub envoie (landingPageUrl Trendtrack, ou le lien « En savoir plus » de la Bibliothèque Meta).
Pour une boutique Shopify : lit /products/<adresse>.json (le produit de la pub) puis cherche dans tout le catalogue
(/products.json) les produits qui contiennent les mots donnés (ex. ce qu'on voit ou entend dans la vidéo).
Écrit <dossier>/produits-concurrent.json + télécharge les photos de chaque produit dans <dossier>/produit-concurrent/.

    python3 produits_boutique.py <dossier> <lien de la page de la pub> [--mots "nom du produit" …]
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import argparse
import json
import os
import re
import subprocess
import urllib.parse
from pathlib import Path


def get(url):
    r = subprocess.run(["curl", "-s", "-L", "-m", "25", "-A", "Mozilla/5.0", url], capture_output=True)
    return r.stdout.decode("utf-8", "ignore")


def code(url):
    return subprocess.run(["curl", "-s", "-L", "-m", "25", "-A", "Mozilla/5.0", "-o", os.devnull, "-w", "%{http_code}", url],
                          capture_output=True, text=True).stdout


def fiche(base, p):
    texte = " ".join(re.sub("<[^>]+>", " ", p.get("body_html") or "").split())
    return {"nom": p["title"], "adresse": f"{base}/products/{p['handle']}", "prix": (p.get("variants") or [{}])[0].get("price"),
            "photos": [i["src"].split("?")[0] for i in p.get("images", [])], "description": texte[:300]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dossier")
    ap.add_argument("lien")
    ap.add_argument("--mots", nargs="*", default=[])
    a = ap.parse_args()
    d = Path(a.dossier)
    u = urllib.parse.urlparse(a.lien)
    base = f"{u.scheme}://{u.netloc}"
    res = {"boutique": u.netloc, "page_de_la_pub": a.lien, "shopify": False, "produit_de_la_pub": None, "autres_produits": []}
    m = re.search(r"/products/([^/?#]+)", u.path)
    if m:
        try:
            p = json.loads(get(f"{base}/products/{m.group(1)}.json"))["product"]
            res["shopify"] = True
            res["produit_de_la_pub"] = fiche(base, p)
        except Exception:
            pass
    if a.mots:
        vus = {res["produit_de_la_pub"]["nom"]} if res["produit_de_la_pub"] else set()
        for page in range(1, 6):
            try:
                ps = json.loads(get(f"{base}/products.json?limit=250&page={page}"))["products"]
            except Exception:
                break
            if not ps:
                break
            res["shopify"] = True
            for p in ps:
                t = (p["title"] + " " + (p.get("body_html") or "")).lower()
                if any(w.lower() in t for w in a.mots) and p["title"] not in vus:
                    vus.add(p["title"])
                    res["autres_produits"].append(fiche(base, p))
    # chaque adresse vérifiée (la page répond-elle ?)
    for f in ([res["produit_de_la_pub"]] if res["produit_de_la_pub"] else []) + res["autres_produits"]:
        f["verifie"] = code(f["adresse"]) == "200"
    # les photos, pour le choix « le même produit » ou « le même produit avec ta marque »
    dp = d / "produit-concurrent"
    dp.mkdir(parents=True, exist_ok=True)
    for k, f in enumerate(([res["produit_de_la_pub"]] if res["produit_de_la_pub"] else []) + res["autres_produits"], 1):
        for j, src in enumerate(f["photos"][:6], 1):
            ext = Path(urllib.parse.urlparse(src).path).suffix or ".jpg"
            out = dp / f"produit{k}-photo{j}{ext}"
            subprocess.run(["curl", "-s", "-m", "25", "-A", "Mozilla/5.0", "-o", str(out), src + "?width=1200"])
        f["photos_locales"] = sorted(str(x.relative_to(d)) for x in dp.glob(f"produit{k}-photo*"))
    (d / "produits-concurrent.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Boutique : {res['boutique']} ({'Shopify' if res['shopify'] else 'pas Shopify : chercher à la main'})")
    for titre, f in [("Produit de la pub", res["produit_de_la_pub"])] + [("Autre produit", x) for x in res["autres_produits"]]:
        if f:
            print(f"- {titre} : {f['nom']} · {f['prix']} · {f['adresse']} · {'✅ page vérifiée' if f['verifie'] else '⚠️ page à vérifier'} · {len(f['photos'])} photos")


if __name__ == "__main__":
    main()
