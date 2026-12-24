# 05. Répliquer une pub gagnante pour Zalvyo

Principe d'Alass : **si une pub marche ailleurs, il n'y a pas de raison qu'elle ne marche pas chez nous.** On reproduit ce qui la fait marcher, avec notre produit, notre offre, nos avatars et nos mots.

Exemples déjà faits : fichier 18 (Yoracare, Polar, Resilia), 19 (statiques recréées), 20 (dramas D1-D8), 22 (Resilia « entrepôt »).

## 1. Ce qu'on garde, ce qu'on change

| On garde (la mécanique) | On change toujours |
|---|---|
| La structure et l'ordre des plans | Le produit → la barre ZALVYO exacte (bloc produit) |
| Le rythme, la durée, le nombre de plans | Le nom de marque, le logo, les couleurs → Zalvyo |
| Le type de plan (selfie, POV, gros plan, scène jouée, texte écran) | L'offre → 2+2 gratis + 3 regali, spedizione gratuita, 30 giorni |
| Le **type de personne** (âge, style, décor, énergie) : un homme dans un entrepôt reste un homme dans un entrepôt | Les phrases → réécrites en italien avec les mots de nos clientes |
| La mécanique du hook (stop, confession, contre-intuitif…) | Leurs chiffres, avis, notes, avant/après → supprimés |
| L'angle et le type de preuve | Leurs promesses interdites → remplacées par un bénéfice autorisé (une ligne d'explication) |
| Le style de montage, la musique (type), les sous-titres | Leurs fausses urgences → supprimées |

**Leçon de la vidéo 22 (décembre 2026)** : Alass voulait la **même** vidéo que le concurrent (une personne dans un entrepôt qui parle face caméra). Une version en motion design avec des photos a été refusée : « ce que tu n'as pas fait, c'est refaire la vidéo ». Quand Alass demande de répliquer, tu reproduis **le même dispositif visuel** (même type de personne, même lieu, même cadrage, même action). Si ce n'est pas possible honnêtement ou sans risque (voir §3), tu le dis **avant** de produire et tu proposes l'option la plus proche. Tu ne livres jamais un autre format sans l'avoir annoncé.

## 2. La méthode, étape par étape

**Étape 1. Regarder la vidéo pour de vrai.**
- Extrais les images clés : `ffmpeg -i video.mp4 -vf "fps=2,scale=360:-1" frames/f_%03d.png` puis regarde-les.
- Transcris l'audio (ElevenLabs `creative_transcribe_audio`, ou Whisper si disponible). Note les mots exacts et les temps.
- Note la durée totale et la durée de chaque plan (`ffprobe`, détection de coupes : `ffmpeg -i video.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null -`).

**Étape 2. La fiche** (`templates/fiche_analyse.md`) : marque, format, durée, avatar visé, angle, niveau de conscience, étape du funnel, offre, preuves.

**Étape 3. Le découpage plan par plan** : temps, ce qu'on voit, texte écran, voix, rôle du plan (hook, problème, agitation, mécanisme, preuve, offre, CTA).

**Étape 4. Pourquoi elle marche** (3 à 5 points) : déclencheur du hook, émotion, preuve, objection levée, offre.

**Étape 5. La version Zalvyo** : même tableau, plan par plan, avec ce qu'on montre, le texte écran IT, la voix off IT, et comment on le produit (vrai rush, image IA, vidéo IA, cartoon, motion design). Puis 3 hooks alternatifs.

**Étape 6. Ce qui change par rapport à l'original et pourquoi** : liste courte (une ligne par changement).

**Arrêt : Alass valide avant tout devis.**

## 3. Quand la réplique exacte pose un problème

| Situation dans l'original | Ce que tu fais |
|---|---|
| Un employé ou fondateur qui dit « je prépare vos colis » | Avec une personne IA, c'est un faux témoignage : propose (a) Alass ou un vrai employé filmé, (b) le même dispositif avec une présentatrice IA qui **ne prétend pas** être employée (« Ecco cosa c'è nel pacco »), déclarée « Info IA ». Annonce le choix avant de produire. |
| Une cliente qui raconte ses résultats (« après 4 semaines… ») | Avec une IA ou une actrice : scène jouée sans résultat chiffré ni promesse, ou vrai témoignage d'une vraie cliente avec accord écrit |
| Un avant/après | Seulement avec une vraie cliente, accord écrit, durée vraie ; sinon on le remplace par une autre preuve (rituel, colis, nom gravé) |
| Un médecin, dermatologue, pharmacien | Jamais inventé. On remplace par la presentatrice sans titre, ou on supprime |
| Une promesse « fa ricrescere », « stop caduta » | Remplacée par « capelli che appaiono più pieni », « radici più leggere », « cute più pulita » |
| Une fausse urgence, un faux prix barré | Supprimés, remplacés par l'offre vraie |
| Le produit manipulé en gros plan par une main IA | Risque fort de déformation : on prévoit un vrai rush ou une incrustation de la vraie photo (voir `06_production_higgsfield.md`) |

## 4. Itérer une gagnante Zalvyo
Voir `09_iteration_meta.md` : une seule variable change à la fois, on garde ce qui a gagné.
