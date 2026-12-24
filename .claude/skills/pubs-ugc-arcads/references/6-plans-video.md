# Étape 6 : les plans vidéo

## Découper

- Un plan = un lieu et une action principale. De 4 à 12 secondes.
- Garde un échange entre deux personnes dans un seul plan.
- Sépare les plans **parlés** (on voit la bouche) et les plans **voix off** (mains, produit, détail). C'est ce qui donne les lèvres les plus justes.

## Réglages

Modèle par défaut : Seedance 2.5, 9:16, 720p, son activé. Plus de qualité si l'utilisateur le demande et accepte le prix.

- Images de référence : le personnage validé, la fiche produit, et une vraie photo du produit.
- Audio de référence : la piste du plan, si quelqu'un parle à l'écran.
- Pas de vidéo de référence, sauf une vidéo de l'utilisateur ou d'une personne d'accord. Attention : l'IA recopie alors aussi la position du corps.

## La forme d'un prompt

Utilise les modèles de `modeles/prompts.md`. L'ordre qui marche :

1. le type de vidéo et la caméra ;
2. à quoi sert chaque image ;
3. le découpage à la seconde : qui fait quoi, avec quelle main ;
4. qui parle, quand, avec la phrase exacte ;
5. l'état du produit et sa taille ;
6. les sons ;
7. les interdits courts.

## Ce qui rate souvent, et quoi écrire

| Le problème | La phrase à ajouter |
|---|---|
| La bouche reste fermée pendant la voix | « Elle parle dès la première image, bouche articulée, lèvres synchronisées avec l'audio. » |
| Le mauvais personnage parle | « Une seule personne parle à la fois. Pendant ce temps, l'autre garde la bouche fermée. » |
| Deux exemplaires du produit | « Un seul exemplaire, dans sa main droite, du début à la fin. » |
| Le produit grandit ou rétrécit | « Il tient dans la paume et garde cette taille. » |
| Une main en trop | « Sa main gauche reste posée hors du cadre. » |
| L'effet commence trop tôt | « Avant l'appui, rien. À 2 s, elle appuie. La brume sort ensuite. » |
| La saleté revient après le nettoyage | « La surface nettoyée reste propre jusqu'à la fin. » |
| Un texte ou une marque inventés | « Aucun texte, aucun logo, nulle part. » |
| Trop beau pour être vrai | « Léger tremblement de main, lumière du jour, peau réelle, pièce en désordre. » |

Une seule correction à la fois : si tu changes tout, tu ne sais pas ce qui a marché.

## L'accroche d'abord

Lance le premier plan seul. Contrôle-le (étape 7), montre-le, et demande : « On garde ce style pour la suite ? » Après le oui, lance tous les autres plans.

Un plan raté deux fois de suite : simplifie l'action, ou coupe-la en deux plans.
