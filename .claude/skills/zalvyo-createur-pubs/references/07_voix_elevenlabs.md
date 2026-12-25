# 07. Voix off avec ElevenLabs

## 1. Réglages

- Modèle : **eleven_multilingual_v2** (italien naturel). Si un modèle plus récent est proposé, demande à Alass avant d'en changer (la voix change).
- Voix déjà utilisée : **Mario**, `NUQ78gBjZyylNz5OmoCG` (voix masculine, vidéo 22, narrateur).
- Les voix des personnages féminins ne sont pas encore choisies. La première fois : `creative_list_voices` (ou `creative_design_voice` pour une voix sur mesure), tu proposes 2 ou 3 voix italiennes qui collent au personnage, Alass écoute un court extrait et choisit. Tu notes le `voice_id` dans `marketing/ZALVYO_Marketing/personnages/<nom>/fiche.md` et tu le réutilises **toujours**.
- Ne prends jamais un voice_id de mémoire : seulement depuis `creative_list_voices`, une fiche personnage ou Alass.
- Ne clone jamais la voix d'une vraie personne sans son accord écrit, et jamais celle d'un concurrent ou d'une célébrité.

## 2. Coût et discipline

- La voix est la génération la moins chère, mais elle n'est lancée qu'**après validation du script**.
- **Une prise** (`generations_count: 1`). Une deuxième seulement si Alass veut comparer deux rythmes (ex. vidéo 22 : « prise 1 rapide »).
- Ne relance jamais le même appel pour « réessayer » : ça facture une deuxième fois.
- Vérifie les crédits restants (`account_get_usage`) avant et après, et note la dépense dans `marketing/ZALVYO_Marketing/productions/JOURNAL_CREDITS.md`.

## 3. Avant de générer

1. Le texte est le texte validé, mot pour mot.
2. Chiffres et sigles écrits comme ils doivent être prononcés (« due più due gratis », « sessanta secondi », « Zalvyo » : la prononciation officielle est à confirmer avec Alass ; si la voix la prononce mal, corrige l'orthographe dans le texte audio seulement, jamais dans les sous-titres).
3. Durée estimée = mots ÷ 2,5. Elle doit tenir dans la vidéo.
4. Version CH : même voix, seulement les phrases qui changent (prix, livraison, Tessin).

## 4. Après la génération

- Mesure la durée réelle (`ffprobe`).
- Coupe les pauses avant tout montage (règle dans `10_regles_alass_24_12.md`).
- Transcris l'audio pour vérifier qu'aucun mot n'est sauté ou mal prononcé (`creative_transcribe_audio`).
- Envoie le MP3 à Alass. Il valide avant les images.
- Range-le dans `productions/<ID>/voix/voix_<IT|CH>_<personnage>_prise1.mp3`.

## 5. Lip-sync (personnage qui parle)

- L'audio validé + l'image clé validée du personnage → modèle de lip-sync / avatar parlant (Higgsfield, ou ElevenLabs creative avec un modèle d'avatar si Alass le préfère).
- Phrases de 5 à 10 s par clip, pour limiter les dérives du visage.
- Contrôle : lèvres synchronisées, visage stable, aucune dent ou œil bizarre (`06_production_higgsfield.md` §5).
