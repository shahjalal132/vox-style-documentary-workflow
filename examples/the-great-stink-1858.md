# Example: The Great Stink, London 1858 (Landscape 16:9, 1 minute, 11 beats)

A complete production built to `SYSTEM_PROMPT.md` v4.0.0-rc3. Every prompt is written out in full. It shows all three kinds of beat: **static label** (the label is drawn into the image and the clip only moves what is already there), **reveal** (the image leaves empty tan paper and the clip presses the label in) and **no label**.

**Status.** This story was produced end to end on the VideoExpress **dev** server on 2026-12-21 with v4.0.0-rc1 prompts: narration 64.2 s, 11 images and 11 clips, export 1920×1080, 64.25 s. The prompts below are the rc3 versions and have **not been re-rendered** yet. What changed since that run:
- Video prompts no longer make anything "arrive" that is already in the opening image (rc2 rule): the old prompts dropped the sun, slid the houses in, crossed out days already crossed out and unrolled an arrow already there.
- Beat 7 is a reveal: the CHOLERA stamp is pressed into empty paper and is the only red.
- Content guards for the defects seen in the run: a thermometer that turned red (beat 1), a red disc that became a starburst (beat 4), tunnels walled shut and modern cars (beat 10), a duplicate worker (beat 11).

## Intake

```
Idea: the 1858 Great Stink of London
Narrator: Tyler Brooks (default)
Ratio: Landscape 16:9
Duration: 1 minute
```

## Script (150 words)

London, June 1858. The summer is the hottest anyone can remember, and the River Thames has stopped behaving like a river. For decades, more than two million people have flushed their waste straight into it. Now the heat turns it into a brown, simmering soup, and the smell drifts into the new Houses of Parliament on its bank. Members soak the curtains in chloride of lime. It does not help. Doctors still believe disease travels through foul air, and the city has already buried thousands to cholera. So the lawmakers, choking in their own chamber, finally act. In just eighteen days they pass a bill and hand three million pounds to one engineer, Joseph Bazalgette. His plan: eighty-two miles of brick sewers to carry the filth east, away from the city, built wider than anyone thought necessary. And London still flushes into his tunnels today.

## Narration

Import Media Text to Speech → Text to Speech Integration → CloneVoice.ai → System → English → Tyler Brooks → Boost Similarity on → Import Speech. Measured length **A = 64.2 s**.

## Beat table

Pace weight = words + 3 per sentence end + 1.5 per comma, colon, semicolon or dash. W = 196. Estimated start = A × earlier weights ÷ W. Clip length = estimated length + 1 s, rounded up, 3–10 s. The last column is where the words really start (measured after the test, for comparison only; the agent does not have it).

| Beat | Title | Cue | Weight | Est. start–end (s) | Clip (s) | Label form | Real start (s) |
|---|---|---|---|---|---|---|---|
| 1 | A Summer Without Air | London, June 1858. The summer is the hottest anyone can remember, | 17 | 0.0–5.6 | 7 | static label (JUNE 1858) | 0.00 |
| 2 | The River Stops | and the River Thames has stopped behaving like a river. | 13 | 5.6–9.8 | 6 | no label | 6.96 |
| 3 | Two Million Drains | For decades, more than two million people have flushed their waste straight into it. | 18.5 | 9.8–15.9 | 8 | no label | 10.40 |
| 4 | Simmering Soup | Now the heat turns it into a brown, simmering soup, | 13 | 15.9–20.1 | 6 | no label | 17.40 |
| 5 | The Smell Reaches Westminster | and the smell drifts into the new Houses of Parliament on its bank. | 16 | 20.1–25.4 | 7 | no label | 21.20 |
| 6 | Soaked Curtains | Members soak the curtains in chloride of lime. It does not help. | 18 | 25.4–31.3 | 7 | static label (CHLORIDE OF LIME) | 25.85 |
| 7 | Foul Air | Doctors still believe disease travels through foul air, and the city has already buried thousands to cholera. | 21.5 | 31.3–38.3 | 9 | reveal (CHOLERA) | 30.40 |
| 8 | Choking in the Chamber | So the lawmakers, choking in their own chamber, finally act. | 16 | 38.3–43.6 | 7 | no label | 37.90 |
| 9 | Eighteen Days | In just eighteen days they pass a bill and hand three million pounds to one engineer, Joseph Bazalgette. | 22.5 | 43.6–50.9 | 9 | static label (£3,000,000) | 42.90 |
| 10 | Eighty-Two Miles | His plan: eighty-two miles of brick sewers to carry the filth east, away from the city, | 20.5 | 50.9–57.6 | 8 | static label (82 MILES) | 50.95 |
| 11 | Still Flowing | built wider than anyone thought necessary. And London still flushes into his tunnels today. | 20 | 57.6–64.2 | 8 | no label | 57.65 |

The estimate is within about 1.5 s of the real starts. On the timeline each cut moves to the nearest visible pause (system prompt Section 7b), which in this script is the sentence or comma break that ends each beat.

Label forms follow system prompt Section 3b: JUNE 1858, £3,000,000 and 82 MILES have digits or symbols and CHLORIDE OF LIME has several words, so they stay in the image; CHOLERA is one short word and is revealed.

## Settings

- Images: Image Type **Other**, Use Creative mode **ON**, Automatically enhance my image prompt **OFF** (re-checked before each Create Image), Use Consistent Character OFF, public gallery OFF.
- Clips: Advanced Mode **ON**, Automatically enhance my video prompt **OFF**, Video Only (No Sound) **ON**, Manual Video Length **ON** at the beat's clip length, Lipsync HD and Narration Video OFF, public gallery OFF. Click the beat's image right before Create Video.

## Beats

### Beat 1: A Summer Without Air

Cue: "London, June 1858. The summer is the hottest anyone can remember," · Label: JUNE 1858 (static label) · Clip: 7 s (3 shots)

Image Prompt:

```text
A torn halftone cutout map of London along a curling brown river fills the frame, a blazing paper sun disc pinned above it with masking tape, a rubber-stamped date box reading "JUNE 1858", a small cut-out thermometer with an ink-black column clipped at the edge, generous tan negative space. The paper sun disc is the hot red accent. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text beyond "JUNE 1858". Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt:

```text
Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is. A static wide shot of the map: the red paper sun disc wobbles once on its masking tape as heat lines tremble around it. Hard cut to a close-up of the JUNE 1858 stamp box as the paper map edge beside it curls slightly in the heat. Hard cut to a slow restrained push toward the thermometer as its ink-black column climbs in stepped paper strips. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears. The clip ends on the sun pinned over the map, the date box unchanged and the thermometer column high. Hand-cut paper collage style throughout. No dialogue, no voices.
```

### Beat 2: The River Stops

Cue: "and the River Thames has stopped behaving like a river." · Label: none (no label) · Clip: 6 s (2 shots)

Image Prompt:

```text
A long torn strip of brown paper river crosses the frame, thick and still, with layered halftone ripples that do not flow, a cut-out Victorian rowing boat stuck flat on its surface, masking tape holding the river's edges, generous negative space above. A small red flag on the boat is the hot red accent. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text. Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt:

```text
Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is. A static wide shot: the paper river strip lies flat and still while the rowing boat tilts once and stops dead. Hard cut to a close-up of the stuck boat as the red flag droops in a single stop-motion fold. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears. The clip ends on the boat stuck on the motionless river, its flag drooped. Hand-cut paper collage style throughout. No dialogue, no voices.
```

### Beat 3: Two Million Drains

Cue: "For decades, more than two million people have flushed their waste straight into it." · Label: none (no label) · Clip: 8 s (3 shots)

Image Prompt:

```text
Rows of tiny halftone cutout terraced houses line the top of the frame, each with a black paper pipe running down into the brown paper river below, dark ink streams spilling from the pipe mouths, masking-tape seams, generous negative space. One pipe mouth painted hot red is the accent. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text. Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt:

```text
Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is. A static wide shot: dark ink streams creep a step further out of the pipe mouths toward the river. Hard cut to a close-up of the pipes as ink drips fall from them in stepped stop-motion, the red pipe mouth among them. Hard cut to an overhead shot of the river as the ink streams spread into the brown water in small paper steps. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears. The clip ends on the houses and pipes unchanged and the ink spread through the river. Hand-cut paper collage style throughout. No dialogue, no voices.
```

### Beat 4: Simmering Soup

Cue: "Now the heat turns it into a brown, simmering soup," · Label: none (no label) · Clip: 6 s (2 shots)

Image Prompt:

```text
Close view of the brown paper river surface, torn halftone bubbles in tan and mustard yellow rising from it, a cut-out heat-haze ribbon curling above, a scrap of newsprint floating, generous negative space. One round bubble at the center is the hot red accent. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text. Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt:

```text
Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is. A static close-up: the paper bubbles rise a little higher from the brown surface in stepped stop-motion, and the red bubble stays a round paper disc as it lifts. Hard cut to a slow restrained tilt up along the heat-haze ribbon as it curls in two small paper movements. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears. The clip ends on the bubbles risen and the haze ribbon curling over the river. Hand-cut paper collage style throughout. No dialogue, no voices.
```

### Beat 5: The Smell Reaches Westminster

Cue: "and the smell drifts into the new Houses of Parliament on its bank." · Label: none (no label) · Clip: 7 s (2 shots)

Image Prompt:

```text
A halftone cutout of the Gothic Houses of Parliament with its clock tower stands on the brown paper riverbank, a wavy torn mustard-yellow paper ribbon of smell drifting from the river toward its windows, masking tape at the corners, generous sky negative space. One window lit hot red is the accent. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text. Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt:

```text
Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is. A static wide shot: the mustard smell ribbon ripples and stretches from the river toward the building in stop-motion steps. Hard cut to a close-up of the windows as the ribbon's tip slides between them and the red window flickers once. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears. The clip ends on the smell ribbon threaded into the building's windows. Hand-cut paper collage style throughout. No dialogue, no voices.
```

### Beat 6: Soaked Curtains

Cue: "Members soak the curtains in chloride of lime. It does not help." · Label: CHLORIDE OF LIME (static label) · Clip: 7 s (2 shots)

Image Prompt:

```text
A tall cut-out Victorian window with heavy paper curtains dripping with pale halftone liquid, a stamped paper canister labelled "CHLORIDE OF LIME" on the sill, masking tape on the window frame, generous negative space. A hot red tassel on the curtain is the accent. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text beyond "CHLORIDE OF LIME". Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt:

```text
Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is. A static medium shot: the paper curtains sway once and pale paper drips fall from their hems in stepped stop-motion. Hard cut to a restrained push toward the CHLORIDE OF LIME canister on the sill as a thin mustard smell ribbon slips in through the gap between the curtains anyway. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears. The clip ends on the dripping curtains, the canister unchanged and the smell ribbon through the gap. Hand-cut paper collage style throughout. No dialogue, no voices.
```

### Beat 7: Foul Air

Cue: "Doctors still believe disease travels through foul air, and the city has already buried thousands to cholera." · Label: CHOLERA (reveal) · Clip: 9 s (3 shots)

Image Prompt:

```text
A halftone cutout Victorian doctor in a top hat holds a handkerchief to his nose, a dark torn-paper cloud of foul air swirling around him, and below a row of small paper grave markers on tan ground, with an empty blank tan craft-paper space on the right waiting for a stamp, generous negative space. The handkerchief and cloud are ink black and grey. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with a restrained mustard yellow secondary; nothing in this image is red. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text. Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt:

```text
Use the supplied image as the opening frame and keep every paper cutout and colour exactly as it is. A static wide shot: the dark paper cloud drifts slowly around the doctor in stepped stop-motion while the blank tan space on the right remains empty. Hard cut to a close-up of the doctor raising his handkerchief in two small paper movements. Hard cut to a medium shot tilting down to the blank tan space beside the grave markers as a hot red rubber stamp reading "CHOLERA" thumps down cleanly into the empty space; the stamp is the only red in the picture. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no other text appears beyond "CHOLERA". The clip ends on the doctor in the cloud above the row of grave markers with the red CHOLERA stamp settled. Hand-cut paper collage style throughout. No dialogue, no voices.
```

### Beat 8: Choking in the Chamber

Cue: "So the lawmakers, choking in their own chamber, finally act." · Label: none (no label) · Clip: 7 s (2 shots)

Image Prompt:

```text
A halftone cutout of Victorian lawmakers in a wood-panelled chamber, several covering their faces with handkerchiefs, the mustard smell ribbon curling between the benches, a paper gavel raised above, masking-tape seams, generous negative space. The gavel head is the hot red accent. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text. Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt:

```text
Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is. A static wide shot: the smell ribbon curls between the benches and the lawmakers flinch in small paper jolts. Hard cut to a close-up of the raised red gavel as it swings down and strikes with a stop-motion bounce. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears. The clip ends on the gavel down and the lawmakers turned toward it. Hand-cut paper collage style throughout. No dialogue, no voices.
```

### Beat 9: Eighteen Days

Cue: "In just eighteen days they pass a bill and hand three million pounds to one engineer, Joseph Bazalgette." · Label: £3,000,000 (static label) · Clip: 9 s (3 shots)

Image Prompt:

```text
A torn paper calendar strip of eighteen days with each day crossed out in ink, a rolled parliamentary bill tied with ribbon, a stack of halftone banknotes stamped "£3,000,000", and a halftone cutout portrait of exactly one Victorian engineer, the only person in the picture, with a large dark moustache and frock coat, generous negative space. The bill's ribbon is the hot red accent. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text beyond "£3,000,000". Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt:

```text
Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is. A slow restrained pan along the calendar strip and its crossed-out days. Hard cut to a close-up as the rolled bill with its red ribbon slides across to the £3,000,000 banknote stack and stops against it. Hard cut to a medium shot of the engineer's portrait as the bill and the stack sit before it; he stays the only person and no copy of him appears. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears. The clip ends on the bill and the money resting before the engineer's portrait. Hand-cut paper collage style throughout. No dialogue, no voices.
```

### Beat 10: Eighty-Two Miles

Cue: "His plan: eighty-two miles of brick sewers to carry the filth east, away from the city," · Label: 82 MILES (static label) · Clip: 8 s (3 shots)

Image Prompt:

```text
A blueprint-style tan paper cross-section of large oval brick sewer tunnels running under a halftone London street, an ink arrow pointing east, a stamped label "82 MILES", masking tape on the plan's corners, generous negative space, no cars, no modern vehicles, no modern signs. The eastward arrow is the hot red accent. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text beyond "82 MILES". Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt:

```text
Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is. A static wide shot of the plan: the street layer lifts a little in one paper step to show the tunnels beneath; their openings stay open and dark, and nothing fills or blocks them. Hard cut to a close-up of one open tunnel mouth and its curved brick wall. Hard cut to a restrained pan east following the red arrow to the 82 MILES label as the arrow tip nudges forward one small step. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears. The clip ends on the full tunnel plan with every tunnel open and the red arrow pointing east at the label. Hand-cut paper collage style throughout. No dialogue, no voices.
```

### Beat 11: Still Flowing

Cue: "built wider than anyone thought necessary. And London still flushes into his tunnels today." · Label: none (no label) · Clip: 8 s (3 shots)

Image Prompt:

```text
A huge oval brick sewer tunnel cutout seen head-on, exactly one tiny halftone Victorian worker, the only person in the picture, standing inside for scale, and above it a faint modern halftone city skyline layered over the old street, masking tape seams, generous negative space. A red lantern held by the worker is the accent. Style: hand-cut documentary paper collage adapted to this scene, with torn paper edges, halftone newsprint cutouts with rough scissor cuts, strips of masking tape, rubber-stamp marks, visible print grain and paper fibre, matte flat documentary lighting with soft cutout shadows. Palette: desaturated tan, ink black and halftone grey, with exactly one hot red accent and a restrained mustard yellow secondary. NOT digital illustration, NOT cartoon, NOT 3D render, NOT glossy, no gradients, no clutter, no watermark, no logos, no text. Premium Vox-style investigative documentary collage, 16:9, ultra-detailed, 8K.
```

Video and Audio Prompt:

```text
Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is. A static wide shot of the open tunnel mouth as faint paper shadows shift slowly across its brick rings. Hard cut to a medium shot of the one worker raising his red lantern; he stays the only person and no copy of him appears. Hard cut to a slow restrained tilt up to the modern skyline layered over the old street. Everything moves in small stop-motion steps of rigid paper with visible print grain; every cutout keeps its outline and nothing morphs or turns into something else; no new text appears. The clip ends on the old tunnel below, the modern skyline above and the single worker's lantern glowing. Hand-cut paper collage style throughout. No dialogue, no voices.
```

## Assembly

1. My AI Videos → right-click beat 1's clip → Add to Timeline → **Save Project As** "The Great Stink - VOX" (the editor was empty) → Add to Timeline for beats 2–11 in order → Auto Align Clips.
2. Drag the narration from My AI Audio onto the lower track at 0. Save.
3. For each boundary from 1/2 to 10/11: playhead at the target (estimate, moved to the pause), select only the clip on the left, Cut, right-click the right piece → Delete, Auto Align Clips.
4. Last clip: playhead on the narration's right edge, Cut, Delete the excess. Save.
5. Export Video → High / FullHD / mp4 → Create.

## Results seen in the rc1 run (dev server)

- All five labels drawn into the images were readable and survived the animation; "CHLORIDE OF LIME" had a slightly garbled "of".
- Collage look and palette held in all 11 images; multi-shot cuts rendered inside the clips.
- Defects that led to the changes above: beat 4's red disc turned into a starburst, beat 10's tunnels were bricked shut and its street had modern cars, beat 11 grew a second smaller worker, beat 2 barely moved, beat 1's thermometer turned red.
