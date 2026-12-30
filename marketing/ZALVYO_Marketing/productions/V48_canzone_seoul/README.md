# V48 · Canzone « Quello che ho imparato a Seoul » (production)

Script : `../../26_flova_15_videos/V48_IT_canzone_seoul.md` (paroles validées le 30/12/2026).

## Fiches visage (compte Higgsfield 2, seedream_5_5, 30/12/2026)

| Personnage | Fichier | job_id (à passer en image_references) |
|---|---|---|
| Chiara, 46 ans (avec vue de dessus du crâne à moitié vide) | images_cles/01_fiche_chiara.png | 2a285486-6049-407e-883f-d4eb2b46efaf |
| Jin, 30 ans | images_cles/02_fiche_jin.png | d4ff1d8a-5c9d-400d-9932-bb9722605bf5 |
| Mamma, 72 ans | images_cles/03_fiche_mamma.png | edf39a9b-c8f0-47af-9b2b-b4b67f6db831 |
| Barre ZALVYO (photo produit, nom gravé) | V34_mio_marito/images_cles/plan21.png | 03408622-7409-4a04-8e56-f78091502674 (media compte 2) |

Statut : fiches validées par Alass (« Visages validés », 30/12/2026). Chanson Suno : à faire par Alass.

## Chanson et maquette (30/12/2026)

- Chanson Suno d'Alass : `musique/V48_chanson_suno_v1.wav` (3 min 19, ≈ 92 BPM). Coupée au premier mot chanté (9,3 s) jusqu'à 196,5 s avec un fondu : `musique/V48_chanson_suno_v1_coupee.mp3` (3 min 07). Mots minutés : `musique/V48_chanson_v1_mots.json`.
- À vérifier par Alass : Whisper entend « chiute » au lieu de « cute » dans les refrains (Suno chante peut-être « kiute »).
- Maquette 1 : `maquette/V48_maquette1.mp4`, 63 plans (`maquette/shots48.py`) : 61 plans Muse à générer (≈ 247 crédits) + photo réelle + carte offre. Plan 1 = crâne à moitié vide vu de dessus ; plan 59 = même cadrage après. Produit ZALVYO visible : plans 34, 38, 44, 46, 49, 60, 62, 63.

## Version finale (30/12/2026)

- Vidéo : `V48_FINAL_quello_che_ho_imparato_a_seoul.mp4` (3 min 07, 1080×1920, ≈ 76 Mo). Sous-titres : `V48_FINAL_sous_titres.ass`. Montage : `maquette/build_final.py`.
- 61 plans Muse dans `clips/` (247 crédits, solde 1 035 → 788), job IDs dans `maquette/jobs.txt`.
- Retouches au montage : plan 1 gardé de 2,2 à 3,9 s (crâne à moitié vide bien visible) ; plan 43 coupé à 1,5 s (un autre visage apparaît ensuite) ; plan 59 gardé de 0 à 2 s (crâne couvert, même cadrage).
- Plans 62-63 : photo réelle de la barre avec zoom ; carte offre « 2 + 2 GRATIS / + 3 REGALI / Spedizione gratuita / 30 giorni soddisfatta o rimborsata / Link qui sotto ↓ ». « Storia di finzione » jusqu'à la carte offre.
- Risque Meta : l'avant/après (plans 1 et 59). Si la pub est refusée, garder le plan 1 et couper le plan 59.

## v2 · cohérence des cheveux (retour d'Alass, 30/12/2026)

Alass : les cheveux changent d'un plan à l'autre ; elle doit garder le même crâne clairsemé que dans le plan 1 jusqu'à l'utilisation du produit, puis avoir des cheveux plus denses.
- Plans 7 à 10 (retour en Italie, 0:15-0:25) refaits sans montrer ses cheveux : valise dans l'allée, famille étonnée vue par ses yeux, tante qui demande, mains qui massent un cuir chevelu couvert de mousse.
- Plan 3 refait : une seule queue de cheval fine (au lieu de deux couettes).
- Plans 1, 25, 48 gardés (même crâne clairsemé, validé par Alass). Anciens clips dans `clips/v1_remplaces/`.
