---
name: copier-pub-ugc
description: Copier À L'IDENTIQUE une pub vidéo UGC qui cartonne chez un concurrent, avec l'IA, dans ta langue — mêmes plans, mêmes gestes, même rythme, même script ; seuls le visage, la couleur des vêtements et la marque changent. À utiliser quand l'utilisateur donne une vidéo de pub (fichier, lien de la Bibliothèque publicitaire Meta…) et veut « la refaire / la dupliquer / la copier ». Décortique tout gratuitement (plans, script mot à mot, voix, produit, marque visible), explique pourquoi la pub marche, pose les questions, fait le devis, puis génère plan par plan après son OK et remonte la vidéo.
---

# Copier une pub UGC avec l'IA

> **Pub Zalvyo ?** Lis d'abord `reference/0-adaptation-zalvyo.md` : ses règles passent avant ce fichier.

Parler simple, étape par étape, avec des tableaux. ✋ = on s'arrête, l'utilisateur valide avant de continuer.
`$SKILL` = le dossier de ce skill (`~/.claude/skills/copier-pub-ugc`). Les commandes se lancent depuis le dossier de travail
de l'utilisateur (celui ouvert dans Claude) ; chaque copie a son dossier `copies-ugc/AAAA-MM-JJ_<marque>-<format>/`.

## 🎯 Le but
Refaire **la pub entière, au plus près de l'original** : mêmes plans, même cadrage, mêmes gestes, même rythme, même
déroulé, mêmes sous-titres. **Trois choses changent seulement** :
1. **le visage** : une autre personne, du même type (âge, origine, cheveux) — jamais la vraie personne de la pub ;
2. **la couleur des vêtements** dans chaque scène (même style, autre couleur) ;
3. **la marque** sur le produit, si l'utilisateur le choisit (la sienne, ou une marque inventée).
Par défaut, aucune coupe : la version courte (étape 3 bis) seulement s'il la demande, pour payer moins.

## ⛔️ Les règles
- **Rien de payant sans son OK écrit dans le chat, après le devis** (Kie.ai, Higgsfield, ElevenLabs payant). « Analyse »,
  « montre-moi », « devis » = gratuit seulement.
- **Une génération à la fois, une seule version** (pas 3 variantes payantes d'un coup). On regarde, on garde ou on refait
  CE plan-là seulement. Il valide **2 ou 3 plans à la fois**.
- **Tout se montre dans la conversation** : planches, images, sons, vidéos envoyés dans le chat, avec un tableau
  (plan · ce qu'on voit · avis). Pas de page à aller ouvrir ailleurs.
- **Je choisis pour lui** quand c'est mesurable (la voix la plus proche, la meilleure option par rôle) : une reco avec une
  phrase sur le pourquoi, pas une liste de 5 à départager. Il garde la main.
- **On copie le FORMAT, pas les mensonges** : pas de fausse blouse de médecin, pas de promesse santé ni de résultat
  garanti ; pas la marque du concurrent, sauf s'il le choisit.
- **Les détails de la personne d'origine ne comptent pas** (montre, bijoux, piercings) ; **les tatouages sont toujours
  enlevés** (ils font reconnaître la vraie personne).
- **Prises continues = une seule génération** : je repère les plans qui viennent d'une même prise de l'original
  (`prises.py`) et je les génère d'un coup (« 6-8 »). Plus fluide qu'une suite de petits plans.
- **L'original n'est jamais modifié** (`original.mp4` reste tel quel).

## Ce qu'il faut sur l'ordinateur — à faire au tout premier lancement
Ce skill marche dans **Claude Code** (l'appli Claude sur ordinateur, onglet Code), pas dans le chat normal ni sur téléphone.
**Premier lancement** (si `$SKILL/.venv` n'existe pas) : lancer `python3 $SKILL/scripts/installer.py`
(Windows : `py "%USERPROFILE%\.claude\skills\copier-pub-ugc\scripts\installer.py"`). Il crée le Python du skill, installe
les modules (rien ailleurs sur l'ordinateur), vérifie ffmpeg et crée le fichier des clés. Ne JAMAIS faire `pip install` à la
main ni créer un autre environnement : chaque outil se relance tout seul avec le Python du skill.
Sur Windows, remplacer `python3` par `py` dans toutes les commandes ci-dessous.
| Outil | Pour quoi | Si ça manque |
|---|---|---|
| Python 3.9 ou plus | faire tourner les outils | Mac : il est proposé au premier `python3` ; Windows : python.org (cocher « Add to PATH ») |
| ffmpeg | couper, monter, sous-titrer | Mac : `brew install ffmpeg` (Homebrew : brew.sh) ; Windows : `winget install Gyan.FFmpeg` puis relancer l'appli Claude |
| (Mac seulement) lecture du texte et des visages | trouver la marque à l'écran, les visages à flouter | sur Windows : repérer à l'œil, flouter avec `--flou` |
| **Connecteur Higgsfield** dans l'appli Claude (Réglages → Connecteurs → Higgsfield), offre **Pro** minimum | **voie A** : toute la copie d'un coup (Ad Multiplier) | sans : voie B (Kie.ai) |
| (option) Clé **Kie.ai** dans `$SKILL/.env` : `KIE_API_KEY=…` | **voie B** : images de départ et vidéos plan par plan, moins cher | l'utilisateur la colle lui-même, jamais affichée |
| **ElevenLabs** (voie B seulement : en voie A, Higgsfield fait la voix) : clé `ELEVENLABS_API_KEY=…` dans `$SKILL/.env`, ou le site elevenlabs.io | la voix dans sa langue | sans clé : il génère sur le site et me donne le .mp3 |

## Les étapes

### 1. Récupérer la pub (gratuit)
Fichier → `copies-ugc/<dossier>/original.mp4`. Lien de la Bibliothèque publicitaire Meta → la vidéo de la carte de la pub.
Noter ses chiffres (personnes touchées, depuis quand elle tourne) : on ne copie que des pubs qui ont tourné.
Puis **la boutique et ses produits** :
`python3 $SKILL/scripts/produits_boutique.py <dossier> "<lien de la page où la pub envoie>" --mots "<mots vus/entendus>"`
→ nom de la boutique, chaque produit de la pub avec son prix et l'adresse vérifiée de sa page, ses photos.

### 2. Décortiquer (gratuit, en local)
⏱ **C'est long, c'est normal** : prévenir l'utilisateur (« j'analyse la pub, 2 à 5 minutes ; la première fois, le programme
d'écoute se télécharge en plus »), et lancer la commande **avec un délai de 10 minutes** (ou en arrière-plan) : ne pas
l'arrêter au bout de 2 minutes, ne pas la relancer. Elle affiche 1/3, 2/3, 3/3 en avançant.
`python3 $SKILL/scripts/decortiquer.py <dossier>/original.mp4 <dossier>/analyse` → les plans (une image chacun),
`PLANCHE-plans.jpg`, le script mot à mot avec les horaires, la langue, la voix, le fond sonore. Puis
`python3 $SKILL/scripts/prises.py <dossier>` → les plans d'une même prise, à générer d'un seul coup.

### 2 bis. ✋ Pourquoi elle cartonne : l'analyse marketing (gratuit, pour CHAQUE pub)
Dans le chat, en tableaux, puis rangé dans `analyse/marketing.md` :
| # | Tableau | Ce qu'on y met |
|---|---|---|
| 1 | Pourquoi c'est gagnant | personnes touchées, dépense par jour, depuis combien de jours elle tourne, la marque, le produit |
| 2 | Le script | une ligne par phrase : temps · ce qui est dit · traduction · ce qu'on voit |
| 3 | La structure | le problème · les solutions déjà essayées · le produit · les résultats · l'appel à l'action (une étape absente = le dire) |
| 4 | Pourquoi c'est un banger | un levier par ligne, avec l'exemple tiré de la pub (accroche, identification, objections levées, simplicité, preuve, format natif, rythme) |

### 3. Tout regarder et tout noter → `fiche.json`
Plan par plan : type (`parle` face caméra · `produit` · `demo` · `coupe` · `texte`), cadrage, geste, **le produit et
comment il est tenu**, décor, tenue, texte à l'écran, ce qui est dit. En tout : l'avatar, la voix, la structure, les
sous-titres, la musique, le rythme. Modèle : `reference/fiche-modele.json`.
**Où se voit la marque du concurrent** : `python3 $SKILL/scripts/marque_visible.py <dossier> --mots <marque> <produits>`
→ de telle seconde à telle seconde, quel plan ; puis vérifier à l'œil.

### 3 bis. Seulement s'il le demande : la version courte (gratuit)
Pour payer moins sur une pub longue : choisir des passages **dans l'ordre de l'original** pour qu'elle **ait du sens**
(accroche → problème → ce qu'elle a essayé → produit → appel à l'action), couper sur les horaires des mots (jamais au milieu
d'un mot). Les écrire dans `<nouveau dossier>/decoupe.json`, puis `python3 $SKILL/scripts/monter_bestof.py <nouveau dossier>`
(en voix off, l'image peut être prise un peu à côté du son pour sauter un plan de moins d'une seconde), puis refaire
l'étape 2 sur cette version.

### 4. ✋ Les questions (numérotées, ma reco en premier)
1. **La langue** de la copie.
2. **Le produit** : a. le produit du concurrent avec **sa marque à lui** (ou une marque inventée) · b. le produit du
   concurrent tel quel · c. son propre produit (il envoie des photos, je fais des photos sur fond blanc) · d. son produit
   avec ses photos telles quelles.
3. Si a. : **le nom de la marque** (+ la liste des plans où elle se voit).
4. **L'avatar** : « je te génère 4 avatars ? » (voir étape 6 avant).
5. **La couleur des vêtements** : je propose une couleur par scène.
6. **La voix** : je choisis la plus proche de l'original (gratuit) et je la fais écouter.
Détail des options : `reference/questions.md`. Ses réponses → `choix.json`.

### 4 bis. Quelle voie ?
- **Voie A — Higgsfield Ad Multiplier (par défaut, la plus simple)** : la pub entière refaite d'un coup, dans sa langue, avec
  une autre personne, mêmes plans, même déroulé. Il faut le connecteur Higgsfield (offre Pro minimum). → étapes A1 à A5.
- **Voie B — Kie.ai plan par plan** : moins cher, plus de contrôle (chaque plan validé), plus long. Il faut la clé Kie.
  → étapes 5 à 10. À proposer si l'utilisateur n'a pas Higgsfield, ou si la voie A rate un plan important.

### A1. ✋ Vérifier Higgsfield (gratuit)
`list_workspaces` : s'il a plusieurs espaces, lui demander lequel (chaque espace a ses crédits) ; puis `balance` (crédits).

### A2. Préparer les morceaux (gratuit)
Higgsfield prend des vidéos de **4 à 30 s**. `python3 $SKILL/scripts/parties.py <dossier>` → `generation/parties/partie-1.mp4`…
(une pub de 30 s ou moins = un seul morceau ; sinon coupée sur un changement de plan, jamais dans un mot).
Chaque morceau : `media_upload` (nom du fichier) → `curl -X PUT -H "Content-Type: video/mp4" --data-binary @<fichier> '<upload_url>'`
depuis l'ordinateur → `media_confirm` (type video). Garder chaque `media_id`.
**La personne** : plusieurs morceaux = **une image de la personne obligatoire** (sinon chaque morceau aurait une autre
tête). Un seul morceau : la décrire en mots suffit (Higgsfield la crée tout seul, sans supplément), ou image. Pour l'image :
étape 6 avant (avatar), puis `media_upload`/PUT/`media_confirm` en type image. **Le produit** avec sa marque : une photo
(type image) si l'utilisateur a choisi une autre marque ou son produit.

### A3. ✋ Le devis (gratuit) — rien ne part sans son « OK »
Pour chaque morceau, `generate_video` avec `get_cost: true` et exactement les réglages de A4 → crédits par morceau, total.
Ordre de grandeur : 30 s ≈ 210 crédits en 720p. Ne rien lancer avant son « OK » écrit.

### A4. ✋ La copie (payant, après son OK) — un morceau à la fois
`generate_video` avec : `model: "ad_multiplier_v2"`, `count: 1`, `resolution: "720p"`,
`medias: [{"value": <media_id du morceau>, "role": "video"}, {"value": <image de la personne>, "role": "image"}, {"value": <photo du produit>, "role": "image"}]`,
et un `prompt` (en anglais, 4000 caractères max) qui dit tout, car Higgsfield ne pose pas de questions :
la langue (« Recreate this ad in French for the French market »), qui remplace qui (« the woman in the image replaces the
presenter »), **la couleur des vêtements** de chaque scène, la marque/le produit de l'image, **le texte exact à dire, entre
guillemets** (la traduction du morceau, depuis `analyse/script.md`), « same shots, same framing, same gestures, same
pacing », « no tattoos », et rien d'inventé (pas de promesse santé, pas de prix). Ne pas envoyer `duration`, `aspect_ratio`,
`audio`. Le job reste « queued » quelques minutes : c'est normal, ne jamais le relancer. Refus `minimum_pro_plan_required`
= il faut l'offre Pro Higgsfield (rien n'est payé) → proposer la voie B.
Résultat : télécharger l'adresse de la vidéo (`curl -L -o generation/videos/partie-1.mp4 '<result_url>'`), la montrer avec
une comparaison (original | copie). Un morceau raté = refait seul, après son OK (nouveau prix).

### A5. Finir (gratuit)
Écrire d'abord `generation/voix/texte-fr.txt` (le texte exact dit dans la copie, pour l'orthographe des sous-titres), puis
`python3 $SKILL/scripts/finir_copie.py <dossier> generation/videos/partie-1.mp4 [generation/videos/partie-2.mp4 …]`
→ `generation/videos/COPIE.mp4` (morceaux recollés, sous-titres mot par mot) + `COMPARAISON COMPLETE.mp4`. Puis étape 10.

---
**Voie B — Kie.ai, plan par plan**

### 5. ✋ Le devis (gratuit) — rien ne part sans son « OK »
`python3 $SKILL/scripts/devis.py <dossier>` : le prix plan par plan, le total et le total si des plans sont à refaire.
Prix : `scripts/tarifs.json` (à vérifier sur kie.ai au premier essai). Ordre de grandeur : une pub de 30 s ≈ 5 $ de vidéos.

### 6 avant. ✋ Les références : l'avatar, le produit, le décor (peu cher)
- **Avatar — 4 propositions**, une image chacune : 1. même style, autre visage · 2. une autre femme (ou homme) très
  proche · 3. une personne complètement différente, même âge · 4. une autre personne dans un autre décor.
  Méthode (sinon l'IA recopie la vraie personne) : **d'abord le visage seul, en texte**, sans l'image d'origine, avec des
  traits clairement autres (forme du visage, yeux, nez, bouche) ; **puis** ce visage + l'image de la scène **dont le visage
  d'origine est flouté** : `python3 $SKILL/scripts/scene_sans_visage.py <image> <sortie> --auto` (les visages sont
  trouvés seuls ; `--flou x,y,l,h` pour un tatouage).
- « Très proche » = même type, même origine, mêmes cheveux, **mais un visage qui se voit comme une autre personne**.
- **Autre décor** = une **vraie pièce filmée au téléphone** (une autre scène de la pub, personne floutée) : un décor
  inventé par l'IA fait « trop IA, trop lisse ».
- **Produit** : a. la photo du produit du concurrent avec la nouvelle marque à la place (nom/logo), vérifiée au zoom.
Fabriquer les images : voie A avec Higgsfield (`generate_image`, `count: 1`, une image à la fois, `get_cost` d'abord ;
les images de référence passent par `media_upload`/PUT/`media_confirm`), voie B avec `kie.py image`.
Prompts : `reference/prompts.md`. Il valide chaque référence : ce sont elles qui servent dans tous les plans.

### 6. ✋ Les images de départ (peu cher)
Une image par vidéo à fabriquer, rangée **exactement** sous `generation/images-depart/plan-XX.png` (XX = numéro du 1er plan
de la prise, sur 2 chiffres : `plan-06.png`) — `kie.py image … --sortie generation/images-depart/plan-06.png`. Références : ① l'avatar validé (qui elle est) · ② l'image du plan d'origine, **visage
flouté** (tout le reste : cadrage, posture, mains, décor, lumière) · ③ le produit s'il est en main. Dans le prompt : la
tenue de la nouvelle couleur, « no tattoos », « no subtitles, no text » ; **le corps comme l'original** (un « ventre
gonflé » n'est pas un ventre de femme enceinte : *slightly bloated, NOT pregnant, same size as the reference*).
Planche « original | copie » : `python3 $SKILL/scripts/planche_copie.py <dossier>` → **il valide chaque plan** avant toute
vidéo. Refaire seulement pour un vrai défaut : visage qui change, produit faux, marque illisible, mains ratées, corps
différent, mauvaise couleur de vêtement.

### 7. ✋ La voix (gratuit)
**Des voix nées dans la langue de la copie** (bibliothèque ElevenLabs, filtrée langue + sexe + âge, accent standard) :
une voix anglaise qui parle français a un accent. On ne clone **jamais** la voix de la personne d'origine.
- Avec la clé : `python3 $SKILL/scripts/elevenlabs.py chercher --langue fr --sexe female --sortie generation/voix/elevenlabs`,
  puis `python3 $SKILL/scripts/voix_proches.py <extrait d'origine> generation/voix/elevenlabs` → je retiens UNE voix par rôle,
  je la fais écouter (l'extrait d'origine puis la voix choisie), puis `elevenlabs.py ajouter` et `elevenlabs.py dialogue`.
- Sans clé : il génère le texte sur elevenlabs.io (Text to Speech) et me donne le .mp3.
- La voix validée, en entier, va dans **`generation/voix/voix-fr.mp3`** (même nom quelle que soit la langue).
- Le texte traduit tient dans les mêmes durées que l'original. Contrôle : transcription (tout le texte doit ressortir),
  les blancs naturels de la voix sont gardés.
- ⚠️ L'offre gratuite d'ElevenLabs n'a pas le droit commercial : pour une vraie pub, il faut l'offre Starter.

### 7 bis. Découper la voix par plan (gratuit) — obligatoire avant l'étape 8
1. Écrire `generation/voix/texte-fr.json` : la réplique traduite de **chaque** plan de `analyse/plans.json`, dans l'ordre,
   `[{"plan": 1, "texte": "…"}, {"plan": 2, "texte": ""}, …]` (texte vide = plan sans parole). Le même texte que la voix.
2. `python3 $SKILL/scripts/voix_par_plan.py <dossier>` → fabrique tout seul `generation/videos-devis.json` (la tranche de
   voix de chaque plan, coupée entre deux mots), `generation/montage.json` (une vidéo par prise), `mots-voix-fr.json` et
   `texte-fr.txt` (sous-titres). Prises différentes de `analyse/prises.json` : `--sequences 1 2 3-5 6`.
   Lire la liste affichée : chaque plan doit avoir sa phrase ; sinon corriger `texte-fr.json` et relancer.

### 8. ✋ Les vidéos, plan par plan (Kie.ai)
| Le plan | Méthode | Commande |
|---|---|---|
| quelqu'un parle face caméra | les **mêmes gestes** que l'original (Kling 3.0 Motion Control 720p) + **lèvres calées** sur la réplique | `plan_parle.py <dossier> 6 --prompt "…"` (ou `6-8` pour une prise continue) |
| quelqu'un à l'image, voix off | les mêmes gestes, la voix posée par-dessus | `plan_parle.py <dossier> 3-5 --voix-off --prompt "…"` |
| mains seules, produit, ou refus « No valid characters detected » | image animée (Kling 3.0, 3 à 4 s) | `kie.py animer --image … --duree 3 --sortie … --prompt "…"` |
Chaque vidéo finie s'appelle **`generation/videos/plan-XX-final.mp4`** (ou `plan-06-08-final.mp4` pour une prise) :
`plan_parle.py` le fait tout seul ; pour une image animée, `kie.py animer … --sortie generation/videos/plan-XX-final.mp4`.
Sans `--go` : prix seulement. `--go` après son OK. Tout en 720p. Kie veut un clip d'origine de 3 s minimum : les plans plus
courts sont ralentis pour l'envoi puis remis à la bonne vitesse. Refus de modération (« content violates… ») = 0 crédit :
relancer avec `--boucle`, ou en image animée. Dans un prompt d'image animée avec un emballage : « the box front stays
facing the camera » (sinon le texte se déforme).
Chaque plan : la comparaison « original | copie » envoyée dans le chat ; un plan refusé = refait seul.
**Voix off** : la voix est découpée par plan dans `generation/videos-devis.json`, **chaque coupe tombe entre deux mots**
(jamais au milieu d'un mot) ; pour juger le son, montrer aussi **la séquence montée avec la voix en continu**.

### 9. Le montage (gratuit)
- Sous-titres comme l'original (mot par mot, blanc, gras, au centre) : `python3 $SKILL/scripts/sous_titres.py <dossier>`
  (horaires de la voix, orthographe du texte écrit).
- Pub **parlée** : `python3 $SKILL/scripts/assembler.py <dossier>` (lit `generation/montage.json`, fait à l'étape 7 bis ;
  sous-titres d'abord, pour qu'ils soient brûlés sur la copie).
- Pub en **voix off** : `python3 $SKILL/scripts/monter_rythme.py <dossier> --ancres <plan du produit> <plan face caméra>
  --levres <plan face caméra>` → **au rythme de l'original** : chaque plan à sa durée d'origine, gestes à vitesse
  naturelle, voix accélérée juste ce qu'il faut (≈ ×1,05, même timbre) pour durer autant que l'original. Jamais de geste
  étiré à la phrase traduite (sinon tout paraît au ralenti).
Sortie : `generation/videos/COPIE.mp4` + `COMPARAISON COMPLETE.mp4` (original | copie).

### 10. ✋ Contrôle
Lui envoyer la copie et la comparaison, avec un tableau plan par plan (✅ / ⚠️) et ce qui a été dépensé (solde Kie
avant/après). Ce qui cloche → on refait le plan concerné seulement.
