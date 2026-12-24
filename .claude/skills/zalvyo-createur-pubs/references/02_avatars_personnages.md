# 02. Avatars (à qui on parle) et bible des personnages (qui apparaît à l'écran)

Sources : fichiers 03 (avatars), 06 (Suisse, vraies commandes), 17 (Reddit), 02 (VOC) de `marketing/ZALVYO_Marketing/`.

**Avatar** = la cliente à qui la pub parle. **Personnage** = la personne, l'objet ou la créature qu'on voit à l'écran.
Une pub = **un avatar + un angle**. Le personnage est choisi pour que l'avatar se reconnaisse.

---

## 1. Le marché

| Marché | Poids | Ce qui change |
|---|---|---|
| **Suisse italophone** (principal) | 77 % des commandes barre (V) | Prix en CHF, livraison et douane claires, ton sobre, pas de « urlato » italien. 2/3 au Tessin, 1/3 italophones à Zurich, Berne, Argovie, Neuchâtel… |
| **Italie** (secondaire) | ~16 % (V) | Prix en €, plus méfiante face aux clones, s'arrête souvent à 2 barres. |

Chaque pub existe en **version IT** et en **version CH**, qui ne diffèrent que par quelques mots (prix, monnaie, phrase de livraison, mention du Tessin quand c'est utile).

## 2. Les avatars prioritaires

| ID | Qui | Douleur visible | Croyance | Désir | Conscience | Funnel |
|---|---|---|---|---|---|---|
| **AV-02** « Ha già provato tutto » (priorité 1) | 35-55 ans. Déjà acheté fioles, biotine, huile de romarin, shampoings de pharmacie | Brosse et douche « toujours pareilles » après un mois | « Rien ne marche », « encore une arnaque » | Arrêter de gaspiller, une routine dont elle est sûre | Solution → Product aware (elle a vu les clones) | MOFU / BOFU |
| **AV-01** « Silvia, over 50 » (priorité 2) | 50-65 ans | Raie plus large, cuir chevelu visible à contre-jour, le vent, queue plus fine | « C'est l'âge, rien à faire » | Se recoiffer comme avant, ne plus penser au vent | Problem aware | TOFU / MOFU |
| **AV-03** « Cute che si sporca in fretta » (priorité 3) | 30-45 ans, cheveux fins | Racines lourdes dès le lendemain, lavage chaque jour | « Plus je lave, pire c'est » | Racines légères plus longtemps, cheveux qui paraissent plus pleins | Problem aware | TOFU |
| AV-05 « Mamma » (test secondaire) | 28-40 ans | Plus de temps pour soi | — | « Un momento per te, 60 secondi sotto la doccia » | Problem aware | TOFU, **sans promesse sur la chute** |
| AV-04 « Periodo di stress / stagione » | Tous âges | Automne, printemps | — | — | Problem aware | TOFU saisonnier |

### La couche suisse (fichier 06)
- **AV-CH1 Ticinese, 45-65 ans** (67 % des ventes CH) : fait ses courses à Migros, Coop, Manor, pharmacie. Habituée aux prix suisses. Trouve les pubs italiennes « trop urlate ».
- **AV-CH2 Italo-svizzera hors Tessin** (~30 %) : garde l'italien pour l'intime. Une marque qui lui parle dans **sa** langue la touche plus fort.
- AV-CH3 germanophone (~8 %) : hors cible des vidéos italiennes.
- Peurs probables (H) : douane et frais cachés, prix en euros, délai de livraison, exagération.

### Interdits sur les avatars
- Ne jamais nommer la condition de la personne dans la pub (« Sei in menopausa? », « Hai la tiroide? », « Perdi i capelli? »). On montre une scène ou on parle à la première personne.
- Federica (SOPK), Marta (perte de poids), Anna (ferritine, thyroïde) du fichier `recherche-avatars-perte-cheveux-femmes.md` : conditions de santé, **non prioritaires et risquées sur Meta**.

## 3. Les mots des clientes (banque de mots, fichier 17 §6)

| Thème | En italien (à tester) |
|---|---|
| Où ça se voit | la riga, la sommità, la nuca nello specchio, le foto |
| Quand | nella doccia, sulla spazzola, sul cuscino, ogni giorno |
| Émotion | preoccupata, confusa, a disagio, « mi sento vecchia » |
| Se cacher | cappello, foulard, la coda per nascondere la riga |
| Patience | costanza, ogni giorno, con il tempo |
| Honnêteté | « nessun miracolo, un rituale onesto » |
| Désir | come prima, più piena alla radice, la riga che non nascondo più |

Ces phrases sont des **inspirations de ton**. Elles ne deviennent jamais un « avis client ».

---

## 4. Bible des personnages

Pourquoi : pour qu'une même actrice IA garde **le même visage** d'une vidéo à l'autre, et que la marque ait des visages récurrents. Chaque personnage a un dossier dans `marketing/ZALVYO_Marketing/personnages/<nom>/` avec :
- `fiche.md` : âge, look, vêtements, décor, voix ElevenLabs (voice_id), avatar ciblé, ce qu'elle a le droit de dire ;
- `ref_face.png`, `ref_buste.png`, `ref_profil.png` : les images de référence **validées par Alass** ;
- l'identifiant du personnage verrouillé dans Higgsfield (Soul ID ou équivalent) quand il existe.

**Règle d'or : un personnage sans images de référence validées n'est jamais utilisé en vidéo.** Tu crées d'abord ses 3 images de référence (devis + OK d'Alass), Alass valide, puis tu les réutilises **toujours**.

### Personnages proposés (statut : À CRÉER, rien n'est encore validé)

| Nom | Type | Pour quel avatar | Rôle à l'écran | Ce qu'elle ne dit jamais |
|---|---|---|---|---|
| **Giulia**, 52 ans, Ticinese | Femme réaliste (IA ou vraie) | AV-CH1, AV-02 | Raconte sa routine, montre le rituel sous la douche, déballe le colis | « Mes cheveux ont repoussé », « en 3 semaines » |
| **Silvia**, 60 ans | Femme réaliste | AV-01 | Scène du miroir, du vent, de la raie | Son âge ou sa ménopause comme question à la spectatrice |
| **Chiara**, 36 ans | Femme réaliste, dynamique | AV-03, AV-05 | Racines grasses, routine rapide, « 60 secondi » | — |
| **La presentatrice**, 40 ans | Femme réaliste, ton calme | Tous | Explique le rituel et l'offre face caméra (format « mi spiego ») | Un titre de professionnelle (dermatologue, pharmacienne) qu'elle n'a pas |
| **Il Sebo, Il Calcare, Il Silicone** | Personnages cartoon 3D (petites gouttes ou boules avec un visage) | TOFU, AV-03 | Les « méchants » qui étouffent la racine ; la barre les nettoie | « Je cause la chute », « j'abîme les follicules » |
| **Il vecchio flacone** | Objet qui parle (flacone di shampoo générique, sans marque) | AV-02 | Se plaint qu'on le remplace par une barre (humour) | Le nom d'une vraie marque |
| **La spazzola** | Objet qui parle (brosse) | AV-01, AV-02 | Raconte ce qu'elle voit chaque matin (empathie) | — |

### Règles pour les objets et créatures qui parlent
- **La barre ZALVYO ne reçoit jamais de visage, de bouche ou de bras.** Elle reste identique à la photo de référence. Si elle doit « parler », c'est une voix off pendant qu'on la voit, intacte.
- Les « bactéries » ou microbes qui parlent sont permis comme **personnages de dessin animé**, mais on ne promet jamais que la barre « tue les bactéries », « élimine les champignons » ou « soigne les pellicules » : ce sont des allégations biocides ou médicales. On parle de **résidus, sébum, calcaire, produits accumulés** qu'on nettoie.
- Style cartoon cohérent d'une vidéo à l'autre : même rendu 3D, mêmes couleurs, même voix pour le même personnage.

### Personnes réelles
- Une vraie cliente ou un proche d'Alass peut jouer une scène. Pour un **témoignage**, il faut une vraie cliente, qui a vraiment utilisé la barre, avec son accord écrit (voir `08_conformite.md`).
- Alass peut filmer ses vrais colis : c'est la meilleure preuve de confiance. Les vrais rushes passent toujours avant l'IA pour le produit et le colis.
