# Mode d'emploi : Claude Code, créateur de pubs ZALVYO

Claude Code lit automatiquement `CLAUDE.md` et la compétence (skill) **`zalvyo-createur-pubs`** rangée dans `.claude/skills/`. Il connaît la marque, le produit, l'offre, les avatars, les personnages, les angles, les règles et la méthode.

## Ce que tu lui envoies, et ce qu'il fait

| Tu envoies | Exemple de message | Il fait |
|---|---|---|
| Une vidéo gagnante (chez toi, un concurrent, une autre niche) | « Réplique cette vidéo pour Zalvyo, marché Suisse. » | Analyse plan par plan → concept → s'arrête pour ton OK |
| Une de tes pubs qui marche + ses chiffres | « VIDEO 30 marche : fais-moi 3 itérations. » | 3 variantes qui ne changent qu'une chose (le hook d'abord) |
| Une idée ou rien | « Trouve-moi un nouveau concept TOFU avec des objets qui parlent. » | Propose 3 concepts, tu choisis |
| Une image statique | « Refais cette statique avec notre barre. » | Analyse + prompt + texte, s'arrête avant de générer |
| Des résultats Meta | « Voici les chiffres de la semaine. » | Remplit le journal des pubs et écrit les leçons |

Tu peux taper `/zalvyo-createur-pubs` pour l'appeler directement.

## Les arrêts où il te demande ton OK

1. Le concept (angle, avatar, format, personnage).
2. Le script et la voix off en italien (avec la traduction).
3. Le devis : combien de crédits, sur quel outil.
4. La voix off (tu écoutes).
5. Les images clés (tu vérifies visages et produit).
6. Les vidéos et le montage final.
7. Les textes Meta. Il ne publie jamais : c'est toi qui publies.

En plus, Claude Code te demande une confirmation technique avant chaque génération ElevenLabs et avant toute modification Meta (`.claude/settings.json`). Les outils de génération Higgsfield (images, vidéos, entraînement de personnage, publication) sont aussi dans cette liste.

## Ce qu'il te faut lui donner une fois pour toutes

- [x] **Higgsfield connecté** à Claude Code (fait le 24/12/2026, plan Plus, 1 200 crédits).
- [ ] Les **personnages** : valider leurs visages une fois (Giulia, Silvia, Chiara, la presentatrice…), puis ils restent les mêmes.
- [ ] Les **voix** des personnages féminins (tu écoutes 2-3 voix et tu choisis).
- [ ] Les **prix CHF** des packs vérifiés au panier, et la **douane** en Suisse (qui paie ? d'où part le colis ?).
- [ ] La **Guida** : imprimée ou PDF ?
- [ ] L'**INCI** complet : pour pouvoir écrire « senza solfati », « senza siliconi ».
- [ ] Les **coûts par commande** : pour calculer le vrai CPA cible CH et IT.
- [ ] De **vrais rushes** de tes colis et de la barre en main : c'est la meilleure preuve, et ça évite que l'IA déforme le produit.

## Où se range le travail

- Chaque pub : `marketing/ZALVYO_Marketing/productions/<ID>_<nom>/` (analyse, script, voix, images, clips, vidéo finale IT et CH, textes Meta).
- `productions/JOURNAL_PUBS.md` : toutes les pubs, leurs résultats, les leçons.
- `productions/JOURNAL_CREDITS.md` : chaque crédit dépensé.
- `personnages/` : les fiches et les visages validés.
