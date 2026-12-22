# Changelog

## v4.0.0-rc4 (2026-12-22): one standalone system prompt

### Changed
- **`SYSTEM_PROMPT.md` now holds every instruction** (Sections 0–9). The prompt no longer opens a playbook from GitHub, so it works the same when pasted into a chat, added to a Project or copied from the community page.
- **Removed** `PLAYBOOK.md`, the four `playbook/` part files, `PROMPT_COMPACT.md` and `tools/split_playbook.py`; every file now points to `SYSTEM_PROMPT.md`.
- The instruction text is the same as v4.0.0-rc3, apart from wording that referred to the playbook files.
- **Added rule 16, keep going until the video is delivered,** and a Section 9 row for a closed browser session. A test run stopped after setup, before the first image, because its browser session ended and the agent took "browser only" as a reason to stop. The agent now reopens the browser, checks its ledger and continues; it ends its turn only with the final delivery, a user takeover, or a step that still fails after the Section 9 fixes.

## 4.0.0-rc3 (2026-12-21): consistent reveal rule

Fixes contradictions an agent copying the rc2 text word for word would hit. Not re-tested on the app.
- **Motion lock on reveal beats:** the lock said "no new text appears" with no exception, forbidding the label being revealed. Reveal beats now end it with `no other text appears beyond "[LABEL]".` (PLAYBOOK 6d).
- **Red accent on reveal beats:** the reveal example had no red object while the palette law demanded exactly one. The revealed label can now be the red accent, with a reveal palette for the image ("nothing in this image is red") and the video naming the label as the only red; if the image already has a red object, the revealed label is ink black (3a, 3c, Section 9).
- **Opening anchor kept:** reveal beats had lost "keep every paper cutout and colour exactly as it is"; only "label" is dropped now (6d).
- **Which form to use:** reveal one short word; labels with digits, symbols, currency or several words stay static in the image, because drawn labels came out exact in testing and clip-written text is not yet proven (3b).
- **Example rewritten to rc3:** the Great Stink example used the rc1 pattern (stamps "landing" while already in the image, an arrow unrolling that was already drawn, days crossed out that were already crossed). Every video prompt now only moves what is in frame 0; beat 7 is a reveal; content guards added to beats 1, 4, 9, 10 and 11. Not re-rendered.
- README no longer lists manual beat cutting as unverified (done in the Molasses Flood run); `tools/` added to the GITHUB_UPLOAD tree; SKILL label wording matches the playbook (one label per image).

## 4.0.0-rc2 (2026-12-21): empty-start rule for animated reveals

- **What changed and why:** Added the **empty-start rule** (PLAYBOOK 3a, 3b, 6b, 6d, worked example, Section 9; synced to loaders, compact, skill, reference and troubleshooting). During QA of the 3-minute dev-server run (**The Great Molasses Flood**, Boston 1919, 200.28 s, 32 beats, 2026-12-21), frames showed dates/labels/pins already visible on frame 0 (`JAN 15, 1919`, `NORTH END`, `2.3M GALLONS`, `MUNITIONS`) while the video prompt used arrival verbs (`slides in`, `drops down`, `thumps down`), causing awkward re-appearances or static zooms. Opening images for reveal beats now leave **empty tan craft paper** where the revealed label/stamp/pin will land (`no text.`), and the video presses it in; static-label beats keep exact text in frame 0 and drop all arrival verbs.
- **Verified quirks:** Regenerated 3 garbled/misspelled labels (B9 `PAINTED`, B11 `THAW`, B12 `40°F`); kept B21 Attempt 1 (`21 LOST`); one video render (B14) stuck at `99%` and succeeded on regeneration; exact pixel-aligned manual beat-cutting completed across all 32 beats (`0..16022 px`).
- **Not yet verified:** The new empty-start reveal rule on fresh generations (watch for text spelling accuracy when the video model generates the revealed label from empty paper), the production server, Vertical 9:16, and human listening review of Tyler Brooks pronunciation.

## 4.0.0-rc1 (2026-12-21): rewrite for VideoExpress 4.0 in the playbook layout

The VOX-style documentary workflow, rebuilt for VideoExpress 4.0 and packaged like the other playbook repos (a short `SYSTEM_PROMPT.md` loader, a full `PLAYBOOK.md` with an END OF PLAYBOOK marker, four part files, ChatGPT setup, compact prompt, agent files, docs, an example and a skill). The previous two-file workflow (VideoExpress 3.5 interface) is replaced; its collage look, four-part image prompt, label rules, audio-first beat idea and export settings are kept.

**Tested on the VideoExpress dev server only (2026-12-21).** Production is not verified.

### Test run behind this version

The previous workflow was run as written on the dev server (The Great Stink, London 1858; Landscape; 1 minute), changing only what 4.0 forced:
- Narration through the in-editor CloneVoice integration (Tyler Brooks): 64.2 s, ready in about 20 seconds.
- 11 beats: 11 images accepted on the first try, 11 clips used as delivered, export 1920×1080, 64.25 s, narration throughout.
- Labels JUNE 1858, CHOLERA, £3,000,000 and 82 MILES were exact in the image and after animation; CHLORIDE OF LIME had a slightly garbled "of".
- Motion defects seen: a duplicate small figure (beat 11), tunnels bricked shut by a "bricks tile in row by row" action (beat 10), a red disc morphing into a starburst (beat 4), one nearly static clip (beat 2); in images a modern car in an 1858 street and a second red detail.
- A/B on two beats, same images: the old timed format (shot timestamps, "Audio: silence", copy-field footer) and the new flowing format looked the same; the flowing one showed one action the old one missed. The app rewrites every image-to-video prompt, so the timing text had no visible effect. (Two beats is a small sample.)

### What changed in how it works

| Area | Previous | Now | Why / evidence |
|---|---|---|---|
| Packaging | `README.md` + one standalone `SYSTEM_PROMPT.md` | Short loader prompt + `PLAYBOOK.md` + four parts + compact backup + ChatGPT setup + AGENTS/CLAUDE + docs + example + skill | Same layout as the other playbook repos; works around pasted-prompt length limits |
| Approval | One "GO" checkpoint after a run-plan table | No approval rounds; intake answers authorize the routine steps; platform confirmations still respected | Playbook house style |
| Intake | Script source, ratio, duration; a separate genre message | Four questions in one message: idea/script (genre, "surprise me", "give me ideas"), narrator, ratio, duration | One message; the narrator becomes a choice |
| Narration | Generated in the CloneVoice app, imported through Import from CloneVoice.ai | **Import Media → Text to Speech Integration → CloneVoice.ai** in the editor (System, Tyler Brooks, Boost Similarity on); the CloneVoice app route kept as a fallback | Worked in the test (64.2 s in about 20 s) |
| Beat timing | Word-level timestamps from a speech transcription, cut to ≤0.25 s | **Pace weights** from the script (words + 3 per sentence end + 1.5 per comma), scaled to the measured narration length, then adjusted to visible waveform pauses on the timeline | A browser agent cannot transcribe audio. On the test narration the weighted estimate landed within about 1.5 s of the real word positions (plain word counts: up to 2.1 s) |
| Clip length | Beat length + 0.1 s, rounded up | Beat length + 1 s, rounded up, 3–10 s | Covers the estimate's error; the excess is cut on the timeline |
| Video prompt | Continuity lock + "Shot n, a–b s" + "Audio: silence" + "Final frame" + `VIDEOEXPRESS COPY FIELD / L SECONDS / MULTI-SHOT` | One paragraph: opening-frame anchor, "Hard cut to…", a motion lock ("every cutout keeps its outline and nothing morphs"), "The clip ends on…", "No dialogue, no voices"; no timestamps or footer | 4.0 prompt guidance; A/B above |
| Content guards | None | One figure = "exactly one, the only person"; say which way a change goes; no modern vehicles in period scenes; one red object, other details black or mustard on purpose | Fixes for the defects seen in the test |
| Selected image | "The new image becomes the active image — nothing to attach" | The result strip advances on its own: click the beat's image right before Create Video and check the thumbnail | Seen in the test; Create Video animates whatever slide is selected |
| Concurrency | 5 jobs, submissions over the cap silently dropped, slot cycles | Submit and keep going; on "Please wait until your existing videos are generated…" retry after 60 s, 2 min, 4 min | 13 submissions back to back were accepted on dev; the wait message is the app's own signal |
| Image enhancer | Set OFF once | Re-checked right before every Create Image | Editing the prompt can tick it again |
| Length snapping | "about 0.04 s longer" | 4→4.46, 5→5.17, 6→6.58, 7→7.29, 8→8.71, 9→9.42, 10→10.13 s | Measured in the test |
| New project | Click New, confirm an empty timeline | Never overwrite: Save Project As with a new name (right away if a project is loaded, after the first clip if the editor is empty) | "Your project is empty." refuses Save Project As on an empty editor |
| Narration on the timeline | Import, add to the audio track | **Drag** the narration onto the lower track at 0 (Add to Timeline puts audio on the video track) | Seen in earlier runs and the test |
| Cutting | Trim every clip end to the next beat start | Per boundary: playhead on the target, Cut, right-click Delete the excess, Auto Align Clips; never late; last clip cut at the narration's right edge | Properties holds only volume and Resize and move changes the picture's size and position, so there is no numeric timing field |
| Delivery | Queue text as completion | Real status (exported, queued, saved, incomplete, blocked), ledger, checkpoints every five beats, resume block, troubleshooting table | Playbook house style |
| Runner advice | Named specific AI models and plans | Removed | Outdated; model names are not shared |

Unchanged: the collage look and four-part image prompt (scene, style block, palette law, closer with the exact label text), labels as exact capitals on paper carriers, Image Type Other with Creative mode on, silent Video Only clips, one beat per clip with two or three internal shots, the narration as the single authority for length, High/FullHD/mp4 export, no music, no sharing, no download.

### Not yet verified
- The production server (labels, voice list, the CloneVoice integration).
- The beat-cut procedure done fully by hand (playhead, Cut, Delete, Auto Align at every boundary) and how well an agent reads waveform pauses. The test placed its cuts on the timeline programmatically; the export's cuts landed within one frame of their targets.
- The pace-weight constants on other scripts, voices and languages (fitted on one 150-word script).
- The new guards and motion lock on fresh generations (the defects were seen before they were added).
- Vertical 9:16 end to end; films longer than 1 minute; a user's own script.

Evidence: the Great Stink dev run (`examples/the-great-stink-1858.md`).
