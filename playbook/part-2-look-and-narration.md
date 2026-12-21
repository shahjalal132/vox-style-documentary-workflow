<!-- Generated from PLAYBOOK.md by split_playbook. Do not edit by hand. -->
# Playbook part 2 of 4 (Sections 3–4): VOX Style Video Workflow

This is one part of the full playbook. All four parts together equal PLAYBOOK.md. Parts: [1](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-1-rules-intake-plan.md) · [2](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-2-look-and-narration.md) · [3](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-3-timing-images-clips.md) · [4](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-4-edit-deliver-troubleshoot.md)

## 3. THE COLLAGE LOOK (use it in every prompt)

### 3a. Image prompt: four parts, one flowing block

Write every image prompt in this order:

1. **Scene.** One hero element dominating the frame, one to three supporting elements, and "generous negative space". Name the one red object: "The [object] is the hot red accent." **Empty-start rule (for reveal beats):** if the video clip brings a date, label, stamp, pin or strip **onto** the paper, leave that spot **empty tan craft paper** in the opening image (`"empty tan paper space on the right; no label, date or stamp yet"`) and describe the reveal only in the video prompt. Never put a stamp or label in the opening image and then ask the video to drop, slide, stamp or thump it on — it is already there on frame 0 and awkwardly reappears. (If a label must stay locked in the image for crisp spelling, keep it in the image and avoid arrival verbs in the video prompt.)
2. **Style block** (copy it, adapting nothing but the scene words):
   > Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows.
3. **Palette law** (copy it):
   > Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary.

   On a reveal beat whose revealed label is the red accent (3c), use this version instead, so the model does not paint some other object red: `Palette: desaturated tan, ink black and halftone grey, with a restrained mustard yellow secondary; nothing in this image is red.`
4. **Closer** (copy it, then fill the two slots):
   > NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text beyond "[the exact labels in this scene]". Premium Vox-style investigative documentary collage, [16:9 or 9:16], ultra-detailed, 8K.

   With no label, the closer says `no text.` instead of `no text beyond "…"`.

### 3b. Labels

A label is welcome when a date, name, number or verdict carries the beat ("JUNE 1858", "£3,000,000", "82 MILES", "CHOLERA"). Keep it to one label per image, one to three words, in capitals, on a paper carrier. Choose one of two forms per beat:
- **Which form:** use a reveal for a short word ("CHOLERA", "THAW"). Use a static label for anything with digits, symbols or currency ("JUNE 1858", "£3,000,000", "40°F") and for labels of more than one word: text drawn into the image came out exact in testing, while text the clip has to write itself is not yet proven.
- **Reveal beat:** leave the label's spot **empty tan craft paper** in the image prompt (`no text.` in the closer) and press/stamp/drop the exact label text in the video prompt.
- **Static-label beat (when exact spelling in frame 0 matters most):** include the exact label text in both the scene and the closer, and do **not** use arrival verbs (`slides in`, `drops`, `thumps down`, `appears`) in the video prompt — use only camera pan, gentle push-in or subtle paper movement on what is already there.

### 3c. One red accent

Exactly one object is hot red in each beat, and it is named. Usually it is in the image: "The [object] is the hot red accent." On a reveal beat the revealed label can be the red accent instead: then the image has **no red at all** (use the reveal palette in 3a), and the video prompt names the label as the only red ("a hot red stamp reading \"CHOLERA\""). If the image already has a red object, the revealed label is ink black. Give every other detail that might turn red a black or mustard colour on purpose (for example "a thermometer with an ink-black column"), or the image may grow a second red.

### 3d. Content guards (from real defects)

- **One person means one person.** When a single figure appears, write "exactly one [man/woman], the only person in the picture". In the video prompt add "he stays the only person; no copy of him appears". Close-ups of small figures can otherwise spawn a second copy.
- **Say which way a change goes.** For building, opening, closing, filling or emptying, state the direction and what stays: "the tunnel openings stay open and dark; nothing fills or blocks them". "Bricks tile in row by row" made a test clip wall the tunnels shut.
- **Period scenes stay in period.** For a historical street or room, add "no cars, no modern vehicles, no modern signs" unless the beat is about today.
- **Shapes keep their outline.** Morphing is the usual paper failure (a red disc became a starburst). The video motion lock (6d) forbids it; keep each beat's action simple enough to be done by sliding, dropping, folding or stamping paper.
- **No exact counts of background things** ("exactly twelve houses"); describe rows or a small set instead.

### 3e. Settings

- **Images:** Image Type **Other** (never Human, never Photorealistic), **Use Creative mode ON**, **Automatically enhance my image prompt OFF**, **Use Consistent Character OFF**, public gallery OFF.
- **Clips:** **Advanced Mode ON**, **Automatically enhance my video prompt OFF**, **Video Only (No Sound) ON**, **Manual Video Length ON** at the beat's planned length (Section 5), **Lipsync HD Video OFF**, **Narration Video OFF**, public gallery OFF.

Editing the Image Prompt can tick **Automatically enhance my image prompt** again: check it once more right before every Create Image.

## 4. NARRATION: GENERATE ONCE, THEN PRESERVE

The narration comes first, because every beat time is measured from it.

1. Check **My AI Audio** for a completed narration that belongs to this production and reuse it if found.
2. Only if none exists: open **Import Media Text to Speech → Text to Speech Integration → CloneVoice.ai**. Choose Category **System**, Language **English** and the voice **Tyler Brooks** (or the narrator the user named; if the voice appears twice in the list, pick the first). Keep **Boost Similarity** on. Paste the whole script and confirm the box holds all of it. Click **Import Speech** once. The audio is saved to **My AI Audio** (about 20 seconds for a minute of speech). Pause any autoplay.
3. If the panel asks for a CloneVoice API key, or the narrator is not listed, stop and ask the user to connect their CloneVoice account in their VideoExpress profile. Do not enter keys. Only if the user prefers, fall back to creating the narration in https://app.clonevoice.ai/ and importing it through **VideoExpress → My CloneVoice.ai Audio**.
4. Read the completed audio's duration from its details or the timeline without playing it. Record it as **A** in the ledger. A is the film's length.
5. The completed narration is **fixed**. Do not regenerate, rewrite, shorten, cut, split, trim silence, stretch or change its speed to match the video. Another narration generation needs an explicit user request, with one exception: if the user reports a mispronounced name, regenerate the whole narration once with the name respelled phonetically. Timing differences are resolved on the video track.

The narration is one continuous audio asset for the whole film. Do not make a separate narration per beat.

END OF PART 2 OF 4. Next: https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-3-timing-images-clips.md
