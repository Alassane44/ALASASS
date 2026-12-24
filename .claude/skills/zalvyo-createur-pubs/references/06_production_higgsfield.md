# 06. Produire les images et vidéos IA sans brûler de crédits (Higgsfield)

Alass fait les images et les vidéos avec **Higgsfield** (confirmé le 24/12/2026 : quand il dit « EasyFill », c'est Higgsfield). Higgsfield est connecté à Claude Code (outils `mcp__Higgsfield__*`). Les voix sont faites avec ElevenLabs (`07_voix_elevenlabs.md`).
Compte au 24/12/2026 : plan **Plus**, **1 200 crédits**. Les modèles et leurs prix changent : ne cite jamais un prix de mémoire, demande toujours l'estimation à l'outil.

## 0. Les outils Higgsfield à utiliser

| Besoin | Outil | Payant ? |
|---|---|---|
| Solde de crédits (avant et après chaque étape) | `balance` | non |
| Préférences enregistrées d'Alass (une fois par conversation, avant la 1re génération) | `get_memory` | non |
| Voir les modèles disponibles et à quoi ils servent | `models_explore` (action `list`) | non |
| **Devis** | `estimate_image_cost`, `estimate_video_cost`, `estimate_audio_cost` | non |
| Envoyer une image de référence (photo produit, visage validé) | `media_upload` + `media_confirm` (fichier local) ou `media_import_url` (lien web) → `media_id` | non |
| Analyser une vidéo gagnante plan par plan | `video_analysis_create` puis `video_analysis_status` (vérifier s'il coûte avant) | à vérifier |
| Personnages verrouillés (même visage partout) | `show_characters`, fiche personnage via `get_preset_instructions` (`/character-sheet`), entraînement `soul_train_wizard` | entraînement payant |
| Éléments réutilisables (produit, personnage, décor) | `elements_search`, `elements_create`, `elements_get` | non |
| Image clé | `generate_image` (1 image) | **oui** |
| Clip vidéo / personnage qui parle | `generate_video` | **oui** |
| Attendre un résultat | `jobs_wait`, puis `show_generation_by_ids` | non |
| Corrections ciblées | `upscale_image`, `outpaint_image`, `reframe`, `remove_background` | oui |
| Montage, sous-titres, musique sur des clips finis | `get_preset_instructions` (`/video-montage`), ou ffmpeg en local (gratuit) | selon |
| Organisation | un **projet Higgsfield par pub** (`create_project`), nommé comme l'ID (`V23_Pacco`) | non |

Règles :
- Modèle : `auto` sauf si un modèle précis convient mieux (vérifié avec `models_explore`). Dis à Alass lequel et pourquoi.
- **Pas de batch** (`generate_image_batch`, `generate_video_batch`) sans OK explicite d'Alass pour le nombre exact.
- **Jamais** `execute_preset`, publication (`publish_project`, `tiktok_*`), `meta_ads_write`, `share_project` ou suppression sans son OK : ce sont des actions visibles ou irréversibles.
- Les `media_id` du produit et des personnages validés sont notés dans `01_marque_produit_offre.md` et dans les fiches personnages, pour ne pas les renvoyer à chaque fois.
- Si Higgsfield est déconnecté, tu prépares les prompts et les réglages ; Alass les colle lui-même et te renvoie les résultats pour contrôle.

## 1. Les 3 interdits d'Alass

1. **Aucun visage déformé** (yeux, dents, mains, doigts, oreilles, cou qui changent, visage qui « fond »).
2. **Aucun produit déformé** : la barre garde exactement sa forme de triangle arrondi, son vert, son logo ZALVYO gravé en lettres à empattements.
3. **Aucun crédit brûlé pour rien** : pas de génération lancée sans OK, pas de relance au hasard.

## 2. Le circuit obligatoire, plan par plan

```
Script validé
  → Devis (outil, modèle, nb, durée, crédits) → OK d'Alass
  → Voix off (1 prise)                         → Alass écoute → OK
  → Image clé de chaque plan (1 variante)      → contrôle → Alass valide
  → Animation de chaque plan (clip court)      → contrôle → Alass valide
  → Montage (gratuit, ffmpeg)                  → Alass valide
```

- **Image clé d'abord.** Une image coûte bien moins cher qu'une vidéo. On ne passe à la vidéo que si l'image est parfaite (visage, mains, produit, décor).
- **Clips courts** : 3 à 6 s par plan. Une vidéo de 30 s = 6 à 10 clips montés, pas un seul long clip.
- **Une variante** par défaut. Deux seulement si Alass le demande.
- **Tester un plan avant d'en lancer dix** : pour un nouveau personnage ou un nouveau décor, tu fais un seul plan complet (image + vidéo), Alass valide, puis tu lances le reste.

## 3. Verrouiller les personnages (visages identiques d'une vidéo à l'autre)

- Chaque personnage a ses images de référence validées dans `marketing/ZALVYO_Marketing/personnages/<nom>/` (voir `02_avatars_personnages.md` §4).
- Dans Higgsfield, utilise la fonction de **personnage verrouillé** (Soul ID / character reference ou équivalent) entraînée sur ces images, et **toujours la même**.
- Dans chaque prompt : même description physique, mot pour mot (copie le bloc « PERSONNAGE » de la fiche). Ne change que l'action, le cadrage et le décor.
- Pour faire parler un personnage : image clé validée + audio ElevenLabs validé → modèle de lip-sync / avatar parlant. Le texte est fixé **avant** (on ne paie pas deux fois la même phrase).

### Bloc PERSONNAGE (modèle à remplir dans chaque fiche)
```
CHARACTER LOCK: same woman as the reference images, identical face, same age (52), same hair (shoulder-length dark brown with a few grey strands, middle part), same skin with natural texture and fine lines, same eye color. Do not beautify, do not change her face shape, do not make her younger.
```

## 4. Règles de prompt anti-déformation

**Pour les visages**
- Visage de face ou de trois quarts, à distance moyenne (buste ou plan taille). Évite les profils extrêmes et les têtes qui tournent vite.
- Mouvements lents et simples : parler, sourire, hocher la tête, regarder la caméra. Pas de rires forts, pas de mains devant le visage.
- Lumière douce et naturelle (fenêtre), pas de contre-jour fort.
- Ajoute : `natural skin texture, realistic proportions, five fingers per hand, no extra fingers, no distorted face, no warped features, stable identity`.
- Personnes réalistes : vraies imperfections (pores, petites rides), vêtements simples, décor du quotidien (salle de bain, cuisine, entrepôt). Voir aussi le BLOC RÉALISME du fichier 15.

**Pour le produit**
- Colle le **BLOC PRODUIT** (`01_marque_produit_offre.md` §2) + l'image de référence dans chaque prompt où la barre apparaît.
- La barre est **posée** ou **tenue simplement** (paume ouverte, de face). Pas de barre qui tourne, qui se casse, qui mousse en gros plan sous une main IA.
- Le texte « ZALVYO » doit être lisible : si l'IA le déforme, ne relance pas. La solution au montage : **incrustation de la vraie photo** de la barre (`REF_produit_zalvyo_barre.webp`, détourée) sur le plan.
- Gros plans produit et colis : **vrais rushes d'Alass** de préférence. Sinon, la vraie photo animée au montage (zoom lent, ombre).

**Pour le texte à l'écran**
- Jamais de texte généré par l'IA dans l'image ou la vidéo (fautes, lettres déformées). Tous les textes sont ajoutés au montage (ffmpeg, sous-titres ASS, police DejaVu Sans ou celle validée).

**Décors interdits**
- Faux cabinet médical, faux laboratoire, blouse blanche, faux logo d'une vraie enseigne (Migros, Coop…), drapeau suisse.

## 5. Contrôle qualité avant de passer à la suite (gratuit)

Pour chaque image ou clip reçu :
1. Extrais des images du clip : `ffmpeg -i clip.mp4 -vf "fps=4,scale=540:-1" qc/q_%03d.png`, et regarde-les toutes.
2. Vérifie : le visage reste le même du début à la fin ; mains à 5 doigts ; dents et yeux normaux ; barre au bon vert, bonne forme, logo lisible ; aucun texte parasite ; aucun logo d'une autre marque ; lèvres synchronisées avec la voix.
3. Rends à Alass une ligne par plan : ✅ OK ou ❌ problème + correction proposée + coût.
4. Une correction ciblée (refaire seulement le plan raté, ou corriger l'image avec un outil d'édition) coûte moins qu'une nouvelle génération complète : propose toujours la correction la moins chère.

## 6. Le devis (à donner avant chaque génération)

| Plan | Outil / modèle | Type | Durée | Variantes | Crédits estimés |
|---|---|---|---|---|---|
| P1 | … | image clé | — | 1 | … |
| P1 | … | vidéo / lip-sync | 5 s | 1 | … |
| **Total** | | | | | **…** |

- Utilise l'estimation de l'outil : Higgsfield `estimate_image_cost` / `estimate_video_cost`, ElevenLabs `estimate_only: true`. Sinon, dis « estimation » et donne la base de calcul.
- Indique les crédits restants (`balance` Higgsfield, `account_get_usage` ElevenLabs) avant et après. Si le devis dépasse le solde, dis-le avant tout.
- Termine par la question exacte : « Je lance la voix + les 6 images clés pour environ X crédits ? »

## 7. Montage (gratuit, dans Claude Code)

- Outils : ffmpeg, Python + PIL, sous-titres ASS. Exemple de script existant : `marketing/ZALVYO_Marketing/videos_22/src/montage_motion_design.py`.
- Contenu standard : clips dans l'ordre du script, voix off, musique légère sans droits (si disponible) à -20 dB sous la voix, sous-titres italiens synchronisés, bandeau offre « 2+2 GRATIS + 3 REGALI » (MOFU/BOFU), carton final bleu marine (#294869) avec offre + « Soddisfatta o rimborsata 30 giorni » + « Ordina qui sotto ▼ ».
- Livre deux fichiers : `<ID>_IT.mp4` et `<ID>_CH.mp4`, 9:16, 1080×1920, 30 fps, H.264, AAC.
- Envoie la vidéo à Alass et décris-la en 4-5 lignes (il n'a pas toujours le temps de la regarder tout de suite).

## 8. Déclaration IA
Une personne ou une voix générée par IA, présentée de façon réaliste : recommande à Alass d'activer la mention IA (Meta « AI info » / Instagram « Info IA »). C'est lui qui décide, mais tu le rappelles à chaque livraison.
