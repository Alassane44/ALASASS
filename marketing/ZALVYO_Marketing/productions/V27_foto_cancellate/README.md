# V27 « Le foto cancellate » (réplique Flova V05)

- Final : `V27_FINAL_le_foto_cancellate.mp4` (161,9 s, 9:16, 56 plans, ≈ 2,9 s par plan), sous-titres `V27_FINAL_sous_titres.ass`.
- Style : photo réaliste (choix d'Alass), 4 voix ElevenLabs (Chiara, Anna, Kim, Marco) + musique instrumentale générée (`musique/V27_musique_fond.mp3`).
- Ordre chronologique, pas de flash-forward ; Anna garde ses cheveux d'avant (queue basse, fins, jamais chauve) jusqu'à la douche avec la barre ; cheveux d'après seulement « des semaines plus tard ».
- Aucune mention « finzione / IA » à l'écran. Offre : 2 + 2 GRATIS, + 3 REGALI, spedizione gratuita, 30 giorni soddisfatta o rimborsata, « Link qui sotto ↓ ».
- Montage : `maquette/build27.py` (plans `maquette/shots27.py`, URLs `maquette/urls27.txt`). Plans Muse 2 dans `clips/`, fiches dans `images_cles/`, voix dans `voix/`.
- Crédits : ≈ 219 Higgsfield (solde 486 → 267), ≈ 857 ElevenLabs.

## v2 (31/12/2026) : voix naturelles
- Retour d'Alass : voix trop robotiques. L'original Flova a des voix ajoutées au montage (pas les voix du modèle vidéo : la bouche ne suit pas tous les mots).
- 24 répliques refaites avec ElevenLabs v4 et des indications de jeu (`prompt` dans `voix/lignes.json`), mêmes 4 voix. Anciennes prises dans `voix/v1_multilingual/`.
- Plans recalés proportionnellement à la nouvelle durée de chaque réplique ; voix +5,5 dB, écho léger (ambiance de pièce).
- Note : les plans Muse 2 ont leur propre piste son (voix en anglais, non utilisée).
