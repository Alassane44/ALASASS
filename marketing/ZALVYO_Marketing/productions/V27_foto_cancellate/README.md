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

## v3 (31/12/2026) : une seule voix off
- Retour d'Alass sur la v2 : les lèvres ne correspondent pas et la voix reste robotique → « fais une voix off ».
- Une seule narratrice (Chiara raconte l'histoire au passé) : `voix/V27_voix_off_rossana.mp3` (ElevenLabs v4, voix Rossana, 120 s). Plus de dialogue face caméra à synchroniser.
- Montage : `maquette/build27_vo.py` (plans recalés sur la narration, minutage Whisper dans `voix/voix_off_mots_whisper.json`). Vidéo 121,9 s, 61 plans.
- Prises de dialogue v2 gardées dans `voix/v2_dialogues_v4/`.
