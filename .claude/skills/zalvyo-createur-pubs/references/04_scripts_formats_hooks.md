# 04. Écrire un script qui vend : structures, formats, hooks

Sources : `marketing/formation-copywriting-marketing.md` (RMBC, PAS), fichiers 18, 20, 21, 22.

## 1. Les règles d'un bon script vidéo

1. **0-3 s : le hook.** Une image qui arrête le pouce + une phrase écran courte (5-8 mots) + la première phrase dite. Les trois disent la même chose.
2. **Une idée par plan**, un plan toutes les 1,5 à 3 s. Rien de statique plus de 3 s.
3. **Une pub = un avatar + un angle + une promesse autorisée.**
4. Phrases parlées courtes : 6 à 12 mots. **Environ 2,5 mots par seconde** en italien à vitesse naturelle : une pub de 30 s ≈ 70-80 mots de voix off.
5. Le produit apparaît **avant 8 s** en TOFU, **avant 3 s** en BOFU.
6. L'offre s'affiche en **bandeau permanent** (« 2+2 GRATIS + 3 REGALI ») dès que le produit apparaît en MOFU et BOFU.
7. **Sous-titres italiens** sur toute la vidéo (85 % regardent sans le son).
8. Fin : **CTA clair** (« Ordina qui sotto 👇 ») + carton final bleu marine avec l'offre et « Soddisfatta o rimborsata 30 giorni ».
9. Format **9:16**, 1080×1920, zone de sécurité : rien d'important dans les 250 px du haut et les 400 px du bas (interface Reels).

## 2. Les structures de base

**PAS (Problème, Agitation, Solution)**, pour TOFU / MOFU :
Hook douleur → ce qu'elle a déjà essayé → pourquoi ça n'a pas suffi (mécanisme) → le rituel de 60 s → ce qu'elle reçoit → garantie → CTA.

**RMBC** (Research, Mechanism, Brief, Copy) : avant d'écrire, tu as la recherche (avatar, mots), le mécanisme (nettoyer la racine d'abord), le brief (avatar, angle, conscience, format). Seulement ensuite tu écris.

**Structure BOFU courte (15 s)** : offre dans le hook → ce qu'il y a dans le colis → 60 s de rituel → garantie → CTA.

**Structure confiance (anti-clones)** : « Le vedi ovunque » → ce qui manque chez eux (nom, ingrédients, réponse) → ce qu'on fait nous (preuve visuelle : nom gravé, colis, site) → offre → CTA.

## 3. Les hooks

### Types de hooks qui marchent en e-com
| Type | Exemple Zalvyo (EF, à tester) |
|---|---|
| Ordre / stop | « Prima di comprare una barretta coreana, fermati un attimo. 🛑 » |
| Scène de douleur | « Ogni mattina la stessa spazzola. » |
| Contre-intuitif | « Fa poca schiuma. Ed è proprio questo il punto. » |
| Mécanisme | « Nessun siero funziona su una cute ostruita. » |
| Confession | « Ho buttato centinaia di euro in fiale. » |
| Provocation | « Siamo nel 2026 e… » |
| Curiosité | « Le nonne coreane non avevano 10 prodotti in bagno. Avevano un gesto. » |
| POV | « POV: hai smesso di nascondere la riga. » |
| Déballage | « Guarda cosa c'è nel pacco. » |
| Objet qui parle | Le vieux flacon : « Mi ha sostituito con… una barretta?! » |

Interdits dans un hook : toute question sur la santé ou l'âge (« Perdi i capelli? », « Hai più di 50 anni? »), toute promesse de repousse.

### Toujours livrer 3 hooks
Pour chaque script : **3 hooks alternatifs** (texte écran + première phrase + idée d'image), de 3 types différents. Les 3 premières secondes sont ce qu'on teste le plus sur Meta.

## 4. Bibliothèque de formats (ce qui marche en e-com en ce moment)

| Format | Description | Production | Funnel |
|---|---|---|---|
| **UGC face caméra** | Une femme parle au téléphone, cadrage selfie, lumière naturelle | Vraie personne ou personnage IA + voix ElevenLabs + lip-sync | TOFU / MOFU |
| **Talking head « mi spiego »** | La presentatrice explique le mécanisme, des inserts produit | Personnage IA + vrais plans produit | MOFU |
| **Drama / scène jouée** | Mari, fille, coiffeuse, amie : mini-histoire avec chute | Personnages IA ou acteurs, voix ElevenLabs | TOFU |
| **POV** | Caméra subjective, texte écran fort, musique | Plans IA courts sans visage parlant | TOFU |
| **Objets qui parlent** | Vieux flacon, brosse, miroir qui parlent | Cartoon 3D ou objet animé, voix ElevenLabs | TOFU |
| **Créatures / cartoon** | Sebo, Calcare, Silicone qui étouffent la racine | Cartoon 3D cohérent | TOFU / MOFU |
| **Déballage / colis** | Mains qui ouvrent le vrai colis, montrent la barre gravée | **Vrais rushes d'Alass** de préférence | MOFU / BOFU |
| **Démo rituel 60 s** | Douche, barre sur les racines, massage, chrono à l'écran | Plans IA sans gros plan de la barre déformable, ou vrais rushes | MOFU / BOFU |
| **Comparaison** | Barre vs 5 flacons, Zalvyo vs clone anonyme | Images IA + vraie photo produit | MOFU |
| **Motion design / texte** | Textes animés, photos produit, offre | Montage seul, sans IA générative | BOFU / retargeting |
| **Chanson / micro-clip musical** | Chanson originale (Suno) chantée par des objets ou personnages stylisés, paroles qui portent l'angle | Paroles + style Suno, visuels cartoon Higgsfield. Méthode : `10_format_musical.md` | TOFU / MOFU |
| **Statique** | Image 1:1 ou 4:5, offre claire | Image IA + bloc produit, texte ajouté au montage | Tous |

Réutilise les scripts déjà écrits : fichiers 13, 18, 20, 21, 22.

## 5. La voix off ElevenLabs : comment l'écrire

- Texte en paragraphes simples, **sans timecodes ni indications** entre crochets (sauf balises de pause si la voix l'exige).
- Écris les chiffres en lettres quand ils doivent être lus : « sessanta secondi », « due più due gratis ».
- Une virgule = petite pause ; un point = pause ; « … » = pause plus longue.
- Lis le texte à voix haute dans ta tête : s'il y a un mot difficile à prononcer, remplace-le.
- Mesure : nombre de mots ÷ 2,5 ≈ durée en secondes. Vérifie que ça tient dans la durée de la vidéo d'origine.

## 6. Les textes Meta (étape 7)

- **Primary text** : 2 versions. A longue (PAS, 80-150 mots, emojis sobres, offre et garantie en fin), B courte (2-4 lignes).
- **Titres** (≤ 40 caractères) : 3 versions.
- **Description** : 1 ligne (offre).
- CTA : « Acquista ora » (SHOP_NOW).
- Organique Instagram : ton marque qui parle simplement, pas pub (voir fichier 21 et 22 §11).
- Nommage de la pub : voir `09_iteration_meta.md`.
