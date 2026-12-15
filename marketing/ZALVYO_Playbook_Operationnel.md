---
name: zalvyo-marketing-copywriting
description: Guide réutilisable de recherche marché, Voice of Customer, avatars, mécanismes RMBC/PAS, offres, funnel, création et itération publicitaire TOFU/MOFU/BOFU, analyse Meta et scaling rentable pour ZALVYO. À charger dans un projet ChatGPT ou Claude lors des missions marketing et créatives.
---

# ZALVYO — Playbook opérationnel / instructions de compétence

Version 1.0 — 15 décembre 2026  
Complément du prompt maître `ZALVYO_Prompt_Maitre_Marketing_Copywriting.md`. Ce document est un référentiel portable à joindre à une IA, non une compétence installée chez un fournisseur.

## Sommaire

1. Schéma de fonctionnement et rôles
2. Prompts de lancement (12 missions)
3. Recherche, preuves et fiche avatar
4. Matrice de conscience × funnel et sophistication
5. Brief créatif, script et déclinaisons
6. Landing page / offre / post-achat
7. Testing, diagnostic et journal d'apprentissage
8. Exercices d'évaluation et critères de qualité
9. Correspondance avec les captures et le résumé de Matteo

## 1. Schéma de fonctionnement

```text
Sources réelles (clients, Amazon, Reddit, communautés, ads, avis)
                             │
                      01 Evidence / VOC
                             ↓
                  02 Marché + avatars + désirs
                             ↓
                  03 Concurrence + sophistication
                             ↓
                   04 UMP / UMS / USP + preuves
                             ↓
                   05 Offre + marge réelle + funnel
                             ↓
            06 Matrice awareness × funnel × angle × format
                             ↓
             07 Brief RMBC → script PAS → créa produite
                             ↓
                     08 Validation par Alass
                             ↓
            09 Tests Meta + landing à variables contrôlées
                             ↓
            10 Résultat : dépenser / retenir / améliorer ?
                             ↓
               11 Journal d'apprentissage et itérations
                             ↺
```

**Une création = une hypothèse. Une hypothèse = un signal documenté. Un test = une décision future définie.** Ne force pas à repartir de zéro lorsque le dossier existe ; mets-le à jour.

| Rôle | Mission principale | Handoff |
|---|---|---|
| Alass | Choix produit, offre et budget ; validateur de la marque | Décisions et documents produit validés |
| ChatGPT | Recherche, synthèse, copywriting, stratégie, scripts, génération/montage avec outils autorisés | VOC, concepts, scripts, fichiers médias ou briefs identifiés |
| Claude | Analyse, media buying, comparaison des tests, décisions de budget proposées et contrôle de profit | Scorecards, apprentissages, nouvelles demandes créatives et plan de mise à l'échelle |
| Les deux | Comprendre le client et traduire les preuves en messages ; challenger les hypothèses | Référentiel commun ; aucune modification live sans accord |

Arborescence recommandée des résultats, si tu peux créer des fichiers :
```text
ZALVYO_Marketing/
  00_faits_produit_offres.md
  01_voc.csv
  02_marche_avatars.md
  03_concurrence.csv
  04_claims_mecanismes.md
  05_offres_marges_funnel.md
  06_matrice_angles.csv
  07_crea/                     # briefs, scripts, exports et sources autorisées
  08_tests_meta.csv
  09_learning_log.md
```
Ne vide jamais un fichier existant sans autorisation. Date les conclusions, garde l'historique, réutilise des IDs stables. En environnement sans fichiers, renvoie les tableaux en Markdown/CSV copiable. N'enregistre pas de données personnelles non nécessaires.

## 2. Douze prompts spécialisés à copier-coller

Les prompts ci-dessous s'appuient sur le prompt maître. Ils peuvent être utilisés séparément. Chaque mission doit déboucher sur un livrable et non une promesse de travail futur.

### P01 — Assimiler les connaissances

> Lis tous les fichiers marketing joints : captures, résumé/transcription de Matteo, prompt maître et playbook. Identifie les concepts et leurs relations. Fais un index des documents/images, 20 règles opérationnelles reformulées, 5 erreurs à éviter, et un exemple d'application vérifiable de chaque thème à ZALVYO. Indique les zones illisibles/incomplètes, ce que le cours dit et ce que tu proposes. Ne prétends pas avoir visionné la vidéo entière si je n'ai fourni qu'un résumé.

### P02 — Recherche marché et désir de masse

> Agis comme un market researcher spécialisé DTC. Analyse le marché italien des soins du cuir chevelu et routines capillaires, en priorité pour la barre ZALVYO Rituale Coreano alle 12 Erbe. Consulte réellement les sources web accessibles et cite les URL avec dates. Identifie 5 désirs potentiels, les problèmes concrets, la fréquence observée, la demande, les alternatives et la volonté de payer. Analyse TAM/SAM/SOM uniquement à partir de données fiables et d'hypothèses explicites ; ne fabrique pas un marché chiffré. Classe 3 segments d'opportunité selon pertinence produit, marge hypothétique, preuve, intensité de désir et compétition. Signale les données à vérifier avant de trancher.

### P03 — Recherche VOC et douleurs/désirs

> Exécute une enquête réelle, sans payer d'outil. Recherche sur Reddit, Amazon.it (avis de notes variées), forums italiens, groupes Facebook publics et commentaires accessibles ; utilise les avis ZALVYO et retours SAV si j'ai fourni un accès autorisé. Vise au moins 60 à 100 observations uniques, avec plusieurs sources et opinions contradictoires. Si accès limité, fournis les observations effectivement accessibles et les limites. Pour chacune, renseigne le template VOC complet de ce playbook, avec URL, date, verbatim bref réellement observé ou paraphrase signalée. Classe les problèmes, pain points, désirs, objections, solutions déjà testées, moments de vie, croyances et vocabulaire italien. Donne occurrences/nombre d'observations (pas pourcentage de population), preuves et citations, et 20 mots/expressions utilisables dans le copy. N'invente aucun avis.

### P04 — Construire des avatars profonds

> À partir de la table VOC et des faits produit, construis 3 à 5 profils comportementaux étayés, pas des personas démographiques inventés. Pour chacun : situation, routine, douleur de surface, douleur profonde, désir, résultat attendu, mots exacts, déclencheur, échecs, objections, croyance actuelle et nouvelle croyance plausible, preuve attendue, stade de conscience, funnel, alternative, disposition à payer si observée, médias pertinents. Cite les IDs VOC. Donne une journée-type uniquement comme illustration clairement signalée, pas comme biographie. Sélectionne 2 avatars prioritaires et explique les raisons et les incertitudes.

### P05 — Concurrence, ad spy et sophistication

> Étudie, en lecture seule et sans crédit payant, 5 concurrents directs et 5 alternatives indirectes pertinents en Italie si disponibles. Explore la Meta Ad Library, les pages et ads publiques, les avis et les outils d'ad spy disponibles autorisés (par ex. SpyBox, autres à confirmer). Classe 15 à 30 ads réellement observées si possible. Pour chacune, renseigne URL/date/format, hook (résumé original), promesse, avatar estimé, niveau awareness, angle, mécanisme annoncé, offre, preuve, destination, activité observée. Ne déduis pas ventes ou ROAS de durée ou likes. Identifie le degré de sophistication et les promesses répétées ; propose 5 gaps (besoins mal servis ou preuves absentes), 3 positionnements originaux et leurs conditions de validation.

### P06 — UMP, UMS, différenciation et preuves

> Croise les avatars, les concurrents et les informations vérifiées du produit. Propose 3 pistes de mécanisme UMP/UMS ou, si aucune cause crédible n'est établie, 3 cadrages d'usage/expérience plus prudents. Pour chaque : croyance initiale, observation du marché, explication simple, propriété documentée, lien avec bénéfice, preuve disponible, limite, risque de confusion, wording italien autorisé, test à créer. Distingue données scientifiques pertinentes et preuve d'efficacité du produit fini. Donne le meilleur USP justifiable, sans promesse de repousse ou de traitement non prouvée. Aucun mécanisme médical inventé.

### P07 — Offre et rentabilité

> Lis le prix, les coûts, les packs, la garantie, la livraison et les données de conversion réellement disponibles par marché. Calcule marge contributive avant pub, CPA break-even, CPA cible, ROAS break-even et hypothèses de remboursement. Compare 3 offres de manière claire (prix, quantités, cadeaux, coût par unité, contribution, valeur, risque, friction). Indique explicitement les coûts manquants et, si nécessaire, laisse les calculs paramétriques. N'invente ni remise ni faux prix barré. Propose le meilleur test d'offre et une landing cohérente, sans modifier la boutique.

### P08 — Matrice stratégique de créatives

> Produit une matrice de 15 à 25 concepts originaux répartis sur les cinq niveaux de conscience et TOFU/MOFU/BOFU. Pour chaque : ID, avatar, douleur/désir réel, source VOC, sophistication, promesse vérifiable, UMP/UMS ou bénéfice d'usage, objection, hook visuel + oral + textuel IT, format, preuve, CTA, destination et KPI principal. Sépare les véritables nouveaux concepts (autre angle, avatar, format ou proposition) des variations. Priorise 10 concepts par pertinence et niveau de preuve, sans les qualifier de gagnants avant test. Choisis au moins quelques concepts TOFU sans promotion en ouverture et BOFU centrés sur une offre confirmée.

### P09 — Scripts et montage

> À partir des concepts validés, crée 10 scripts UGC/éducatifs/démo de 15–35 secondes et leurs briefs images. Langue italienne naturelle, pas de faux témoignage. Respecte : hook 0–2 s, bridge 2–5 s, problème/objectif, démo ou preuve observable, CTA/offre si confirmée. Pour chaque script, timecode, action, cadrage, voix, texte écran, sous-titres, plan produit exact ZALVYO, b-roll, son, aspect 9:16 et instructions export. Ajoute Primary Text, Headline et Description en italien. Propose 3 hooks indépendants pour chaque gagnante à itérer, sans changer le corps quand le test porte sur le hook. Si je fournis une VO originale, conserve-la et synchronise réellement les sous-titres. Si les outils de montage ne sont pas disponibles, ne prétends pas avoir exporté un MP4.

### P10 — Funnel et copywriting landing/PDP/checkout

> Audite en lecture seule la page, les ads et les analytics réellement disponibles. Cartographie session → panier → checkout → achat → réachat, par pays/appareil/source. Calcule les taux avec les bons dénominateurs. Localise les pertes et fais la distinction entre faits et hypothèses. Priorise 5 changements selon impact, confiance et effort. Écris titres, sous-titres, mécanisme, preuves, FAQ, offre, CTA et micro-textes checkout en italien simple, cohérents avec la créa et les conditions réelles. Prépare une variante produit et une variante advertorial si justifié. Propose des tests A/B, aucune modification live.

### P11 — Analyse Meta et scaling (Claude)

> Analyse les données Meta/Shopify fournies, sur les mêmes périodes et conventions de revenu. Vérifie suivi, attribution et rentabilité. Pour chaque créa, identifie dépenses, impressions, CPM, hook/hold, CTR lien, CPC, landing views, ATC, checkout, achats, CPA, ROAS et contribution. Compare au CPA cible. Catégorise : données insuffisantes / forts signaux mais à confirmer / rentable confirmée / à retravailler / arrêt selon règle validée. Explique les causes possibles sans confondre corrélation et preuve. Propose un plan de test ABO/CBO si approprié, allocations et seuils chiffrés à valider et des scénarios de scaling avec garde-fous de marge, attribution et checkout. Ne touche à aucune campagne.

### P12 — Learning loop et itérations (ChatGPT + Claude)

> Reprends le journal des tests et les assets gagnants. Identifie quelles hypothèses ont été soutenues ou contredites et la qualité des données. Classe ce qu'il faut conserver : avatar, angle, mécanisme, format, preuve, structure, hook ; ce qu'il faut isoler ; et ce qu'il faut explorer. Donne 3–5 itérations du meilleur contrôle et 3 vrais nouveaux concepts, liés à VOC et historiques. Produis les briefs vidéo/image prêts à monter et le tableau de tests pour Claude. Mets à jour le journal sans effacer les anciens résultats. Renvoie les inconnues, risques et décisions attendues d'Alass.

## 3. Templates de recherche

### A. Faits produit et claims

| Claim ID | Produit | Affirmation proposée | Source exacte / date | Type de preuve | Limites | Texte public autorisé | Statut |
|---|---|---|---|---|---|---|---|
| CL-___ | ___ | ___ | ___ | fiche/INCI/étude produit/démo/avis | ___ | ___ | Vérifié / à confirmer / interdit en l'état |

Un INCI vérifie la présence d'un ingrédient, pas automatiquement son efficacité clinique. Un avis vérifie une expérience rapportée, pas un effet universel. Une vidéo démontre uniquement ce qu'elle montre réellement. Avant toute allégation sensible, exige une preuve pertinente, une qualification et une vérification des règles applicables dans le marché.

### B. Base VOC

Colonnes CSV conseillées :
```csv
voc_id,source_type,url,date_observee,date_publication,langue,marche,produit_mentionne,note,verbatim_court_ou_paraphrase,type_citation,contexte,douleur_visible,consequence,emotion,desir_fonctionnel,desir_emotionnel,solution_essayee,raison_echec,objection,declencheur,preuve_attendue,awareness_estime,segment_hypothese,fiabilite,notes
```
- Recherche des deux côtés : plaintes et satisfaction ; commentaires de non-acheteurs et acheteurs ; compare directs/indirects.
- Enrichis les formulations avec des variantes locales. Cherche aussi `capelli pesanti dopo shampoo`, `lavare i capelli tutti i giorni forum`, `shampoo solido opinioni negative`, `cute grassa recensioni`, `routine cuoio capelluto`, `capelli fini volume opinioni`. Ce sont des requêtes, pas des conclusions.
- Pour chaque cluster : nombre d'observations distinctes / N total, nombre de familles de sources, variété des contextes, contre-exemples, hypothèse marketing et source. Ne compte pas plusieurs extraits d'un même avis comme personnes distinctes.
- Si une douleur est récurrente mais non adressable par une propriété vérifiée du produit, ne sélectionne pas cet angle seulement parce qu'il est émotionnel.

### C. Carte avatar (à dupliquer pour AV-01…AV-05)

```text
AVATAR ID :
Nom descriptif (étiquette, non personne réelle) :
Situation / routine / contexte culturel :
Moment du problème :
Douleur visible :
Conséquence dans la vie quotidienne :
Émotion exprimée (sourcée, pas supposée) :
Désir fonctionnel + désir émotionnel :
Croyance actuelle / belief :
Alternatives testées et raisons des résultats perçus :
Freins et objections (produit, prix, confiance, temps, livraison) :
Nouveau cadrage à tester :
Preuve suffisante pour envisager un achat :
Déclencheur d'achat :
Niveau de conscience probable + justification :
Funnel / destination :
Expressions originales italiennes (VOC-IDs) :
Bénéfice produit vérifiable (CL-IDs) :
Angles possibles :
Éléments contradictoires / inconnus :
Priorité et confiance :
```
Note de priorité indicative : score de 1 à 5 pour récurrence observée, clarté du désir, lien au produit, qualité de preuve et potentiel de création (total /25) ; risque réglementaire ou absence de preuves bloque la mise en diffusion, même avec un score élevé. Le score sert à prioriser, pas à calculer la demande réelle.

### D. Spy / concurrence (COMP IDs)

```csv
competitor_id,nom,relation_direct_indirect_statu_quo,pays,url_pdp,url_ad,date_consultation,ad_start_if_visible,format,hook_resume,avatar_estime,awareness_estime,stade_funnel,angle,promesse,mecanisme_allegue,preuve_observee,prix,offre,garantie,lien_destination,objections_gap,source,confiance,opportunite_zalvyo
```
Distingue actifs visibles, appréciations et performances inconnues. Regarde aussi les pages d'offres, offres groupées, FAQ, frais et conditions. Aucun classement « meilleures ads » sans métrique disponible ; appelle-les « ads observées » ou « références créatives ».

## 4. Matrice conscience × funnel

La table suivante est une matrice d'idées illustratives, pas des résultats de recherche ni des textes automatiquement autorisés. Adapte les preuves et formulations réelles avant diffusion. Chaque case non pertinente peut rester vide si elle n'a pas d'objectif raisonnable.

| Conscience | TOFU (découverte) | MOFU (considération) | BOFU (décision) |
|---|---|---|---|
| Unaware | Une scène de routine, sans produit en ouverture | Contenu éducatif si la personne revient sans avoir compris le besoin | Généralement non prioritaire : réexpliquer avant d'insister sur l'achat |
| Problem aware | Nommer une frustration trouvée dans le VOC | Expliquer des pistes de routine, montrer un geste | FAQ ciblée pour une visite déjà engagée ; ne pas forcer une offre sans comprendre le besoin |
| Solution aware | Comparaison pédagogique des catégories | Démo du rituel, mécanisme documenté, avantages et limites | Réponse à une objection sur l'alternative, lien vers offre réelle |
| Product aware | Une personne peut connaître le produit sans avoir été retouchée : intro démo ZALVYO | Usage, preuve authentique, explication de la différence | Pack, garantie réelle, choix et livraison clairs |
| Most aware | Peu prioritaire comme ouverture acquisition large | Rappel utile ou FAQ si encore hésitant | Offre, quantité, prix, conditions, CTA direct |

### Cinq hooks italiens exemples pour un même produit

Ce sont des exemples originaux, non sourcés VOC et à tester seulement après contrôle des faits. Les deux premiers ne présument pas d'un état de santé ; les derniers nécessitent produit/offre/lien validés.

| Niveau | Hook IT — texte/voix | Visuel 0–2 s | Suite |
|---|---|---|---|
| Unaware | « La routine dei capelli non inizia dalle punte. » | Plan d'une routine avec plusieurs produits | Déplacer l'attention vers le geste de nettoyage du cuir chevelu |
| Problem aware | « Radici pesanti dopo il lavaggio? Parliamo di routine. » | Routine de lavage, sans mise en scène humiliante | Expliquer les facteurs pertinents sans prétendre diagnostiquer |
| Solution aware | « Shampoo solido: ecco come si usa sulle radici. » | Démo honnête du produit sur cheveux mouillés | Montrer usage et expérience, sans simulation d'efficacité |
| Product aware | « ZALVYO, il rituale spiegato in pochi passaggi. » | Produit exact + geste d'utilisation | Démo, utilisation confirmée, conditions et FAQ |
| Most aware | « Scopri l'offerta ZALVYO del momento. » | Offre affichée uniquement après vérification | Prix, pack, livraison et CTA réels |

Ne confonds pas « angle » (argument ou perspective) et « hook » (entrée qui arrête le scroll), ni « mécanisme » (explication) et « USP » (différenciation observable). Choisis un angle en fonction d'un désir et d'une croyance ; adapte les 2 à 3 premières secondes au niveau de conscience ; l'offre et CTA doivent refléter la vraie destination.

### Sophistication : cinq questions de validation
1. Le bénéfice est-il déjà omniprésent ?
2. Quelles promesses exactement ont déjà été faites et avec quelles preuves ?
3. Quelles alternatives existent ? On peut comparer des catégories sans dénigrer les concurrents.
4. Quelle explication distincte ZALVYO peut-elle réellement démontrer ?
5. L'identité et la routine offrent-elles une différence crédible sans surpromettre ?

Une opportunité peut être une façon plus crédible de montrer un bénéfice commun et non obligatoirement une invention scientifique.

## 5. Production : brief RMBC et script montable

### Fiche de concept (CR-IT-BAR-001)

```text
ID / version / date :
Avatar (AV-ID) + preuves (VOC-ID, CL-ID) :
Desire / pain point / objection :
Conscience / funnel / sophistication :
Angle / big idea / promesse autorisable :
Hypothèse « si nous montrons X à l'audience Y, Z devrait changer » :
Mécanisme UMP/UMS ou cadrage d'usage vérifié :
Format / durée / ratio :
Hook visuel / oral / texte (0–2 s) :
Bridge (2–5 s : pourquoi rester ?) :
Contexte / corps / preuve observable :
Plan produit / démo / b-roll :
CTA + offre exacte + landing testée :
Primary Text IT :
Headline IT :
Description IT :
Assets nécessaires, droits/autorisation et source :
Variable primaire / KPI / critère de décision :
Version contrôle, si itération :
Validation copy / preuve / marque / budget :
```

### Rythme d'un exemple de sketch vidéo de 25 secondes

Exemple hypothétique de démonstration ; pas une expérience réelle de cliente, ni une allégation clinique. Confirmer l'application avant tournage.

| Temps | Plan / action | Voix italienne | Texte écran |
|---|---|---|---|
| 0–2 s | Main attrape la barre, gros plan des racines en contexte salle de bain | « La routine inizia qui. » | « Dalle radici » |
| 2–5 s | Présenter le produit exact sans modification | « Ecco il rituale ZALVYO. » | « Rituale ZALVYO » |
| 5–12 s | Démo sur cheveux mouillés, selon notice | « Si usa seguendo pochi passaggi, durante il lavaggio. » | « Guarda come si usa » |
| 12–18 s | Montrer les gestes, texture et rinçage réels | « Un gesto da aggiungere alla routine del cuoio capelluto. » | « La cura del cuoio capelluto » |
| 18–22 s | Produit et pack réel à l'écran | « Scopri il prodotto sul sito. » | « ZALVYO » |
| 22–25 s | CTA lisible avec lien/pack vérifié si utilisé | « Scopri il rituale. » | « Scopri di più » |

Direction : 9:16, lumière naturelle, sous-titres en italien, pas de faux avatar client affirmant un résultat, couleurs et logo vérifiés, pas d'image clinique trompeuse. Rythme, sous-titres et dialogues à ajuster aux rushs réels. Version statique : 4:5, une grande accroche, produit exact, preuve ou CTA lisible, aucun badge fictif. Variantes testables : seul hook visuel, seul hook textuel, ou seul hook oral ; change un élément si le but est de mesurer cet élément.

### Plan de production hebdomadaire indicatif (à valider)

| Lot | Vidéos | Images | Intention |
|---|---:|---:|---|
| Exploration concepts TOFU | 9 | 6 | situations quotidiennes et désirs réellement trouvés |
| MOFU | 7 | 5 | démo, mécanisme, comparaison et preuve |
| BOFU | 4 | 4 | FAQ, offre validée, réduction des frictions |
| Itérations des contrôles | 10 | 5 | 3–5 variations ciblées par gagnante, autres concepts si aucun gagnant |
| Total | 30 | 20 | Objectif historique, ajuster selon marge et moyens |

Exemple de nom : `ZALVYO_BAR_IT_CR001_TOFU_PROBLEM_V01_9x16.mp4`. Conserve le lien à la créa contrôle et son historique. Les 50 assets ne sont pas nécessairement lancés ensemble : dimensionne les lots et le budget.

## 6. Page, offre, checkout et post-achat

### Trame de copywriting en 6 blocs (RMBC + PAS)

1. **Lead / hook** : capter l'attention avec un fait ou une situation concrète, donner une raison de poursuivre, pas de chiffre sans preuve.
2. **Histoire / problème** : rendre le contexte reconnaissable ; tentatives et échecs sourcés ; illustration ou témoignage authentique clairement distingués.
3. **UMP** : expliquer l'observation et le facteur pertinent, sans prétendre découvrir la cause universelle.
4. **UMS** : relier la caractéristique du produit à un bénéfice autorisable ; montrer la démo, exposer les limites.
5. **Découverte / preuve** : avis authentiques consentis, résultats réellement documentés, mode d'usage, FAQ. Jamais de résultats datés inventés ni images manipulées.
6. **Close** : différence, pack, économie réelle, prix et quantités, garantie véritable, conditions de livraison, CTA. Si urgence ou rareté, preuve de validité et date de fin réelle, pas de compteur réinitialisé.

### Table parcours

| Moment | Question mentale | Élément | Vérification |
|---|---|---|---|
| Vouloir | « Est-ce que cela m'intéresse ? » | désir, bénéfice, situation, démonstration | hook, CTR lien, qualité clic |
| Croire | « Pourquoi cette approche ? Est-ce crédible ? » | mécanisme, avis vérifiés, usage, FAQ, preuve | landing → ATC, objections |
| Payer | « Que vais-je payer et quand recevrai-je ? » | panier clair, conditions, méthodes, prix final, garantie | checkout → purchase, erreurs, délais |
| Ressentir | « Comment l'utiliser et à quoi m'attendre ? » | confirmation, suivi, conseils conformes à notice, SAV et enquête | livraison, retour, satisfaction, réachat |

Exemple de métriques : ATC rate = sessions avec ajout panier / sessions ; checkout rate = sessions ayant atteint checkout / sessions ; checkout-to-purchase = sessions ayant acheté / sessions checkout dans un parcours mesuré cohérent. Si exports comptent événements plutôt que sessions, ne divise pas des événements par des sessions sans l'expliquer. Déduplique si possible. N'attribue pas une chute de taux à un problème de confiance sans preuve.

### Modèle économie unitaire à remplir (exemple fictif uniquement)

| Hypothèse pack | Exemple EUR |
|---|---:|
| Revenu net par commande (HT, remises et retours déjà pris en compte) | 50,00 |
| Produits/cadeaux | 12,00 |
| Logistique | 6,00 |
| Paiement et autres frais variables | 2,00 |
| Contribution avant pub | 30,00 |
| Profit cible après pub par commande, avant coûts fixes | 10,00 |
| CPA break-even | 30,00 |
| CPA cible | 20,00 |
| ROAS break-even sur revenu net HT | 1,67 |
| ROAS cible sur revenu net HT | 2,50 |

Ce scénario n'est pas le coût ZALVYO. Si Meta utilise le CA TTC, recalcule les seuils avec le numérateur réellement mesuré ; garde une vue de profit distincte. Calcule le LTV net de coûts par cohortes réellement observées.

## 7. Testing, diagnostic, itérations

### Structure inspirée des captures IMG_8569–8570

```text
Étape 1 : garder offre, destination, période et règles comparables
  Landing A (ex. PDP)
      ANGLE A1 → A1.1, A1.2, A1.3 (hooks distincts)
      ANGLE A2 → A2.1, A2.2, A2.3
      ANGLE A3 → A3.1, A3.2, A3.3

Étape 2 : isoler le parcours si signal de créa suffisant
  Créa(s) contrôle(s) validée(s)
      Landing A (PDP)  vs  Landing B (advertorial)
      Même offre, trafic aussi comparable que possible.

Étape 3 : améliorer l'offre ou scaler uniquement si profit et signal
      Nouveaux concepts + itérations des gagnants.
```

La formation montre trois angles et cinq variations ; le nombre doit s'adapter à la capacité de dépense et au signal. Évite de modifier angle, offre, landing, budget et audience simultanément si tu veux apprendre ce qui change. Un test créatif « nouveau concept » peut modifier plusieurs éléments intentionnellement, mais ne permet pas de conclure quel élément seul a causé le résultat. Utilise la configuration ABO/CBO appropriée, avec une expérience contrôlée si nécessaire ; vérifie les possibilités et les règles de Meta en vigueur avant une action.

### Diagnostic : indicateur → question (pas causalité automatique)

| Signal observé | Hypothèses possibles | Contrôles / action |
|---|---|---|
| Hook faible vs benchmark interne | ouverture non comprise, mauvais visuel | comparer contextes et variantes d'entrée |
| Hold chute après le hook | bridge faible, incohérence promesse/corps | retravailler 2–5 s en gardant hook |
| CTR lien élevé, LPV faible | problème vitesse/lien/qualité clic | tester URL, mobile, temps de chargement, mesure |
| LPV élevé, ATC faible | offre/page/mécanisme mal alignés | vérifier copy, preuve, prix, ergonomie et segment |
| ATC élevé, checkout faible | frais, pack, panier, surprise | vérifier panier, conditions réelles, UX |
| Checkout élevé, achat faible | paiement, erreurs, devise, délais, manque de confiance | tester parcours, logs, paiement et segmentation |
| Achats mais CPA > cible | conversion, AOV ou coût média | calculer contribution, analyser ads et funnel |
| ROAS élevé sur peu d'achats | variabilité / attribution | attendre signal suffisant dans perte max autorisée |
| CPA rentable sur volume | potentiel à confirmer | vérifier marge, récurrence, stocks, support puis proposer progression |

### Scorecard test

```csv
test_id,cr_id,controle_id,hypothese,variable,marche,date_debut,date_fin,fenetre_attribution,landing,offre,budget_max_approuve,stop_loss_approuve,depense,impressions,cpm,vues_3s,hold_rate,clicks_lien,ctr_lien,cpc_lien,lpv,atc,checkout,achats,ca_meta,ca_shopify,aov,cpa,roas,contribution_apres_pub,qualite_donnees,resultat,decision,prochain_test
```
Formules : CPA = dépenses/achats (non défini si 0) ; CTR lien = clics lien/impressions ; CPC lien = dépenses/clics lien ; ROAS = revenu attribué/dépenses ; contribution après pub = contribution totale des commandes pertinentes - dépenses pub (vérifier attribution, dédoublonnage et comparabilité).

Avant lancement, définir la fenêtre et un plafond de dépense/perte approuvé à partir du CPA cible, du budget autorisé et du volume réaliste. N'attends pas deux jours en ignorant une dépense déjà excessive ; ne conclus pas non plus qu'une créa est mauvaise si elle est sous-exposée. Pas de modification automatique des budgets. Une créa rentable répétée sur un volume suffisant mérite un test de scaling, pas une certitude de performance future.

### Journal d'apprentissage

```text
Date/période — Test ID — Statut : hypothèse / signal / confirmé / contredit
Ce que nous pensions :
Ce qui a été réellement testé :
Résultats et dénominateurs :
Ce que nous savons maintenant :
Explication(s) alternative(s) :
Ce qu'il faut conserver :
Ce qu'il faut changer (une variable si test isolé) :
Prochain test, budget proposé et critère :
Décision d'Alass :
```

Interprète les tests avec la marge à jour, les périodes et délais pertinents. Rythme proposé : recherche et revue des apprentissages en début de semaine, production des lots, lancement uniquement autorisé, revue régulière des signaux, décision et journal en fin de cycle. Demande à Claude les IDs gagnants et les données ; donne-lui les assets associés et le brief des nouveaux IDs.

## 8. Évaluation : s'assurer que l'IA a compris et peut appliquer

Ne pas confondre mise en contexte et entraînement du modèle. Pour tester la qualité des réponses, demande ces six exercices à ChatGPT et Claude puis note-les :

| Exercice | Résultat attendu |
|---|---|
| Prendre une observation VOC authentique | citer la source ; séparer douleur, émotion et désir ; proposer 2 hooks originaux |
| Expliquer awareness/sophistication | distinguer ce que le prospect sait de ce que le marché a vu |
| Passer d'un seul problème à cinq niveaux de conscience | cinq ouvertures textuelles et visuelles différentes et adaptées |
| Démonter une pub concurrente | évaluer angle/mécanisme/preuve/offer sans prétendre connaître son ROAS ni copier |
| Écrire RMBC/PAS | une croyance justifiée, un bénéfice vérifiable, texte italien court, CTA cohérent |
| Diagnostiquer des abandons checkout | calculs et hypothèses clairement distingués, tests et garde-fous, pas de scaling aveugle |

Grille sur 100 : preuves traçables 25 ; profondeur avatar 20 ; justesse conscience/sophistication/funnel 15 ; simplicité et naturel IT 15 ; différenciation/mécanisme 10 ; preuve produit et conditions 10 ; capacité d'action mesurable 5. Si un fait inventé, une fausse preuve, une erreur de produit/prix ou une allégation sensible non prouvée apparaît, ne valide pas le livrable même avec un bon score. À partir de 85 et sans blocage critique, le livrable peut être soumis pour validation par Alass. Les seuils de cette grille sont des choix de méthode, pas des résultats mesurés.

## 9. Index des sources de formation utilisées

Support principal : archive fournie `Formation_Ecommerce_Complete.zip`, 42 captures PNG numérotées IMG_8529 à IMG_8570. Les plages ci-dessous correspondent aux thèmes observables sur les planches ; des zones peu lisibles ou masquées ne sont pas considérées comme des citations exactes.

| Captures | Thèmes intégrés |
|---|---|
| IMG_8529–8530 | Recherche avatar, marché et positionnement / mécanisme |
| IMG_8531–8532 | Offre : marge, CPA inférieur au break-even, panier, équilibre entre valeur perçue et coût/risque ; mécanisme |
| IMG_8533–8535 | Créatives : nommer la douleur, montrer scènes et désir, faire du produit le pont ; sources et hook/funnel |
| IMG_8536–8537 | Meta Ads, diversification des concepts, suivi, apprendre/itérer/scaler |
| IMG_8538–8541 | Cinq niveaux de conscience, exemples de formats et ouverture créative ; comparaison aux solutions et au statu quo |
| IMG_8542–8545 | Sophistication, promesses, mécanisme, identité, articulation awareness × sophistication, erreurs et schéma |
| IMG_8546–8554 | Angle, RMBC + PAS, récit, lead, UMP, UMS, preuve, close, simplicité du texte |
| IMG_8555–8564 | Valeur de l'offre, parcours créative → landing → checkout → post-achat, vouloir/croire/payer/ressentir |
| IMG_8565–8568 | Couper trop tôt, volume créatif, pertes funnel, problème, TAM, marge et LTV |
| IMG_8569–8570 | Tests ABO/CBO, angles et variations, LP1/PDP vs LP2/advertorial |

Le résumé utilisateur de la vidéo de Matteo Pellegrini complète ces captures : ressources/mentorat (0:17–5:37), choix d'un marché à désir fort (7:24), recherche avatar avec IA (11:00), mécanisme et copywriting (13:09), créatives par lots (14:17), exemples budget/testing/scaling (16:23), funnel final (vers 17 min, timecode fourni incomplet). Le système ci-dessus extrapole ces principes en workflow ZALVYO, avec garde-fous de preuve, confidentialité, unités économiques, validation, templates et seuils de recherche proposés. Ne pas attribuer automatiquement ces ajouts à Matteo ni présenter le résumé comme une transcription complète.
