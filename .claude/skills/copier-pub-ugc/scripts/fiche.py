#!/usr/bin/env python3
"""La fiche de copie à montrer à l'utilisateur (étape 4 du skill copier-pub-ugc) : <dossier>/FICHE.html. Gratuit.

Rassemble : l'analyse automatique (analyse/*.json, images des plans), ce que Claude a noté (fiche.json), ses réponses
(choix.json) et le devis (devis.json) s'ils existent. Les images sont lues à côté (ouvrir la page dans Chrome).

    python3 .claude/skills/copier-pub-ugc/scripts/fiche.py <dossier>
"""
import chemins  # noqa: F401  (relance avec le Python du skill si besoin)
import html
import json
import sys
from pathlib import Path


def lire(p, defaut):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else defaut


def e(x):
    return html.escape(str(x if x is not None else ""))


def main():
    d = Path(sys.argv[1])
    inf = lire(d / "analyse/infos.json", {})
    plans = lire(d / "analyse/plans.json", [])
    scr = lire(d / "analyse/script.json", {"phrases": [], "langue": "?"})
    son = lire(d / "analyse/son.json", {})
    fiche = lire(d / "fiche.json", {})
    choix = lire(d / "choix.json", {})
    devis = lire(d / "devis.json", None)
    notes = {p["plan"]: p for p in fiche.get("plans", [])}
    pub, glob = fiche.get("pub", {}), fiche.get("global", {})

    lignes = []
    for p in plans:
        n = notes.get(p["plan"], {})
        dit = " ".join(ph["texte"] for ph in scr["phrases"] if p["debut"] <= ph["debut"] < p["fin"])
        vu = " · ".join(f"<b>{k}</b> {e(n[k])}" for k in ("cadrage", "personne", "produit", "marque_visible", "decor", "texte_ecran", "animation", "mouvement") if n.get(k))
        lignes.append(f"<tr><td><img src='analyse/plans/{e(p['image'])}'></td><td><b>{p['plan']}</b><br>{p['debut']:.1f}–{p['fin']:.1f} s"
                      f"<br><span class='type'>{e(n.get('type', '?'))}</span></td><td>{vu or '<i>à remplir</i>'}</td><td>{e(n.get('dit') or dit)}</td></tr>")

    glob_html = "".join(f"<li><b>{e(k)}</b> : {e(v if not isinstance(v, list) else ', '.join(map(str, v)))}</li>"
                        for k, v in glob.items() if k != "structure")
    struct = "".join(f"<li><b>{e(s.get('etape'))}</b> ({s.get('de')}–{s.get('a')} s) : {e(s.get('resume'))}</li>" for s in glob.get("structure", []))
    qs = ""
    for i, q in enumerate(fiche.get("questions", []), 1):
        opts = "".join(f"<li>{'⭐ ' if j == q.get('reco') else ''}{e(o)}</li>" for j, o in enumerate(q.get("options", [])))
        rep = choix.get(q.get("cle"))
        qs += f"<div class='q'><b>{i}. {e(q.get('question'))}</b><ol>{opts}</ol>{f'<p class=rep>Ta réponse : {e(rep)}</p>' if rep else ''}</div>"
    dv = ""
    if devis:
        for f, nom in (("kie", "Kie.ai"), ("higgsfield", "Higgsfield")):
            x = devis[f]
            rows = "".join(f"<tr><td>{', '.join(map(str, b['plans']))}</td><td>{e(b['famille'])}</td><td>{b['duree']} s</td>"
                           f"<td>{b['credits']} cr + image {b['image']} cr</td><td><small>{e(b['comment'])}</small></td></tr>" for b in x["prises"])
            dv += (f"<h3>{nom} — {len(x['prises'])} prises · <b>{x['credits']} crédits ≈ {x['usd']} $</b> (× 2 avec les ratés : {round(x['usd'] * 2, 2)} $)</h3>"
                   f"<table class='devis'><tr><th>Plans</th><th>Genre</th><th>Durée</th><th>Prix</th><th>Comment</th></tr>{rows}</table>")
        dv += (f"<p class='total'>Le moins cher : <b>{e(devis['moins_cher'])}</b> · durée visée {devis['duree_voulue_s']} s · plans parlés : méthode {e(devis['methode_voix'])}</p>"
               + "".join(f"<p class='alerte'>À vérifier : {e(a)}</p>" for a in devis.get("a_verifier", []))
               + f"<p class='petit'>Prix relevés le {e(devis['releve_le'])}. {e(devis['note'])}</p>")
        for extra in sorted(d.glob("devis-*.json")):
            x = lire(extra, {})
            if x:
                dv += (f"<p class='petit'>Variante <b>{e(extra.stem.replace('devis-', ''))}</b> : Kie.ai {x['kie']['usd']} $ · Higgsfield ≈ {x['higgsfield']['usd']} $</p>")

    # la boutique et les produits du concurrent (produits_boutique.py) + où se voit sa marque (marque_visible.py)
    pc = lire(d / "produits-concurrent.json", None)
    bout = ""
    if pc:
        prods = ([pc["produit_de_la_pub"]] if pc.get("produit_de_la_pub") else []) + pc.get("autres_produits", [])
        lis = "".join(f"<li><a href='{e(x['adresse'])}'>{e(x['nom'])}</a> · {e(x['prix'])} · {'✅ page vérifiée' if x.get('verifie') else '⚠️ à vérifier'}"
                      + "".join(f"<img class='mini' src='{e(ph)}'>" for ph in x.get("photos_locales", [])[:3]) + "</li>" for x in prods)
        bout = f"<section><h2>La boutique du concurrent : {e(pc['boutique'])}</h2><p class='gris'>La pub envoie vers : {e(pc['page_de_la_pub'])}</p><ul>{lis}</ul></section>"
    mq = lire(d / "analyse/marque.json", [])
    a_oeil = [(n["plan"], n["marque_visible"]) for n in fiche.get("plans", []) if n.get("marque_visible") and not str(n["marque_visible"]).lower().startswith("non")]
    marque_html = ""
    if mq or a_oeil:
        lignes_m = "".join(f"<tr><td><img src='{e(m['image'])}'></td><td>{m['de']:.1f}–{m['a']:.1f} s</td><td>{', '.join(map(str, m['plans']))}</td>"
                           f"<td>{e(m['taille'])}</td><td>{e(' / '.join(m['textes_lus']))}</td></tr>" for m in mq)
        oeil = "".join(f"<li>plan {n} : {e(v)}</li>" for n, v in a_oeil)
        marque_html = (f"<section><h2>Où on voit la marque du concurrent</h2><p>Sur la copie, à ces endroits : <b>ta marque</b> "
                       f"(ou ton produit), jamais la sienne.</p>{f'<table><tr><th>Image</th><th>Quand</th><th>Plans</th><th>Taille</th><th>Lu</th></tr>{lignes_m}</table>' if lignes_m else ''}"
                       f"{f'<h3>Vu à l oeil, plan par plan</h3><ul>{oeil}</ul>' if oeil else ''}</section>")

    page = f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Fiche de copie UGC</title><style>
:root{{--fond:#141416;--carte:#1f1f23;--texte:#f2f2f2;--gris:#a9a9b2;--jaune:#ffd400;}}
@media (prefers-color-scheme: light){{:root:not([data-theme="dark"]){{--fond:#f4f4f6;--carte:#fff;--texte:#141416;--gris:#55555e;}}}}
:root[data-theme="light"]{{--fond:#f4f4f6;--carte:#fff;--texte:#141416;--gris:#55555e;}}
body{{margin:0;background:var(--fond);color:var(--texte);font-family:-apple-system,system-ui,sans-serif;}}
main{{max-width:1200px;margin:auto;padding:16px;}} section{{background:var(--carte);border-radius:14px;padding:16px;margin:14px 0;}}
h1{{font-size:26px;margin:8px 0;}} h2{{margin:0 0 10px;font-size:19px;}} .gris,.petit{{color:var(--gris);}} .petit{{font-size:12px;}}
table{{width:100%;border-collapse:collapse;}} td,th{{border-top:1px solid #3333;padding:8px;vertical-align:top;text-align:left;font-size:14px;}}
td img{{width:110px;border-radius:8px;}} h3{{font-size:16px;margin:14px 0 6px;}} .type{{display:inline-block;margin-top:4px;background:var(--jaune);color:#111;border-radius:6px;padding:1px 7px;font-weight:800;font-size:12px;}}
video{{width:240px;border-radius:10px;}} .q{{margin:10px 0;}} .q ol{{margin:4px 0;}} .rep{{color:#3c3;font-weight:700;}} .total{{font-size:16px;}} .alerte{{color:#e6a700;}}
.planche{{width:100%;border-radius:10px;}} img.mini{{width:60px;height:60px;object-fit:cover;border-radius:6px;margin-left:6px;vertical-align:middle;}}
</style></head><body><main>
<h1>Fiche de copie — {e(pub.get('marque', d.name))}</h1>
<p class="gris">{e(pub.get('vraie_ugc_ou_ia', ''))} · {e(pub.get('chiffres', ''))} · durée {inf.get('duree', '?')} s · {len(plans)} plans · langue {e(scr.get('langue'))} ·
voix {e(son.get('voix'))} ({son.get('hauteur_voix_hz')} Hz, {son.get('mots_par_seconde')} mots/s) · fond sonore : {e(son.get('fond_sonore'))}</p>
<section><h2>L'original</h2><video src="original.mp4" controls preload="metadata"></video> <img class="planche" src="analyse/PLANCHE-plans.jpg"></section>
{bout}{marque_html}<section><h2>Ce que j'ai détecté</h2><ul>{glob_html or '<li><i>à remplir (fiche.json)</i></li>'}</ul>{f'<h2>La structure</h2><ul>{struct}</ul>' if struct else ''}
{f"<p class='alerte'>Signes d'IA : {e(pub['signes_ia'])}</p>" if pub.get('signes_ia') else ''}</section>
<section><h2>Plan par plan</h2><table><tr><th>Image</th><th>Plan</th><th>Ce qu'on voit</th><th>Ce qui est dit</th></tr>{''.join(lignes)}</table></section>
<section><h2>Mes questions</h2>{qs or '<p class=gris>à remplir (fiche.json → questions)</p>'}</section>
<section><h2>Le devis</h2>{dv or '<p class=gris>pas encore calculé (devis.py)</p>'}</section>
</main></body></html>"""
    (d / "FICHE.html").write_text(page, encoding="utf-8")
    print("ok", d / "FICHE.html")


if __name__ == "__main__":
    main()
