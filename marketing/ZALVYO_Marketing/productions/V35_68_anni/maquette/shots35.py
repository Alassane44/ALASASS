# V35 : plans Muse 2. (id, durée, refs images, réplique parlée ou None, prompt)
import json, math
R='ce0b5c90-d555-4887-bdd5-8db66936c34d'; RA='f5f3094f-e081-45eb-b996-535969fbc9d5'; G='ab4c44be-558a-4eaf-a35a-279b0ec8aee9'
C='d854abe6-7395-4eed-971a-162533bfd915'; Y='612fc3a4-8b04-49ee-98ed-749e9bbf391a'; P='03408622-7409-4a04-8e56-f78091502674'
A = json.load(open('audio_ids35.json')); LG = {l['id']: l for l in json.load(open('../voix/lignes.json'))}
S = "Photorealistic cinematic live-action film shot, natural light, shallow depth of field, realistic skin and hair, subtle handheld camera, vertical 9:16, no text, no subtitles, no logos, no brand names. "
STORE = "A bright upscale perfume and beauty store with white and gold shelves of generic unbranded bottles. "
GAL = "A bright shopping gallery with a glass roof, plants and a wooden bench. "
RB = "Rita (55, the woman from the reference, same face) has fine, flat light brown hair tied in a low loose ponytail, the parting slightly wide, NOT bald, navy wool coat, cream blouse. "
RAH = "Rita (55, same woman as the reference, same face) now wears her light brown hair loose to the shoulders, full, shiny, with natural volume at the roots, navy wool coat, cream blouse, confident. "
GR = "Grazia (68, the woman from the reference, same face, wrinkles) with a very thick glossy silver-grey bob, camel coat, cream turtleneck, red lipstick. "
CO = "The sales assistant from the reference (30, sleek dark-blonde bun, black uniform dress, blank name badge). "
YO = "The 24-year-old young woman from the reference (long fine light brown hair, beige hoodie). "
SIL = " Nobody speaks, mouths closed, no dialogue, only quiet ambient store sound."
def talk(line):
    return f" She speaks the exact Italian words of the reference audio with perfectly synchronized lip movements: \"{LG[line]['text']}\" Use the reference audio as her voice, no other speech, no music."
def d(line): return max(4, math.ceil(LG[line]['dur'] + 0.9))
SH = [
 ('S01',5,[R],None, S+STORE+"Medium shot: "+RB+"walks slowly along the shelves and puts bottle after bottle of hair serums and shampoos into a full shopping basket, tired eyes."+SIL),
 ('S02',4,[R],None, S+STORE+"Close-up of a self-checkout payment terminal: a woman's hand in a navy coat sleeve taps a bank card on the reader, the screen is out of focus and unreadable, a full basket of hair products beside it."+SIL),
 ('S03',d('R1'),[R],'R1', S+STORE+"Medium close-up: "+RB+"stops a sales assistant passing by and asks her politely, hesitant, a little embarrassed."+talk('R1')),
 ('S04',d('C1'),[C],'C1', S+STORE+"Medium close-up: "+CO+"arranges a shelf and answers without even looking at the customer, bored, pointing vaguely to the back of the store."+talk('C1')),
 ('S05',4,[R],None, S+STORE+"Close-up: "+RB+"stands alone in the aisle holding her basket, humiliated, swallows, looks down."+SIL),
 ('S06',5,[G,C,Y],None, S+STORE+"Wide shot: "+GR+"enters the store elegantly; "+CO+"and "+YO+"turn and hurry towards her with admiring smiles."+SIL),
 ('S07',d('C2'),[C,G],'C2', S+STORE+"Medium shot: "+CO+"stands in front of "+GR+"and asks her enthusiastically, admiring her hair."+talk('C2')),
 ('S08',d('G1'),[G],'G1', S+STORE+"Medium close-up: "+GR+"smiles kindly at the sales assistant and answers with calm warmth."+talk('G1')),
 ('S09',5,[R,G],None, S+STORE+"Over-the-shoulder shot from behind "+RB+"watching from a distance as Grazia is surrounded by attentive staff; Rita lowers her eyes, invisible."+SIL),
 ('S10',5,[R,G],None, S+GAL+"Wide shot: "+GR+"sits on the wooden bench with a small shopping bag; "+RB+"walks out of the store with a big paper bag of products, hesitates, then walks towards the bench."+SIL),
 ('S11',d('R2'),[R],'R2', S+GAL+"Medium close-up on the bench: "+RB+"sits next to an older woman (off-screen) and turns to her, shy and curious."+talk('R2')),
 ('S13',4,[G],None, S+GAL+"Close-up of an elderly woman's hands with red nails holding a plastic identity card towards the camera; the card text is blurred and unreadable."+SIL),
 ('S14',d('R3'),[R],'R3', S+GAL+"Medium close-up on the bench: "+RB+"looks at the older woman, stunned, then leans closer, intrigued."+talk('R3')),
 ('S15',d('G3'),[G],'G3', S+GAL+"Medium close-up on the bench: "+GR+"speaks softly, remembering a difficult time, touching her hair."+talk('G3')),
 ('S16',d('R4'),[R],'R4', S+GAL+"Medium close-up on the bench: "+RB+"vents her frustration, counting on her fingers all the products she tried."+talk('R4')),
 ('S17',d('R5'),[R],'R5', S+GAL+"Close-up on the bench: "+RB+"sighs, resigned, a sad little smile."+talk('R5')),
 ('S18',d('G4'),[G],'G4', S+GAL+"Close-up on the bench: "+GR+"glances curiously at the big paper bag next to the other woman and asks."+talk('G4')),
 ('S19',4,[R],None, S+GAL+"Top-down close-up of an open paper shopping bag full of generic unbranded hair serum bottles, ampoules and shampoo bottles, on a bench."+SIL),
 ('S20',d('G5'),[G],'G5', S+GAL+"Medium close-up on the bench: "+GR+"explains gently, holding up one of the bottles from the bag."+talk('G5')),
 ('S22',d('G6'),[G,P],'G6', S+GAL+"Medium close-up on the bench: "+GR+"takes out of her handbag the green triangular solid bar from the reference image (embossed ZALVYO) and shows it with a smile."+talk('G6')),
 ('S23',d('G7'),[G,P],'G7', S+GAL+"Close-up on the bench: "+GR+"holds the green triangular bar from the reference and mimes massaging her scalp with it while explaining."+talk('G7')),
 ('S24',d('R6'),[R],'R6', S+GAL+"Close-up on the bench: "+RB+"is moved, shakes her head gently, refusing a gift."+talk('R6')),
 ('S25',d('G8'),[G,R,P],'G8', S+GAL+"Medium shot on the bench: "+GR+"places the green triangular bar from the reference into the hands of "+RB+"and closes Rita's fingers around it, warmly."+talk('G8')),
 ('S26',5,[R,P],None, S+"Home shower with warm light, water running. Close-up: "+RB+"with wet hair massages her scalp with the green triangular bar from the reference, soft white foam at the roots, eyes closed."+SIL),
 ('S27',4,[R],None, S+"Bright bathroom in the morning. "+RB+"in a bathrobe with freshly washed, towel-dried hair touches her scalp with her fingertips, surprised, a small smile."+SIL),
 ('S28',5,[RA],None, S+"Bright bathroom with a large mirror. "+RAH+"looks at herself in the mirror, runs her fingers through her loose full hair, eyes shining, she recognises herself."+SIL),
 ('S29',5,[RA,C],None, S+STORE+"Wide shot: "+RAH+"walks into the store elegantly, hair bouncing; "+CO+"looks up and immediately hurries towards her."+SIL),
 ('S30',d('C3'),[C],'C3', S+STORE+"Medium close-up: "+CO+"greets a customer (off-screen) with a big admiring smile."+talk('C3')),
 ('S31',d('Y1'),[Y],'Y1', S+STORE+"Medium close-up: "+YO+"looks at a woman's hair (off-screen), amazed, touching her own thin hair."+talk('Y1')),
 ('S32',d('C4'),[C],'C4', S+STORE+"Medium close-up: "+CO+"eagerly gestures towards a shelf of products, smiling."+talk('C4')),
 ('S33',d('R7'),[RA],'R7', S+STORE+"Close-up: "+RAH+"smiles calmly and serenely, shakes her head slightly."+talk('R7')),
]
def req(s):
    i, du, refs, line, pr = s
    m = [{'role':'image_references','value':r} for r in refs]
    if line: m.append({'role':'audio_references','value':A[line]})
    return {'params':{'model':'muse_video_2_0','aspect_ratio':'9:16','duration':du,'prompt':pr,'medias':m}}
if __name__ == '__main__':
    out = [dict(index=k, id=s[0], **req(s)) for k, s in enumerate(SH)]
    json.dump(out, open('requests35.json','w'), ensure_ascii=False, indent=1)
    print(len(SH), 'plans, secondes', sum(s[1] for s in SH))
    for s in SH: print(s[0], s[1], s[3])
