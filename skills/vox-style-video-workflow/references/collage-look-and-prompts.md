# Collage look, labels, guards and prompt forms

The look and the two prompt forms of the VOX Style Video workflow (system prompt Sections 3 and 6). Seen live on the VideoExpress dev server on 2026-12-21.

## Settings
- Images: Image Type **Other** (never Human or Photorealistic), **Use Creative mode ON**, **Automatically enhance my image prompt OFF** (re-check right before each Create Image; editing the prompt can tick it again), Use Consistent Character OFF, public gallery OFF.
- Clips: **Advanced Mode ON**, **Automatically enhance my video prompt OFF**, **Video Only (No Sound) ON**, **Manual Video Length ON** (3–10 s), Lipsync HD and Narration Video OFF, public gallery OFF.

## Image prompt: four parts, one flowing block
1. **Scene:** one hero element, one to three supporting elements, "generous negative space", and "The [object] is the hot red accent." **Empty-start rule (reveal beats):** leave blank tan paper in the image where any revealed date/label/stamp/pin will land (`no text.` in the closer) and press/stamp it in during the video. Never drop/stamp something already visible on frame 0. (For static-label beats, keep the exact label in both scene and closer and drop all arrival verbs in the video.)
2. **Style:** "Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows."
3. **Palette:** "Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary." On a reveal beat whose revealed label is the red accent: "Palette: desaturated tan, ink black and halftone grey, with a restrained mustard yellow secondary; nothing in this image is red."
4. **Closer:** "NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text beyond "[labels]". Premium Vox-style investigative documentary collage, [16:9 or 9:16], ultra-detailed, 8K." With no label: "no text."

## Labels
- One per image, one to three words, capitals, on a paper carrier (stamp box, typewriter strip, torn headline, price tag).
- **Static label** (digits, symbols, currency, more than one word): the same text in the scene and the closer, and no arrival verbs in the video.
- **Reveal** (one short word): empty tan paper in the image, `no text.` in the closer, the label pressed in by the video. Text written by the clip is not yet proven, so keep reveals short.
- In testing JUNE 1858, CHOLERA, £3,000,000 and 82 MILES were exact in the image and after animation; CHLORIDE OF LIME came out with a slightly garbled "of".

## One red accent
Name the single red object of the beat. Usually it is in the image. On a reveal beat the revealed label can be the red one: the image then has no red (reveal palette above) and the video calls the label the only red; if the image already has a red object, the revealed label is ink black. Give details that might turn red (a thermometer column, a flag, a light) black or mustard on purpose.

## Content guards (each from a defect seen in testing)
| Defect | Guard |
|---|---|
| A label, date or stamp was already visible on frame 0 and then reappeared | **Empty-start rule:** leave that spot empty tan craft paper in the opening image (`no text.`) and reveal it during the video — or keep it in the image and drop arrival verbs (`slides in`, `drops`, `thumps down`, `appears`). |
| A second, smaller copy of a figure appeared in a close-up | Image: "exactly one [man], the only person in the picture". Video: "he stays the only person; no copy of him appears". |
| "Paper bricks tile in row by row" walled the tunnels shut | State the direction of change and what stays: "their openings stay open and dark, and nothing fills or blocks them". |
| Modern cars in an 1858 street | "no cars, no modern vehicles, no modern signs" in period scenes. |
| A red disc turned into a starburst | Motion lock in every video prompt; keep actions to sliding, dropping, folding, stamping; say the object "stays a round paper disc". |
| A thermometer grew a red column (second red) | Give the detail a colour on purpose: "an ink-black column". |
| A clip barely moved | Give each shot one clear paper action. |

## Video prompt: one paragraph
1. "Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is." On a reveal beat leave out "label".
2. First shot: camera (static wide, close-up, overhead, restrained push or pan) + one simple paper action.
3. "Hard cut to a (shot type) of…" for each next shot; two shots under 6 s, three for 6–10 s; each continues from the last state.
4. Motion lock: "Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears." On a reveal beat end it with `no other text appears beyond "[LABEL]".`
5. "The clip ends on (the resolved arrangement)."
6. "Hand-cut paper collage style throughout. No dialogue, no voices."

No timestamps, "Shot 1" labels, seconds, bullets or footers: the app rewrites every image-to-video prompt and timing text has no visible effect. In a two-beat A/B on the same images, this form matched the old timed form and showed one action the old one missed. No beat numbers, titles, IDs, file names or URLs in prompts.

## Example (reveal beat: empty opening image → stamp pressed in)
Image: "A halftone cutout Victorian doctor in a top hat holds a handkerchief to his nose, a dark torn-paper cloud of foul air swirling around him, and below a row of small paper grave markers on tan ground, with an empty blank tan craft-paper space on the right waiting for a stamp, generous negative space. The handkerchief and cloud are ink black and grey." + style + the reveal palette ("nothing in this image is red") + closer with `no text.`

Video (8 s): "Use the supplied image as the opening frame and keep every paper cutout and colour exactly as it is. A static wide shot: the dark paper cloud drifts slowly around the doctor in stepped stop-motion while the blank tan space on the right remains empty. Hard cut to a close-up of the doctor raising his handkerchief in two small paper movements. Hard cut to a medium shot tilting down to the blank tan space beside the grave markers as a hot red rubber stamp reading "CHOLERA" thumps down cleanly into the empty space; the stamp is the only red in the picture. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no other text appears beyond "CHOLERA". The clip ends on the doctor in the cloud above the row of grave markers with the red CHOLERA stamp settled. Hand-cut paper collage style throughout. No dialogue, no voices."

The full production is in `../../../examples/the-great-stink-1858.md`.
