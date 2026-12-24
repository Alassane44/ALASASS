#!/usr/bin/env python3
"""Devis d'une copie de pub UGC : Kie.ai contre Higgsfield (étape 5 du skill copier-pub-ugc). Gratuit.

Comme dans les vraies UGC, plusieurs plans qui se suivent viennent d'une même prise, coupée au montage (coupes sèches,
rapprochements) : on regroupe donc les plans consécutifs du même genre (parlés / sans parole) en « prises » de 8 s
maximum (Veo 3.1) ou 15 s (Kling, Wan, Seedance), une image de départ par prise, puis le montage recoupe aux horaires
de l'original. Lit <dossier>/analyse/plans.json, fiche.json (types), choix.json (duree_s, methode_voix) et tarifs.json.
Écrit <dossier>/devis.json.

    python3 .claude/skills/copier-pub-ugc/scripts/devis.py <dossier>
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import json
import math
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
T = json.loads((ICI / "tarifs.json").read_text(encoding="utf-8"))
K, H = T["kie"], T["higgsfield"]


def lire(p, defaut):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else defaut


def famille(t):
    return "texte" if t == "texte" else ("parle" if t == "parle" else "sans_parole")


REGROUPER = True   # mis à False par main() quand choix.json dit "regrouper": false (best-of : chaque plan = une action différente)


def prises(plans, max_s):
    """Regroupe les plans consécutifs de la même famille, sans dépasser max_s secondes par prise.
    Sans regroupement (best-of, plans tous différents) : une prise = un plan = une image de départ."""
    if not REGROUPER:
        return [{"famille": p["famille"], "plans": [p["plan"]], "duree": p["duree"]} for p in plans]
    out = []
    for p in plans:
        if out and out[-1]["famille"] == p["famille"] and out[-1]["duree"] + p["duree"] <= max_s + 0.01:
            out[-1]["plans"].append(p["plan"]); out[-1]["duree"] = round(out[-1]["duree"] + p["duree"], 2)
        else:
            out.append({"famille": p["famille"], "plans": [p["plan"]], "duree": p["duree"]})
    return out


def chiffrer(liste, fournisseur, methode):
    """Coût en crédits d'une liste de prises pour un fournisseur et une méthode. Renvoie (total, lignes)."""
    lignes, total = [], 0
    for b in liste:
        d = b["duree"]
        if b["famille"] == "texte":
            c, comm, img = 0, "fait au montage", 0
        elif fournisseur == "kie":
            img = K["image_nano_banana_pro_2k"]
            if b["famille"] == "parle" and methode == "rapide":
                c, comm = K["veo31_fast_720p_par_video"], f"Veo 3.1 Fast {math.ceil(d)} s (voix incluse)"
            elif b["famille"] == "parle":
                dd = max(d, 3)
                if K.get("kling_avatar_std_par_s"):
                    c, comm = math.ceil(dd * K["kling_avatar_std_par_s"]), "Kling AI Avatar (image + voix)"
                else:
                    c, comm = math.ceil(dd * (K["kling30_std_sans_son_par_s"] + K["levres_volcengine_par_s"])), f"Kling 3.0 {dd:.0f} s + lèvres recalées"
            else:
                veo, kl = K["veo31_fast_720p_par_video"], math.ceil(max(d, 3) * K["kling30_std_sans_son_par_s"])
                c, comm = (veo, "Veo 3.1 Fast sans parole") if veo <= kl else (kl, "Kling 3.0 sans son")
        else:
            img = H["image_nano_banana_pro"]
            if b["famille"] == "parle" and methode == "rapide":
                c, comm = H["veo31_fast_8s"], f"Veo 3.1 Fast {math.ceil(d)} s (voix incluse)"
            elif b["famille"] == "parle":
                dd = max(d, 2)
                c, comm = round(dd * H["wan27_720p_par_s"], 2), f"Wan 2.7 {dd:.0f} s (image + voix)"
            else:
                sm = max(d, H["seedance20_mini_min_s"]) * H["seedance20_mini_par_s"]
                kl = max(d, 3) * H["kling30_std_sans_son_par_s"]
                c, comm = (round(sm, 2), "Seedance 2.0 Mini") if sm <= kl else (round(kl, 2), "Kling 3.0 sans son")
        total += c + img
        lignes.append({**b, "credits": c, "image": img, "comment": comm})
    return round(total, 2), lignes


def main():
    dossier = Path(sys.argv[1])
    plans = lire(dossier / "analyse/plans.json", [])
    fiche = lire(dossier / "fiche.json", {})
    choix = lire(dossier / "choix.json", {})
    types = {p["plan"]: p.get("type", "parle") for p in fiche.get("plans", [])}
    voulu = choix.get("duree_s") or (plans[-1]["fin"] if plans else 0)
    methode = choix.get("methode_voix", "propre")
    global REGROUPER
    REGROUPER = choix.get("regrouper", True)
    gardes = []
    for p in plans:
        if p["debut"] >= voulu:
            break
        gardes.append({"plan": p["plan"], "famille": famille(types.get(p["plan"], "parle")),
                       "duree": round(min(p["fin"], voulu) - p["debut"], 2)})
    max_parle = 8 if methode == "rapide" else 15
    res = {}
    for f, usd in (("kie", K["usd_par_credit"]), ("higgsfield", H["usd_par_credit_estime"])):
        # prises parlées : 8 s (Veo) ou 15 s ; prises sans parole : 8 s (Veo) chez Kie, 15 s (Seedance/Kling) chez Higgsfield
        liste = prises([p for p in gardes], max_parle if f == "higgsfield" or methode == "rapide" else 15)
        if f == "kie":
            liste = [b2 for b in liste for b2 in ([b] if b["famille"] != "sans_parole" or b["duree"] <= 8 else prises(
                [{"plan": n, "famille": "sans_parole", "duree": next(g["duree"] for g in gardes if g["plan"] == n)} for n in b["plans"]], 8))]
        total, lignes = chiffrer(liste, f, methode)
        res[f] = {"credits": total, "usd": round(total * usd, 2), "prises": lignes}
    a_voir = []
    if methode == "propre" and any(g["famille"] == "parle" for g in gardes):
        a_voir.append("la voix (ElevenLabs) : prix non publié, quelques centimes — relevé au premier essai")
        if not K.get("kling_avatar_std_par_s"):
            a_voir.append("Kie : Kling AI Avatar sans prix publié — le devis prend Kling 3.0 + lèvres recalées à la place")
    devis = {"releve_le": T["releve_le"], "duree_voulue_s": voulu, "methode_voix": methode, "nb_plans": len(gardes), "regrouper": REGROUPER,
             "kie": res["kie"], "higgsfield": res["higgsfield"],
             "moins_cher": "Kie.ai" if res["kie"]["usd"] <= res["higgsfield"]["usd"] else "Higgsfield",
             "avec_rates_x2_usd": {"kie": round(res["kie"]["usd"] * 2, 2), "higgsfield": round(res["higgsfield"]["usd"] * 2, 2)},
             "a_verifier": a_voir,
             "note": "Higgsfield en $ = estimation (≈ 0,045 $ le crédit, sites tiers). Compter × 2 : environ une prise sur deux est à refaire."}
    (dossier / "devis.json").write_text(json.dumps(devis, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Devis — {len(gardes)} plans, {voulu} s, plans parlés : méthode {methode}")
    for f in ("kie", "higgsfield"):
        print(f"\n{f.upper()} — {len(res[f]['prises'])} prises")
        for b in res[f]["prises"]:
            print(f"  plans {','.join(map(str, b['plans'])):12} {b['famille']:11} {b['duree']:>5} s  vidéo {b['credits']:>6} cr + image {b['image']:>3} cr  ({b['comment']})")
        print(f"  TOTAL {res[f]['credits']} cr = {res[f]['usd']} $ (× 2 avec les ratés : {round(res[f]['usd'] * 2, 2)} $)")
    for a in a_voir:
        print("À vérifier :", a)


if __name__ == "__main__":
    main()
