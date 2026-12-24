# Les prompts (étapes 6 et 8)

Toujours en anglais pour les modèles. Une référence = l'image du plan original (le cadrage, la pose, la lumière) + la photo
du produit s'il en a une. Réalisme « UGC » : téléphone, lumière naturelle, peau réelle, rien de « cinéma ».

## Bloc commun (à mettre dans chaque prompt)
```
Vertical 9:16 smartphone UGC video frame, shot on an iPhone, natural light, authentic and casual, real skin texture with
pores and small imperfections, no retouching, not cinematic. No text, no captions, no subtitles, no logo, no watermark.
Copy the framing, pose, gesture and camera distance of reference image 1, but with a different person and setting
as described below.
```

## Image de départ — plan `parle` (face caméra)
```
{BLOC COMMUN}
A {âge} {origine} {homme/femme}, {look}, talking to the camera mid-sentence, {geste du plan original}.
Setting: {décor}. {S'il tient le produit :} They hold {produit} {comme dans l'original : à hauteur du visage, étiquette vers
l'objectif}, the product sharp and readable, exactly the product of reference image 2.
```

## Image de départ — plan `produit` / `demo`
```
{BLOC COMMUN}
Close-up of {mains / personne} {action de l'original : ouvre, applique, montre…} {produit} in {décor}. Same angle and
distance as reference image 1. The product is exactly the one in reference image 2, label readable.
```

## Vidéo — plan `parle`, méthode propre (image + voix)
- Kie `kling/ai-avatar-standard` : `prompt` = « Natural talking UGC selfie, small head movements, natural blinking, {geste},
  handheld phone slight shake. » (la parole vient du son).
- Higgsfield `wan2_7` : start_image = l'image de départ, `audio_references` = la voix du plan (découpée au bon horaire),
  même prompt.

## Vidéo — plan `parle`, méthode rapide (Veo 3.1)
```
{description de l'image}. The person says, in {langue} with a {accent} accent, naturally and casually: "{phrase exacte du
plan}". Handheld smartphone selfie, slight natural shake, no music.
```
(8 s maximum par plan ; une phrase par plan.)

## Vidéo — plans sans parole (`produit`, `demo`, `coupe`, `animation`)
```
{description de l'image}. {Mouvement de l'original : la main approche le produit, la caméra recule…}. Handheld, natural,
{durée} seconds, no speech.
```

## Ce qui trahit l'IA (à éviter, à vérifier au zoom)
Mains à 6 doigts, étiquette du produit qui change de texte, peau trop lisse, regard fixe, dents floues, décor « parfait ».

## Avatar (étape « références ») — méthode en 2 temps
1. **Le visage seul, SANS l'image d'origine** (sinon l'IA recopie la personne) : description en texte de quelqu'un du même
   âge / même origine / même coiffure, avec des traits clairement autres (forme du visage, nez, yeux, bouche).
2. **Le visage dans la scène** : référence 1 = le visage obtenu (« WHO she is »), référence 2 = une image du plan d'origine
   (« EVERYTHING ELSE ») :
```
Two references. Reference 1 = WHO she is (the face). Reference 2 = EVERYTHING ELSE (the scene).
Take the face identity from reference 1 (face shape, nose, eyes, smile lines) — she must NOT turn into the person of
reference 2. Put her into the exact scene of reference 2, copied 1:1: same framing, same posture and hands, same camera
distance and angle, same light, same room, same products. Match the look of reference 2: {coiffure}, {lèvres},
{sourcils}, {peau : bronzée, brillante, taches, rides, pores}, {bijoux}. She wears {vêtement, nouvelle couleur}. No tattoo.
Authentic, slightly imperfect phone image. No text, no logo, no watermark.
```
