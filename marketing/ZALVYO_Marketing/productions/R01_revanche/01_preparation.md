# R01 · « Revanche » (storyboard n° 1 d'Alass, 42 s) : préparation

Date : 01/01/2027. **Rien n'est généré. En attente du OK d'Alass.**
Avatar 1 (elle ne se reconnaît plus). Histoire **inventée** : aucune vraie personne de notre recherche ne parle d'un ex-mari. La douleur (se sentir vieille, vouloir se cacher) est réelle : Reddit r/GenX.

## 3 hooks (0-5 s)

| | Voix (italien) | Français | Texte écran |
|---|---|---|---|
| **A** (storyboard) | Ho incontrato il mio ex marito. Non mi ha nemmeno riconosciuta. | J'ai croisé mon ex-mari. Il ne m'a même pas reconnue. | Non mi ha riconosciuta. |
| **B** | Vent'anni di matrimonio. Mi è passato accanto, e non mi ha vista. | Vingt ans de mariage. Il est passé à côté de moi, et il ne m'a pas vue. | Vent'anni. E non mi ha vista. |
| **C** | Ho visto il mio ex marito al mercato. E ho desiderato solo un cappello. | J'ai vu mon ex-mari au marché. Et je n'ai eu envie que d'un chapeau. | Volevo solo un cappello. |

Conseil : **A** en premier, avec la chute « Stavolta si è girato lui » qui lui répond. C s'inspire d'une vraie phrase (le chapeau). Les trois utilisent le même clip : tester B et C ne coûte que la voix.

## Voix complète (hook A)

Ho incontrato il mio ex marito. Non mi ha nemmeno riconosciuta.
Dopo la separazione avevo smesso di guardarmi allo specchio. Capelli piatti, spenti. Li tenevo sempre legati.
Quel giorno ho detto basta.
Ho ricominciato da un gesto semplice. Sessanta secondi, dalle radici.
Capelli puliti, leggeri. Finalmente sciolti.
Stavolta si è girato lui. Io no.
Il rituale comincia dalle radici.

## Images à générer (13)

Style : animation 3D chaleureuse, personnages originaux. Modèle : nano-banana-3, 9:16, 60 SBC l'image.

| # | Image | Sert à |
|---|---|---|
| F1 | Fiche Giulia, cheveux attachés, 50-58 ans, châtain, sans gris | visage de référence |
| F2 | Fiche Giulia, cheveux détachés, **même densité** | visage de référence |
| F3 | Fiche de l'ex-mari | visage de référence |
| I1 | Marché : il passe sans la voir | clip 1 |
| I2 | Cuisine sombre, il part avec une valise | clip 2 |
| I3 | Salle de bain, Giulia face au miroir, cheveux plats attachés | clip 3 |
| I4 | Brosse avec quelques cheveux | image fixe animée au montage |
| I5 | Elle range ses flacons sans marque dans un carton | clip 4 |
| I6 | Douche, épaules couvertes par le cadrage : la barre sur les racines | clip 5 |
| I7 | Massage, mousse, geste lent | clip 6 |
| I8 | Miroir : elle détache ses cheveux propres | clip 7 |
| I9 | Nouveau manteau, elle sort, posture droite | clip 8 |
| I10 | Même marché : il se retourne, elle continue en souriant | clip 9 |

## Clips à générer (9)

Modèle : muse-video-2, mode « frames » (l'image contrôlée devient la première image). C'est la méthode qui a gardé le visage stable sur la V38.

| Clip | Temps | Durée | SBC |
|---|---|---|---|
| 1 Marché, il passe | 0-5 s | 5 s | 503 |
| 2 La valise | 5-10 s | 5 s | 503 |
| 3 Le miroir | 10-14 s | 4 s | 402 |
| (I4 brosse, image fixe) | 14-16 s | | 0 |
| 4 Le carton | 16-20 s | 4 s | 402 |
| 5 La barre sur les racines | 20-24 s | 4 s | 402 |
| 6 Le massage | 24-28 s | 4 s | 402 |
| 7 Cheveux détachés | 28-31 s | 4 s | 402 |
| 8 Le manteau | 31-34 s | 4 s | 402 |
| 9 Il se retourne | 34-39 s | 5 s | 503 |
| Photo de la barre + offre | 39-42 s | | 0 |

## Coût estimé

| Poste | SpyBox (SBC) |
|---|---|
| 13 images × 60 | 780 |
| 9 clips (39 s) | 3 921 |
| **Total si tout est bon du premier coup** | **4 701** |
| Réserve : 2 images + 1 clip de 5 s à refaire | 623 |
| **Maximum** | **5 324** |

Voix : ≈ 600 crédits ElevenLabs (reste 6 710). Musique : 0 si on reprend une musique déjà payée. Solde SpyBox : 75 579, dont 25 571 utilisables ce mois-ci (plafond de la clé).

**Étape 1 seulement : F1, F2, F3 et I1 = 240 SBC.** Alass valide le style et les visages avant le reste.

## Photo de la barre

Le dossier `assets/produit/` n'existe pas dans le projet. Images disponibles :
- `marketing/ZALVYO_Marketing/statiques_lot2/REF_produit_zalvyo_barre.webp` : fond blanc, vert vif, lisse.
- `marketing/ZALVYO_Marketing/references_produit/REF_zalvyo_rituel_4_etapes.webp` : vert vif, barre mouillée en main. Utile pour les plans de douche.
- `marketing/ZALVYO_Marketing/references_produit/REF_zalvyo_main_visage.webp` : barre seulement ; la femme a des cheveux gris, ne pas reprendre son visage.
- `marketing/ZALVYO_Marketing/productions/V38_riga_luce/images_cles/plans/barre.jpg` : vert plus doux, petits points.

Le vert et la surface ne sont pas les mêmes d'une image à l'autre. Rien ne prouve que ce sont de vraies photos : Alass doit dire laquelle ressemble à la barre reçue, ou envoyer 2-3 photos au téléphone.

## Prompt de base

```
Vertical 9:16, warm stylized 3D animated film look, original character design, soft cinematic light, expressive face.
Giulia, Italian woman about 54, fine chestnut brown hair with no grey or white, same hair density in every image, same character as the reference image.
[action], in [place].
The product matches the product photo exactly: same rounded triangle shape, same green, same proportions, engraved ZALVYO.
No existing character, no studio logo, no other brand, no text, no watermark.
```

## À vérifier avant le montage

1. **Offre** : la pub dit 2+2 gratis + 3 regali. Le 30/12/2026, le panier mettait 3 barres au lieu de 4 (fichier 24). À recontrôler sur zalvyo.com.
2. Mention « Storia di fantasia » en petit sur les 3 dernières secondes, comme dans le storyboard.
3. Fin différente des autres pubs : offre sur de petites étiquettes de marché, en rappel du décor.
4. Meta : Giulia parle d'elle-même, aucune question à la spectatrice.
