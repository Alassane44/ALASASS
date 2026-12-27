# 09. Tester sur Meta, itérer les gagnantes, apprendre

Sources : fichiers 07 (roadmap), 08 (KPI et CPA cible), 16 (structure CBO).

## 1. Nommage (obligatoire, pour retrouver ce qui gagne)

`ZLV_<MARCHÉ>_<ID>_<FUNNEL>_<Angle>_<Format>_<Variante>`
- MARCHÉ : `CH` ou `IT`
- ID : `V23` (vidéo), `S20` (statique) : numéro suivant dans `productions/JOURNAL_PUBS.md`
- FUNNEL : `TOFU`, `MOFU`, `BOFU`
- Angle : un mot (`Cloni`, `CuteSoffocata`, `Specchio`, `Doccia`, `Pacco`, `Routine`…)
- Format : `UGC`, `Talking`, `Drama`, `POV`, `Oggetti`, `Cartoon`, `Unboxing`, `Motion`, `Musical`, `Statica`
- Variante : `H1`, `H2`, `H3` (hook), `A`, `B`…
Exemple : `ZLV_CH_V23_MOFU_Pacco_Talking_H1`.

## 2. Itérer une gagnante : une seule variable à la fois

Une pub est « gagnante » quand elle a dépensé au moins 1 à 1,5 CPA cible et que son CPA est sous le CPA cible du marché (CH et IT calculés séparément, fichier 08). Les coûts par commande sont encore **I** : sans eux, compare au CPA moyen du compte et dis-le.

Ordre des itérations, du plus rentable au moins rentable :
1. **Les 3 premières secondes** : 3 nouveaux hooks (image + texte + première phrase), le reste identique.
2. **Le personnage** : même script, autre avatar (Giulia 52 ans → Chiara 36 ans).
3. **La voix** : autre voix ou autre rythme.
4. **Le format** : même script en UGC, en cartoon, en motion design.
5. **L'angle** : même format, autre angle.
6. **L'offre affichée** : bandeau, ordre des cadeaux, prix par barretta.
7. **La durée** : version 15 s et version 45 s.

On garde tout ce qui a gagné, on ne change qu'une chose : sinon on ne sait pas ce qui a fait la différence.

## 3. Règles de décision (rappel, c'est Alass qui décide)

- Ne pas couper une pub après 2 jours sans comparer sa dépense au CPA cible.
- Ne rien modifier sur Meta sans l'accord explicite d'Alass. Tu peux préparer des brouillons quand il le demande ; il publie lui-même.
- Les décisions de budget relèvent du media buyer (skill `media-buyer-alass` s'il est installé).

## 4. Le journal des pubs (`marketing/ZALVYO_Marketing/productions/JOURNAL_PUBS.md`)

Une ligne par pub produite :

| ID | Date | Origine (gagnante répliquée / itération de / nouveau) | Marché | Funnel | Avatar | Angle | Format | Personnage | Hook | Crédits | Statut (script / produit / en test / gagnante / perdante) | Résultat (dépense, CPA, ROAS, CTR, hook rate) | Leçon |

Quand Alass donne des résultats, tu remplis la colonne Résultat et tu écris **une leçon** (« le hook confession bat le hook ordre en CH », « Giulia > Chiara sur AV-02 »). Avant chaque nouveau concept, tu relis les leçons.

## 5. Indicateurs à lire

- **Hook rate** (vues 3 s ÷ impressions) : > 30 % = bon hook.
- **Hold rate** (vues 15 s ou ThruPlay ÷ vues 3 s) : le milieu tient-il ?
- **CTR lien** : > 1 % correct en cosmétique.
- **CPA** et **ROAS** par marché (CH et IT séparés).
Hook rate bas → refaire les 3 premières secondes. Hook bon mais CTR bas → refaire le milieu et l'offre. CTR bon mais CPA haut → regarder la page produit et l'offre (Alass décide, on ne touche pas la page).
