# V23 v2 : plans de Paola refaits avec les fiches v2 (problème discret, coiffure fixe)
PB_ID="829c3264-d9ce-44d5-a166-710bdd5ce3a2"; PA_ID="bc91d20a-36f2-4693-b811-6e04b1715c86"
G="a9db1df2-f7df-4d07-a895-35f4a4576a6b"; B="03408622-7409-4a04-8e56-f78091502674"
PB="Paola exactly as in the reference sheet (55, kind round face, brown eyes, burgundy cardigan over a cream blouse, small gold earrings, dark brown shoulder-length hair worn loose with a center parting, fine and a little flat, the parting only slightly wide, NOT bald, same haircut in every shot)"
PBW="Paola exactly as in the reference sheet (55, kind round face, brown eyes, same dark brown shoulder-length haircut with a center parting, now wet, NOT bald)"
PA="Paola exactly as in the reference sheet (55, kind round face, brown eyes, burgundy cardigan over a cream blouse, small gold earrings, the same dark brown shoulder-length haircut worn loose with a center parting, with soft natural volume at the roots, shiny)"
GI="Giulia (45, Italian hairdresser, thick black hair in a high bun, green eyes, black apron over a white t-shirt)"
SIS="her sister (52, Italian, long thick wavy chestnut hair, mint green sweater)"
BAR="the green triangular soap bar of the product reference, with the name ZALVYO engraved on it"
R={
1:([PB_ID,G],"Bright hair salon, medium close-up from slightly above: %s sits in the salon chair, %s gently combs her hair along the center parting under the lamp; the parting looks just a little wide. Paola looks at the mirror, a bit worried. Slow push-in."%(PB,GI)),
2:([PB_ID,G],"Close-up in the salon: the fingers of %s lift a few fine strands of %s near the parting, the hair looks a little thin and flat. Slow pan."%(GI,PB)),
6:([PB_ID,G],"%s walks into the warm hair salon taking off her coat; %s greets her with a hug. Medium shot, tracking."%(PB,GI)),
7:([PB_ID,G],"At the salon mirror, %s combs the hair of %s and notices the parting is a bit wider; Paola lowers her eyes. Over-the-shoulder shot."%(GI,PB)),
8:([PB_ID],"Sunny Italian street outside the salon: %s stops at a shop window, looks at her reflection and smooths her loose hair over the parting with her fingers, a little self-conscious. Tracking shot."%PB),
9:([PB_ID],"Home bathroom: %s stands in front of a shelf crowded with bottles, ampoules and jars with blank labels, tired. Camera slides along the shelf."%PB),
10:([PB_ID],"Bathroom mirror: %s applies drops from a small glass ampoule along her parting, hopeful. Medium close-up, slow push-in."%PB),
11:([PB_ID],"%s pours an expensive shampoo with a blank label into her palm, then looks at the bottle with doubt. Medium close-up."%PB),
12:([PB_ID],"%s sighs and pushes away the crowded row of bottles on the bathroom shelf, giving up. Camera pulls back."%PB),
13:([PB_ID,G],"In the salon chair, %s looks at her reflection; %s stands behind her with a comb. Mirror shot, slow push-in."%(PB,GI)),
14:([PB_ID,G],"%s turns toward %s and asks a question with a sad face, mouth moving; Giulia, scissors in hand, looks surprised. Close two-shot."%(PB,GI)),
15:([PB_ID],"Seoul street at dusk with Korean shop signs (no readable brands): %s arrives with a suitcase and is hugged by %s. Tracking shot."%(PB,SIS)),
16:([PB_ID,B],"Seoul apartment bathroom: %s places %s in the hands of %s, the name ZALVYO facing the camera. Close-up on the hands, then Paola's curious face."%(SIS,BAR,PB)),
25:([PB_ID],"Seoul bathroom, warm light: %s shows %s how to massage the scalp with fingertips in small circles. Medium shot."%(SIS,PB)),
27:([PBW,B],"Shower, shoulders up: %s glides %s over her wet roots, white foam, steam, the name ZALVYO visible. Close-up."%(PBW,BAR)),
28:([PB_ID],"Shower, shoulders up: %s massages her foamy scalp with her fingertips, eyes closed, relaxed, a small hourglass on the shelf. Slow orbit."%PBW),
29:([PB_ID],"Shower: %s rinses her hair under the water and smiles. Slow tilt."%PBW),
17:([PA_ID,G],"Back in the Italian salon, %s sits down in the salon chair smiling; %s walks up behind her with a comb. Medium shot, slow dolly."%(PA,GI)),
18:([PA_ID,G],"Close-up: the hands of %s run through the hair of %s, lifting it, the hair falls back soft and full. Slow push-in."%(GI,PA)),
20:([PA_ID,G],"%s happily explains something to %s in the salon mirror, smiling and gesturing, mouth moving. Two-shot."%(PA,GI)),
30:([PA_ID],"Bathroom mirror, weeks later: %s touches her roots, they feel light and fresh, she smiles. Medium close-up."%PA),
31:([PA_ID],"%s with a towel around her shoulders, freshly dried hair, breathes deeply, happy. Slow push-in."%PA),
32:([PA_ID],"Sunny Italian café terrace, face visible: %s laughs with a friend, her loose hair moving in the breeze; the friend compliments her hair. Camera circles."%PA),
33:([PA_ID],"Close-up: %s laughs carefree in golden light, hair loose. Slow push-in."%PA),
}
