<!-- Generated from PLAYBOOK.md by split_playbook. Do not edit by hand. -->
# Playbook part 3 of 4 (Sections 5–6): VOX Style Video Workflow

This is one part of the full playbook. All four parts together equal PLAYBOOK.md. Parts: [1](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-1-rules-intake-plan.md) · [2](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-2-look-and-narration.md) · [3](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-3-timing-images-clips.md) · [4](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-4-edit-deliver-troubleshoot.md)

## 5. BEAT TIMES AND CLIP LENGTHS

You cannot measure where each word is spoken, so you estimate each beat's start from its pace weight and correct it on the timeline (Section 7b).

1. **Estimated times.** Let W be the sum of all pace weights (Section 2b). Beat 1 starts at 0. Each next beat starts at A × (sum of the weights of all earlier beats) ÷ W. Each beat ends where the next starts; the last beat ends at A. Round to 0.1 s and record start, end and length for every beat. In testing this estimate landed within about 1.5 seconds of the real word positions.
2. **Clip length.** Request a whole-second **Manual Video Length** of the beat's estimated length plus 1 second, rounded up, between 3 and 10 seconds. The extra second covers the estimate's error; the excess is cut on the timeline. If a beat's estimate is over 9 seconds, split it into two beats before generating.
3. **Length snapping.** Rendered clips come out slightly longer than requested: 4 s → about 4.46 s, 5 → 5.17, 6 → 6.58, 7 → 7.29, 8 → 8.71, 9 → 9.42, 10 → 10.13. That is extra coverage, not a problem.
4. Record the plan in the ledger and post it as part of the first checkpoint.

## 6. IMAGES AND CLIPS: ONE DIALOG, BEAT BY BEAT

### 6a. Open the dialog once

Look at the browser tab first (rule 9). Open right rail **Create with AI → Create Video From Prompt** and keep it open for all beats; minimise it rather than close it if you need the editor. Click the ratio button that matches the intake (**Landscape 16:9** or **Vertical 9:16**). If a popup offers to make a ratio your default, decline it.

### 6b. Per beat, in story order

1. **Image.** Confirm the ratio. Paste the beat's image prompt into **Image Prompt** and read it back. Set the image settings (3e). Re-check **Automatically enhance my image prompt** is OFF. Click **Create Image** once and wait (about 30 to 70 seconds) until the new image appears in the dialog's result strip.
2. **Look at the image** at a readable size: the hero element, empty tan space where any revealed label/stamp/pin will land (or crisp label text on a static-label beat), exactly one red object, no extra person, no modern intruders in a period scene. Regenerate once only for a clear failure (wrong subject, premature label on a reveal beat, unreadable or wrong label, a second red object that changes the meaning, a duplicate person, an anachronism the beat depends on). Otherwise accept it; small blemishes ship with a one-line note.
3. **Select the image.** The result strip **advances on its own** every few seconds. Click the beat's image so it is the selected slide **right before** Create Video, and check the selected thumbnail is this beat's image. This matters: Create Video animates whatever slide is selected at that moment.
4. **Clip.** Paste the beat's video prompt into **Video and Audio Prompt** and read it back. Set the clip settings (3e), with Manual Video Length at the beat's planned seconds (move the slider, then read the shown value). Check public gallery is OFF. Click **Create Video** once.
5. Record the beat in the ledger and go straight on to the next beat's image while clips render. You do not have to wait for a clip before starting the next image.

If the app answers Create Video with "Please wait until your existing videos are generated…", nothing was created: keep making the next images, and resubmit the clip after 60 seconds, then 2 minutes, then 4 minutes (Section 9). Clips usually finish in one to three minutes.

### 6c. Check the clips

Open **Media Library → My AI Videos** once every five beats. Each submitted beat has a clip whose thumbnail is its image, first with a progress ring, then completed. A completed clip with another beat's thumbnail, a failed render or a missing clip after three checks is regenerated once (Section 9). Do not regenerate a clip for small motion flaws.

### 6d. Video prompt form

Write each clip as one flowing present-tense paragraph. No timestamps, no "Shot 1" labels, no seconds, no bullet lists and no footer: the app rewrites every image-to-video prompt, and timing text has no visible effect.

1. Start with: "Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is." On a reveal beat leave out "label": "Use the supplied image as the opening frame and keep every paper cutout and colour exactly as it is."
2. The first shot: its camera (static wide, close-up, overhead, restrained push or pan) and one simple paper action. **Never contradict frame 0:** animate only a reveal into **empty** space from the opening image; if an element or label is already visible on frame 0, do not write that it slides in, drops, rises or thumps down.
3. Each next shot starts with "Hard cut to a (shot type) of…" and continues from where the last one ended. Use **two shots for a clip under 6 seconds and three for 6 to 10 seconds**.
4. The **motion lock** (copy it): "Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears." On a reveal beat end it with `no other text appears beyond "[LABEL]".` instead, or the lock forbids the label you are revealing.
5. The **final frame**: "The clip ends on (the resolved arrangement)."
6. Close with: "Hand-cut paper collage style throughout. No dialogue, no voices."

Add the content guards (3d) where they apply. Refer to a label by its text in capitals. Keep all production metadata out of the prompt: no beat numbers, titles, IDs, file names or URLs.

### Worked example (reveal beat: empty opening image → stamp pressed in)

Image prompt (opening frame — **empty space for the stamp**):

```text
A halftone cutout Victorian doctor in a top hat holds a handkerchief to his nose, a dark torn-paper cloud of foul air swirling around him, and below a row of small paper grave markers on tan ground, with an empty blank tan craft-paper space on the right waiting for a stamp, generous negative space. The handkerchief and cloud are ink black and grey. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with a restrained mustard yellow secondary; nothing in this image is red. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text. Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt (8 seconds):

```text
Use the supplied image as the opening frame and keep every paper cutout and colour exactly as it is. A static wide shot: the dark paper cloud drifts slowly around the doctor in stepped stop-motion while the blank tan space on the right remains empty. Hard cut to a close-up of the doctor raising his handkerchief in two small paper movements. Hard cut to a medium shot tilting down to the blank tan space beside the grave markers as a hot red rubber stamp reading "CHOLERA" thumps down cleanly into the empty space; the stamp is the only red in the picture. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no other text appears beyond "CHOLERA". The clip ends on the doctor in the cloud above the row of grave markers with the red CHOLERA stamp settled. Hand-cut paper collage style throughout. No dialogue, no voices.
```

A complete production with every prompt written out, using both label forms, is in `examples/`.

END OF PART 3 OF 4. Next: https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-4-edit-deliver-troubleshoot.md
