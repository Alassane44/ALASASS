# Les questions à poser (étape 4)

Toujours : numérotées dans le chat, les options en liste, **ma recommandation en premier**.
Par défaut : **on garde tout comme l'original** (âge, origine, look, décor, script, sous-titres, gros mots), sauf
le visage (légèrement autre) et la couleur du vêtement. Les questions avatar/décor/script ci-dessous ne servent que s'il veut
changer quelque chose. Ne poser que celles qui servent pour CETTE pub (pas d'animation détectée → pas de question sur les animations).
Ses réponses vont dans `choix.json` (mêmes clés que ci-dessous).

| Clé | Question | Options (la 1re = ma reco par défaut, à adapter) |
|---|---|---|
| `langue` (1re question, toujours) | Dans quelle langue on refait la vidéo ? | français · anglais · autre |
| `avatar.sexe` | Homme ou femme ? | le même que l'original · l'inverse |
| `avatar.age` | Quelle tranche d'âge ? | la même · 20-30 · 30-45 · 45-60 · 60+ |
| `avatar.origine` | Quelle origine ? | la même · européenne · nord-africaine · africaine · asiatique · latine · au choix |
| `avatar.look` | Quel style ? | comme l'original (tenue, coiffure, maquillage) · plus simple · plus soigné · décris-le |
| `produit.source` | « Voici la boutique … et les produits de la vidéo … (liens). Tu veux : » | a. le produit du concurrent avec **ta marque** dessus · b. le produit du concurrent tel quel · c. **ton produit** : tu m'envoies des photos → packshots fond blanc d'abord · d. ton produit avec tes photos actuelles |
| `marque` (si a.) | Le nom de ta marque ? Ton logo ? | — (montrer la liste des plans où la marque du concurrent se voit) |
| `avatar.choix` | Lequel des 3 avatars ? | 1 · 2 · 3 · refaire |
| `vetement` | Quelle couleur pour le vêtement ? (seul changement de look, contre le DMCA) | noir · blanc · autre |
| `produit.tenue` | Comment il le tient ? | comme l'original · étiquette face caméra en permanence |
| `decor` | Quel décor ? | le même type (cuisine, voiture…) · un autre : lequel ? |
| `script` | Le texte ? | adapté à ton produit (même structure, mêmes moments forts) · traduit mot à mot · on l'écrit ensemble |
| `duree` | Quelle durée ? | 30 s (accroche + l'essentiel) · comme l'original · 15 s |
| `animations` | Les animations détectées (3D, schémas) ? | les refaire · les remplacer par un plan produit · les enlever |
| `textes` | Les textes à l'écran (titres, notes, prix) ? | les refaire en français · les enlever |
| `sous_titres` | Sous-titres ? | oui, même style que l'original · oui, style simple blanc · non |
| `musique` | Musique ? | comme l'original (même ambiance) · aucune |
| `outil` | Avec quoi on génère ? | le moins cher plan par plan · tout Kie.ai · tout Higgsfield |
| `methode_voix` | Pour les plans parlés ? | propre : une seule voix + lèvres recalées · rapide : Veo 3.1 (la voix varie) |
| `qualite` | Qualité ? | 720p (suffit pour une pub) · 1080p |

Quand un **produit** est détecté : demander s'il en a une photo, sinon proposer un produit proche décrit en une phrase.
Quand une **personne célèbre / un faux médecin / une promesse santé** est détecté : le dire, et proposer de l'enlever.
