# 10. Règles ajoutées par Alass le 24/12/2026 (prioritaires sur les fichiers 01 à 09)

Source : skill `zalvyo-ads-producer` mise à jour, collée par Alass.

- **Répliquer = copier le sketch.** Même histoire, mêmes scènes, même ordre, mêmes durées, cadrages, actions, rythme. On change seulement produit, marque, langue, problème et éléments interdits. En cas de doute sur le sketch : demander.
- **Avant VALIDATION 1** : tableau plan par plan (capture de l'original, version Zalvyo, personnage).
- **3 validations** : 1. concept + script + storyboard + coût ; 2. images clés ; 3. vidéo montée.
- **Zalvyo ne vend plus de coloration.** Problème = chute, cheveux fins, raie visible, racines plates. On montre des cheveux tombés, jamais de promesse de repousse ou d'arrêt de la chute.
- **Aucun personnage aux cheveux blancs ou gris** sauf demande explicite. Couleurs : brun, châtain, blond foncé. Dans chaque prompt : couleur en toutes lettres + « NOT grey, NOT white » + negative « white hair, grey hair, silver hair ».
- Personas : Lucia 30-40, **Giulia 50-58 (priorité)**, Paola 40-50, Manuela 35-45, Elena 30-50, Marco 40-50. Images de référence d'Alass d'abord ; les demander si elles manquent.
- **Un seul nouvel essai** par génération ratée, puis arrêt et proposition à Alass.
- Budget de crédits du jour : le demander s'il n'est pas donné, ne jamais le dépasser.
- Exports 9:16 (1080×1920) et 4:5 (1080×1350). Musique à ~7 %.
- Vert interdit dans le graphisme de la marque. Bleu #294869, bleu nuit #0E2347, bleu clair #EEF3FA, crème #F2F1EE, police Poppins.
- Jamais mentionner la Chine, le fournisseur ou le transporteur.

À confirmer par Alass : marché principal (Italie dans ce texte, Suisse dans CLAUDE.md) ; contenu des 3 cadeaux (e-book, brosse, filet ici ; Balsamo, Guida, livraison dans le fichier 20).

## Montage : corrections d'Alass (24/12/2026, prioritaires)
- **Aucun sous-titre** : Alass les fait lui-même. Livrer les vidéos sans texte de dialogue à l'écran (remplace la règle des sous-titres sur 2 lignes).
- **Pas de gros fond ni de bandeau bleu** sur les montages, y compris les montages d'écoute.
- **Couper les vides** : enlever les pauses entre les répliques et à l'intérieur des voix. **À faire d'office dans CHAQUE vidéo, avant de la montrer** (redemandé par Alass le 25/12/2026) : pauses réduites à environ 0,1 s entre les phrases et 0,07 s dans une phrase, aucun vide au-dessus de 0,2 s, sans couper à l'intérieur d'un mot. Ensuite, recaler images et sous-titres, puis vérifier les mots par transcription. Outils : `productions/V25_donna-45-anni/outils/sil.py` (mesure) et `lot7_video.py` (coupe et calage).
