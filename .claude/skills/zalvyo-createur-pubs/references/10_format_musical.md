# 10. Format créa musicale (pub chanson / micro-clip musical)

Source : méthode envoyée par Alass le 27/12/2026, gardée mot pour mot dans `sources/skill_script_musicale_original.txt`. Ce fichier l'applique à ZALVYO.
Le format : une pub courte qui se joue comme un mini-clip musical. Objets animés, personnages façon Pixar ou stylisés, l'histoire du produit racontée par une **chanson originale**. On écrit des paroles prêtes pour **Suno** + la direction visuelle.

À utiliser dès qu'Alass demande une pub en chanson, une musique, un jingle, un « format musical », Suno, ou un clip avec des objets qui chantent.

---

## 1. Le déroulé : 4 étapes, on attend la réponse d'Alass à chaque étape

### Étape 1 · Les données
La recherche existe déjà : fichiers 01 à 03 de ce dossier, puis `marketing/ZALVYO_Marketing/` (02, 03, 06, 17). Tu ne redemandes pas le site ni la recherche.
- Confirme en une phrase : ZALVYO, la barre de soin du cuir chevelu, cliente suisse italophone puis italienne.
- Note 2-3 éléments qui vont nourrir la chanson : avatar ciblé, douleur principale, ton de la marque, geste de 60 s.
Si Alass travaille pour **une autre marque**, applique la règle d'origine : recherche ou site web obligatoire, sinon tu t'arrêtes et tu redemandes.

### Étape 2 · Style et durée
Demande :
- « Quel style de musique ? Choisis un ou deux genres, ou dis "aide-moi" et je te propose selon la cliente. »
- « Quelle durée : 15 s, 30 s ou 60 s ? »

Si Alass dit « aide-moi » : propose 2-3 genres avec une raison d'une ligne chacun. Pour ZALVYO (tous **H**, à tester) :

| Cliente | Genres proposés | Pourquoi |
|---|---|---|
| AV-CH1 Ticinese 45-65 / AV-01 over 50 | pop italiana soft, cantautorato acoustique, ballade années 80-90 | Ce qu'elle a écouté jeune ; ton sobre, pas « urlato » |
| AV-02 « ha già provato tutto » 35-55 | indie pop, pop acoustique, soft R&B | Intime, confession, pas de hype |
| AV-03 cute grassa 30-45 / AV-05 mamma | pop moderne, indie pop, électro-pop léger | Rythme, énergie du matin |
| Beauté / skincare en général | pop, R&B, indie pop | Table d'origine |

Table d'origine complète (autres marchés et autres marques) : `sources/skill_script_musicale_original.txt`. Si la cible ne correspond pas exactement, prends la plus proche et explique pourquoi.

### Étape 3 · Angle et niveau de conscience
Propose **une** recommandation, présentée ainsi :

> ANGOLO CONSIGLIATO : « [angle dans les mots de la cliente] »
> NIVEAU DE CONSCIENCE : [niveau] : [une phrase qui explique pourquoi]

L'angle = le résultat ou la transformation qu'elle veut, pas une caractéristique ni la marque qui se vante. Formats d'angle :
- « Arrête [la douleur] » → « La riga che non nascondi più »
- « [État désiré] sans [objection] » → « Una routine vera, senza diventare un secondo lavoro »
- « [Produit] fait ce que [alternative] ne fait pas » → « Lava la cute, non solo le lunghezze »
Angles validés : `03_angles_objections_funnel.md` §3. Puis : « On part là-dessus, ou tu veux autre chose ? »

### Étape 4 · 2 ou 3 scripts de chanson
2-3 options **vraiment différentes** : point de vue (la barre / la cliente / un narrateur), humeur (joyeuse, émotive, ludique, intime) ou accroche de structure. Format exact pour chaque option :

```
═══════════════════════════════════════
OPZIONE [N] : « [phrase d'accroche / titre de la chanson] »
═══════════════════════════════════════

LE CONCEPT
[1-2 phrases : l'ambiance de la chanson + l'idée visuelle.]

PAROLES (à coller dans la case « Lyrics » de Suno), en italien
[Verse 1]
[pose l'angle / la douleur / l'accroche — lignes chantables, 4 à 8 syllabes]

[Chorus]
[le refrain qui reste en tête : court, percutant, il paie l'angle]

[Verse 2 — seulement à partir de 30 s]
[développe l'angle ou change de point de vue]

[Chorus]
[répétition ou légère variante]

[Bridge — seulement pour 60 s]
[rappel, retournement ou appel à l'action]

TRADUCTION FRANÇAISE
[...]

SUNO STYLE PROMPT (à coller dans la case « Style » de Suno, moins de 25 mots, en anglais)
[genre], [voix : female lead, male, duet, choir], [tempo : ex. 96 BPM], [humeur : warm / intimate / playful / uplifting], [production : modern polished / acoustic / lo-fi / vintage], Italian lyrics

IDÉE VISUELLE (le mini-clip)
[2-3 phrases : ce qu'on voit, en citant des moments précis des paroles.]
```

Après les options : « Tu veux que j'en affine une, que je fasse des variantes d'une option, ou que je renforce les paroles ? »

---

## 2. Règles des paroles (toutes les options)

1. **Accroche dans les 5 premières secondes**, quelle que soit la durée.
2. Les paroles portent **l'angle**, pas la marque. Ne pas répéter « Zalvyo » en boucle : raconter le résultat pour la cliente. Le nom au maximum une fois, de préférence à l'écran.
3. **Une vraie chanson, pas un jingle** : vrais couplets, vrai refrain, vraies rimes. Jamais « compra, compra ».
4. **Lignes courtes et chantables** : 4 à 8 syllabes pour un refrain pop. Compte les syllabes en italien (élisions comprises).
5. Vocabulaire et énergie **fidèles au genre et à la cliente**.
6. Refrain répété selon la durée : 15 s = accroche + un passage du refrain ; 30 s = couplet-refrain-couplet-refrain ; 60 s = chanson complète.
7. Style Suno court : genre, voix, BPM, humeur, production. Rien de plus.
8. Visuel **produisible** : objets animés, personnages stylisés, scènes simples façon Pixar. Pas de grands plans de cinéma.
9. Mots interdits dans le style et le visuel : « cinematic », « professional voiceover », « stunning », « breathtaking », mots creux.
10. Les 2-3 options sont **vraiment différentes**, jamais des quasi-doublons.

## 3. Règles ZALVYO en plus (priment sur tout le reste)

- Conformité complète : `08_conformite.md`. Dans une chanson aussi : pas de « ricrescita », « stop caduta », « follicoli », « anticaduta », pas de délai de résultat, pas de question sur la santé ou l'âge de la cliente.
- Offre chantée ou affichée seulement si elle est exacte : « due più due gratis », « trenta giorni per cambiare idea ». Pas de prix chanté (il change selon le marché) : le prix va à l'écran.
- **La barre ne chante pas avec une bouche** : elle ne reçoit jamais de visage (`02_avatars_personnages.md` §4). Ce sont d'autres objets ou personnages qui chantent (vieux flacon, brosse, miroir, gouttes de sébum ou de calcaire en cartoon, une femme stylisée), et la barre apparaît intacte, conforme au BLOC PRODUIT.
- Personnages cartoon : même style d'une vidéo à l'autre (bible des personnages).
- Version CH : mêmes paroles ; seul le texte à l'écran change (CHF, livraison).

## 4. Production (après validation des paroles)

1. **Musique** : Suno n'est pas connecté à Claude Code. Alass colle les paroles et le style dans Suno et renvoie le MP3. Autre option : la génération audio de Higgsfield (`generate_audio`, devis `estimate_audio_cost`) si elle fait de la musique chantée en italien, à vérifier avec `models_explore` avant de proposer. Droits : vérifier que l'offre Suno d'Alass autorise l'usage commercial.
2. **Contrôle de la chanson** : transcription pour vérifier les paroles (mots inventés, accent italien), durée.
3. **Visuels** : circuit habituel de `06_production_higgsfield.md` (devis, image clé validée, puis animation), plans calés sur les temps forts du refrain.
4. **Montage** : coupes sur le rythme, paroles en sous-titres karaoké, barre réelle au refrain, carton final avec l'offre.
5. Nommage : format `Musical` (ex. `ZLV_CH_V24_TOFU_Doccia_Musical_H1`).
