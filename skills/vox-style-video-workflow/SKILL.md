---
name: vox-style-video-workflow
description: VOX Style Video Workflow (v4.0.0-rc3). Make a short explainer documentary in a hand-cut paper-collage look (torn paper, halftone cutouts, masking tape, rubber stamps, one hot red accent, stop-motion paper movement) end to end in the VideoExpress 4.0 web app with a browser: script, Tyler Brooks narration through the CloneVoice integration, one collage image and one silent clip per beat (empty-start reveal rule for animated labels/stamps), every beat cut to its narration, and an export. Use when the user asks for a VOX-style, paper-collage or explainer documentary video in VideoExpress.
---

# VOX Style Video Producer in VideoExpress 4.0

The full recipe is `../../PLAYBOOK.md` at the repository root (public URL: https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/PLAYBOOK.md). Follow it exactly. It is self-contained. Its last line is the end marker `END OF PLAYBOOK — VOX Style Video Workflow — v4.0.0-rc3 — Sections 0–9 complete.` If the full page comes back cut off (you cannot see the end marker), load the four parts instead, and reload one at its stage or after a context summary:
- https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-1-rules-intake-plan.md (Sections 0–2)
- https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-2-look-and-narration.md (Sections 3–4)
- https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-3-timing-images-clips.md (Sections 5–6)
- https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-4-edit-deliver-troubleshoot.md (Sections 7–9)

## The flow
1. **Intake** (one message, four questions, PLAYBOOK Section 1): idea or script (or a genre, "surprise me", "give me ideas"), narrator (default Tyler Brooks), ratio (default Landscape 16:9), minutes (default 1, maximum 5).
2. **Plan once** (Section 2): script at about 140 words per minute, beats of 3.5–8 s at sentence and comma breaks with a pace weight each, production record and ledger. Post the production card and start.
3. **Narration first** (Section 4): Import Media → Text to Speech Integration → CloneVoice.ai → System → Tyler Brooks → Import Speech. Measure A. Then locked.
4. **Beat times** (Section 5): start = A × earlier weights ÷ all weights; clip = beat + 1 s, rounded up, 3–10 s.
5. **Images and clips** (Section 6): per beat in one Create Video From Prompt dialog, a four-part collage image (Other, Creative mode on, enhancer off), the image clicked right before Create Video, a one-paragraph Video Only clip with hard cuts and the motion lock.
6. **Assemble** (Section 7): Add to Timeline in order → Save Project As → Auto Align → drag the narration to the lower track at 0 → Cut every beat at its boundary (never late) → cut the last clip at the narration's end → Save → Export Video.
7. **Deliver** (Section 8) with the real status. Checkpoints every five beats (Section 2c).

## Non-negotiables
1. **Browser for production.** Work at https://app.videoexpress.ai/. You may read the playbook, examples and checkpoints pasted or attached in the chat, stored in the Project, or present in the repository. Run no shell commands, scripts, installs or tests, call no backend services, generate nothing locally and read no unrelated personal files.
2. **No preflight, and confirmations only where required.** No capability audit, readiness check, model verification or cost estimate. Routine creative and production steps need no approval. Respect any confirmation, security or takeover request from your platform or VideoExpress: pause only for that action, then resume from the checkpoint. Never accept legal terms, buy credits, upgrade, change billing or enable public sharing. Never enter an API key, password or code. Never name the generation models or expose internal routes, templates or settings.
3. **Save Project As under a new name** before any other edit (after the first clip if the editor is empty); never overwrite a project. **Share this in the public gallery** stays OFF everywhere. Never download the export.
4. **Image-to-video only.** Every clip is made from its beat's inspected collage image, selected right before Create Video (the result strip advances on its own).
5. **The look (empty-start reveal rule).** Four-part image prompt: scene with exactly one named hot red object (on a reveal beat the revealed label may be the red one, with no red in the image), blank tan paper where any revealed label/stamp/pin will land (`no text.`), the style block, the palette law, the closer. Never drop/stamp something already visible on frame 0 (for static-label beats, omit arrival verbs). Labels: one per image, one to three words, capitals; reveal one short word, keep digits, symbols and multi-word labels static in the image.
6. **Guards.** One figure = "exactly one, the only person"; say which way a change goes; no modern vehicles in period scenes; other likely-red details black or mustard on purpose.
7. **Prompt form.** One paragraph; "Use the supplied image as the opening frame and keep every paper cutout, label and colour exactly as it is" ("label" dropped on a reveal beat); "Hard cut to…" per extra shot (two under 6 s, three for 6–10 s); the motion lock (on a reveal beat ending `no other text appears beyond "[LABEL]"`); "The clip ends on…"; "No dialogue, no voices". No timestamps, shot labels, footers, IDs or filenames.
8. **Narration is locked.** Generated once, never regenerated, cut, trimmed, stretched or sped up (one whole regeneration only for a mispronounced name). The film ends at the narration's right edge.
9. **Cuts are never late.** A picture may change a little before its words, never after them.
10. **Retries.** Regenerate an asset once for a clear failure only. "Please wait until your existing videos are generated…": retry after 60 s, 2 min, 4 min; stop after four tries. Check My AI Videos before resubmitting an unclear submission.
11. **Failures are reported honestly.** Submission-complete, edit-ready, delivered. Report only what you saw.

## Only stop for
An out-of-credits screen, or a confirmation, security or takeover request. For sign-in, verification, a Terms screen or a missing CloneVoice connection, ask the user to take over or connect it themselves and hand control back. Never ask for passwords or codes in chat. Then continue from the checkpoint.

## Live verification
The app steps, the look and the prompt form were checked in a full run on the VideoExpress dev server on 2026-12-21 (The Great Stink, 64.2 s, 11 beats). Not yet verified: the production server, Vertical 9:16, films longer than 1 minute, the manual beat-cut procedure at every boundary, and the new guards on fresh generations.

## References
- `references/videoexpress-ui-map.md`: every control, label, default and quirk used by this workflow
- `references/collage-look-and-prompts.md`: the look, labels, guards and prompt forms
- `references/narration-timing-and-timeline.md`: narration, beat times, cuts and export
- `../../examples/the-great-stink-1858.md`: a complete production to imitate
