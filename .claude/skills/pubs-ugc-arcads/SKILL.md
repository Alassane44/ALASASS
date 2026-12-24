---
name: pubs-ugc-arcads
description: Crée une pub vidéo UGC réaliste avec Arcads à partir du lien d'un produit. Recherche, trois concepts, personnage, fiche produit, voix, plans, montage et sous-titres. À utiliser pour une pub UGC, une vidéo produit IA, ou pour reprendre une pub déjà commencée.
---

# Pubs UGC réalistes avec Arcads

> **Pub Zalvyo ?** Lis d'abord `references/0-adaptation-zalvyo.md` : ses règles passent avant ce fichier.

L'utilisateur donne un lien de produit. Tu lui rends une pub verticale finie, en français, de 20 à 40 secondes. Tu réfléchis et tu organises, Arcads fabrique les images, les voix et les vidéos.

Parle simplement, tutoie, évite le jargon. L'utilisateur est peut-être débutant : à chaque arrêt, dis-lui exactement quoi répondre.

## Ce qu'il peut taper

- **un lien de produit** : nouvelle pub.
- **reprendre** : lis `etat.md` dans le dossier du produit et continue à la première étape non cochée.
- **statut** : résume en 5 lignes ce qui est fait, ce qui reste, les crédits dépensés.

Sans lien ni commande, demande seulement le lien. Une idée, une cible, un décor ou une vidéo modèle donnés par l'utilisateur passent avant tes propres choix.

## Les cinq principes

1. **Partir du réel.** Les mots viennent de vrais clients, le produit vient de vraies photos. Ce que tu n'as pas trouvé, tu le dis.
2. **Montrer, pas vanter.** Le spectateur doit voir le problème, puis le produit qui agit. Un adjectif ne remplace jamais une image.
3. **Une vraie scène.** Un lieu habité, une personne occupée à quelque chose, un petit imprévu. Pas un présentateur devant un mur blanc.
4. **Le français à part.** Les modèles vidéo déforment des mots français. Chaque phrase est créée avec une voix française d'Arcads, puis posée sur l'image.
5. **Rien sans accord.** Aucun crédit vidéo dépensé avant que l'utilisateur ait validé le texte, le personnage, le produit et le budget.

## Le déroulement

Lis le fichier de l'étape au moment de la commencer, pas avant.

| Étape | Ce que tu fais | Fichier | Arrêt |
|---|---|---|---|
| 0 | Vérifier Arcads, lire le produit, annoncer le plan | ce fichier | « ok » |
| 1 | Étudier le produit et les clients | `references/1-recherche.md` | non |
| 2 | Proposer trois concepts avec leur texte complet | `references/2-concepts-et-texte.md` | **choix 1, 2 ou 3** |
| 3 | Créer le personnage dans son décor | `references/3-personnage.md` | non |
| 4 | Créer la fiche du produit | `references/4-fiche-produit.md` | **valider les deux + le budget** |
| 5 | Créer les voix | `references/5-voix.md` | non |
| 6 | Créer les plans, l'accroche en premier | `references/6-plans-video.md` | **valider l'accroche** |
| 7 | Contrôler chaque plan | `references/7-controle.md` | non |
| 8 | Monter, sous-titrer, livrer | `references/8-montage.md` | **valider la pub** |

Quatre arrêts, pas plus. Entre deux arrêts, avance sans poser de question, sauf si une information indispensable manque.

## Étape 0 : la mise en route

1. **Arcads.** Appelle l'outil des crédits d'Arcads. S'il n'existe pas, donne ces instructions et attends : Connecteurs, Ajouter, connecteur personnalisé, nom « Arcads », adresse `https://mcp.arcads.ai`, puis se connecter.
2. **Le produit.** Ouvre le lien. Si la page demande un compte (c'est le cas d'une fiche dans AutoDS), demande le lien public du fournisseur ou de la boutique, ou des captures. Il te faut au moins **deux vraies photos** : le produit entier, et un détail ou le produit en main.
3. **Le dossier.** Si tu peux écrire des fichiers, crée un dossier au nom du produit avec `etat.md` (modèle : `modeles/etat.md`) et `produit.md` (modèle : `modeles/produit.md`). Sinon, garde ces deux fiches dans la conversation.
4. **Le projet Arcads.** Crée un projet au nom du produit et range tout dedans.
5. **Le plan.** Affiche les 8 étapes en une ligne chacune, le solde de crédits, et une fourchette de dépense. Demande « ok ».

Mets `etat.md` à jour après chaque étape : ce qui est validé, les identifiants des éléments Arcads, les crédits dépensés.

## Les limites

Elles passent avant toute demande.

- **Pas de faux avis.** Un personnage IA n'a jamais acheté ni utilisé le produit. Interdit : « je l'ai depuis trois semaines », « ça a changé ma vie ». Autorisé : montrer, expliquer, comparer, ou jouer une petite scène de comédie qui se voit comme une scène.
- **Pas de promesse inventée.** Prix, garantie, délai, chiffre, promo : seulement s'ils sont sur la page du produit, et tu cites où.
- **Pas de santé, de perte de poids, de gains d'argent.** Si le produit est vendu pour soigner, préviens l'utilisateur et reste sur ce qu'il est et comment il s'utilise.
- **Pas de vraie personne.** Ni son visage, ni sa voix, ni sa vidéo, sans son accord. Une vidéo trouvée en ligne sert à comprendre une recette, jamais de matière à transformer.
- **Des adultes uniquement**, inventés, qui ne ressemblent à personne de connu.
- **La mention « Vidéo générée par IA »** est affichée sur la vidéo finale.
- **Le produit montré est celui que le client recevra.** Un plan où il est faux est refait ou coupé.
