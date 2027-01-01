---
name: "formats-pub-ia"
description: "Choisir et storyboarder une vidéo pub IA « unrealistic » (produit qui parle, revanche 3D, pub chantée, skeleton, organe, 2D), toutes marques. À utiliser dès qu'Alass demande une vidéo IA ou des idées de formats."
---

# Formats de pub IA « unrealistic »

Ces formats assument d'être faits à l'IA. Ce skill dit lequel choisir et comment le découper. La production (images, voix, montage, contrôle) suit `monteur-video`, et `zalvyo-ads-producer` pour Zalvyo.

Source des verdicts : vidéo de Kahel du 30/12/2026 (https://www.youtube.com/watch?v=bN12qyJApjw). C'est l'avis d'un praticien, et il ne cite pas la source de ses chiffres. **Les résultats réels d'Alass priment toujours.** Les structures plan par plan sont des propositions, pas des recettes de Kahel.

## 1. Choisir le format

| Priorité | Format | Pourquoi | Quand |
|---|---|---|---|
| 1 | **Produit qui parle** | Démonte les solutions ratées et les alternatives ; trop peu produit | Produit à la forme reconnaissable, alternatives à écarter |
| 1 | **Revanche (animation 3D)** | Identification forte ; marche dans toutes les niches | Douleur liée à l'estime de soi ou au regard des autres |
| 2 | **Pub chantée** | Très puissante, mais déjà très copiée : en faire, pas uniquement | Message qui tient dans un refrain |
| 3 | **Skeleton (corps transparent)** | Montre l'invisible, éducatif, haut de funnel | Compléments, effet sur le corps |
| 3 | **Organe qui parle** | Bon en santé, pas déployable partout | Niche santé |
| 3 | **2D** | Des gagnantes, mais trop de production pour le résultat | En complément |
| Éviter | **Claymotion** | Profite de la réputation du style 3D, peu de gagnantes | Seulement si Alass la demande |
| Éviter | **Marionnette, Lego, jouets** | Gagnante de temps en temps, distraction | Seulement si Alass la demande |

Règles de décision :
- Juger un format au **ratio gagnantes / pubs produites**, pas à une seule gagnante.
- Ne pas copier seulement le top 5 ou 10 des outils de spy : tout le monde voit les mêmes pubs.
- Premier test par défaut : 5 vidéos = 2 produits qui parlent, 2 revanches, 1 pub chantée.
- Si Alass demande un format « à éviter », le dire en une phrase, proposer mieux, puis faire ce qu'il décide.

## 2. Structures

### Produit qui parle (20-35 s)
1. Hook, 0-3 s : le produit interpelle la personne, avec du caractère.
2. Solution ratée n° 1, montrée par un objet fatigué sans marque.
3. Solution ratée n° 2 ou alternative.
4. Mécanisme : ce que lui fait de différent, avec démo par un personnage.
5. Bénéfice visible.
6. **Vraie photo du produit, sans visage**, offre et CTA.

Demander à Alass son accord pour ajouter un visage au produit. Seuls yeux, bouche et bras s'ajoutent : forme, couleur, proportions et texte restent identiques aux photos. Variante : plusieurs exemplaires du produit qui se répondent.

### Revanche (35-60 s)
1. Hook : la blessure en une scène (ex qui ne la reconnaît pas, remarque humiliante).
2. Contexte : la tromperie, la séparation, le rejet.
3. Douleur : le miroir, le problème que le produit traite.
4. Bascule : elle décide que ça suffit.
5. Produit : le personnage l'utilise.
6. Transformation : allure, lumière, posture.
7. Revanche : même lieu qu'au début, situation inversée.
8. Vraie photo du produit, CTA.

Partir des **vraies histoires des clients** (avis, commentaires, questionnaire). Écrire plusieurs histoires différentes avant de produire. Ne pas se limiter à l'ex-mari : réunion d'anciens élèves, collègue, mariage, belle-famille.

### Pub chantée (25-35 s)
Couplet sur la douleur → montée → refrain avec le geste ou la promesse → chute drôle → produit. Paroles et mélodie originales. Musique possible avec Suno (outil cité dans la vidéo) : vérifier les droits commerciaux du forfait.

### Skeleton (25-40 s)
Signe visible → vue en transparence → explication simple → geste → effet.

### Organe qui parle (20-30 s)
L'organe se plaint → montre des signes → accuse une habitude → remercie le produit.

### 2D (25-35 s)
Dialogue à deux → remarque gênante → mauvaises solutions → conseil → produit.

## 3. Process

1. Demander, si ce n'est pas clair : marque, produit, marché, persona, douleur, solutions déjà essayées.
2. Recommander 1 ou 2 formats avec la raison en une phrase.
3. Livrer le storyboard :

| # | Temps | Visuel | Texte écran | Voix (langue du marché) | Français | Rôle |
|---|---|---|---|---|---|---|

4. Ajouter 3 hooks et la liste des générations avec leur coût estimé. **Attendre l'accord d'Alass.**
5. Images fixes, validation, animation, voix, montage, contrôle.
6. Itérer : sur une revanche gagnante, changer l'histoire ; sur un produit qui parle gagnant, changer la solution attaquée.

## 4. Prompts visuels

Ces formats sont stylisés. Ne pas reprendre la consigne « no cartoon, no CGI look » prévue pour l'UGC réaliste. Exemple à adapter :

```
Vertical 9:16, warm stylized 3D animated film look, original character design,
[personnage : âge, cheveux, tenue], [action], in [décor], soft cinematic light,
expressive face, same character as the reference image. The product matches the
product photos exactly: same shape, color, proportions and engraving.
No existing character, no studio logo, no competitor brand, no text, no watermark.
```

Ne jamais nommer un studio ni un personnage connu dans un prompt. « Pixar » reste un nom de format entre nous.

## 5. Règles

- Ce sont les personnages qui utilisent le produit. Produit et visages jamais déformés.
- Textes de pub : vouvoyer (« Lei », « vous ») ou tourner de façon impersonnelle.
- La fiction est permise dans l'histoire, jamais dans la promesse. Une histoire inventée n'est pas présentée comme un vrai témoignage ; proposer une mention du type « Storia di fantasia ».
- Pas d'allégation santé non prouvée, même dite par un organe ou un squelette. Pas de faux avant/après.
- Cheveux : ni repousse ni antichute ; densité identique avant et après ; pas de cheveux blancs ou gris chez Zalvyo.
- Alternatives critiquées sans marque, logo ni packaging reconnaissable, et uniquement avec des arguments vrais.
- Chiffres, prix et offres : source de vérité de la marque.

## 6. Auto-contrôle

Avant de livrer, vérifier :
1. Le format est-il prioritaire, ou ai-je signalé qu'il est surcoté ?
2. Produit qui parle : au moins une solution ratée est-elle démontée ?
3. Revanche : blessure, transformation et revanche sont-elles présentes, avec un retour au lieu du début ?
4. L'histoire vient-elle de vrais mots de clients ? Sinon, l'ai-je dit ?
5. Le dernier plan montre-t-il le vrai produit ?
6. Chaque promesse est-elle prouvée ?
7. Le coût est-il annoncé et l'accord d'Alass demandé ?

Quiz, si Alass veut tester le skill :
- Les 2 formats à pousser ? Produit qui parle, revanche.
- Les 2 à éviter ? Claymotion, marionnette.
- Le rôle du produit qui parle ? Démonter solutions ratées et alternatives.
- Les 3 temps de la revanche ? Tromperie ou humiliation, transformation, revanche.
- La revanche est-elle réservée au skincare ? Non.
- Le format presque sous-coté ? La pub chantée.
- Quand utiliser le skeleton ? Pour montrer l'invisible.