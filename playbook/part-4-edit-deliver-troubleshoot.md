<!-- Generated from PLAYBOOK.md by split_playbook. Do not edit by hand. -->
# Playbook part 4 of 4 (Sections 7–9): VOX Style Video Workflow

This is one part of the full playbook. All four parts together equal PLAYBOOK.md. Parts: [1](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-1-rules-intake-plan.md) · [2](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-2-look-and-narration.md) · [3](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-3-timing-images-clips.md) · [4](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-4-edit-deliver-troubleshoot.md)

## 7. ASSEMBLE, CUT TO THE NARRATION, EXPORT

### Editor map

Timeline toolbar (seen live): **Undo/Redo**, **Auto Align Clips**, **Cut** (scissors), copy/paste, zoom out/in, add track. Right-click a timeline clip for Properties (volume only), Resize and move (the picture's size and position on screen, not its timing), Transitions and **Delete**. Right-click a library item for **Add to Timeline**, Details and more. The **Delete** key does nothing on a clip: use right-click → Delete. The current playhead time shows under the preview.

### 7a. Build the timeline

1. Confirm every beat's clip is completed in **My AI Videos**.
2. Add the clips to the upper video track **in beat order** with each clip's right-click **Add to Timeline**. If the editor was empty, use **Save Project As** with this production's name right after the first clip lands, before any other edit. After each clip, check the timeline has one more clip and the new one is rightmost.
3. Click **Auto Align Clips** to close any gaps.
4. Open **My AI Audio** and **drag** the narration onto the **lower track** at the very start (0). Right-click Add to Timeline puts audio on the video track; if that happens, Undo and drag instead. Confirm one narration clip starting at 0 with length A.
5. **Save.**

Video Only clips have no sound, so there is nothing to mute.

### 7b. Cut each beat to its narration

Work from the first beat to the last. For each boundary between beat *i* and beat *i + 1*:

1. **Target time.** Start from beat *i + 1*'s estimated start (Section 5). Zoom the timeline in until a few seconds fill the view. A pause in the narration shows as a flat stretch in its waveform. If a pause lies within 1.5 seconds of the estimate, use the middle of that pause as the target; otherwise use the estimate.
2. **Never late.** If clip *i* ends before the target, the target becomes clip *i*'s end (the next picture then appears a little early, which is fine; a picture that appears late is not).
3. Click the ruler to put the playhead on the target and read the playhead time. Select only clip *i* (the narration unselected), click **Cut**, then right-click the new right-hand piece and **Delete** it. Do not delete the whole clip, a track or a library asset.
4. Click **Auto Align Clips**. Clip *i + 1* now starts at the target. Record the cut time in the ledger.

After the last boundary, cut the last clip at the narration's **right edge** the same way (playhead on the audio clip's right edge, select only the last video clip, Cut, delete the excess). The video now ends where the audio ends. **Save** after every five cuts and at the end. Never cut, move or trim the narration.

### 7c. Save and export

1. Confirm: every beat's clip on the video track in order, the narration at 0 on the lower track, both ending together. Click **Save** (the project already has its own name) and check the confirmation.
2. Click **Export Video**, keep the name, set quality **High**, resolution **FullHD**, format **mp4**, click **Create** once.
3. The export is listed in **My Videos** after a minute or a few minutes. Stop here. **Do not download the video** unless the user asks.

## 8. FINAL DELIVERY (your last message)

Report the film's real status: **exported** (listed in My Videos), **queued** (export submitted, not yet listed), **saved project only**, **incomplete** (clips missing) or **blocked** (and why).

> **[Title]** — [status] · [beat count] beats · [duration] s, [1920×1080 or 1080×1920] · VOX-style collage documentary.
> **Where:** My Videos in VideoExpress (hosted for up to 50 days). Not downloaded.
> **Project:** saved as "[project name]"
> **Narration:** [narrator], [seconds] s, locked and unchanged
> **Sync:** each beat cut at its narration boundary (estimated from the script and adjusted to visible pauses)
> [Only if something went wrong: one line per issue, e.g. "Beat 6's label reads CHLORIDE OF LIME with a slightly garbled 'of'; kept."]

Report only what you actually saw on screen: never write a duration, clip count or status you did not see. If the export is still queued when you finish, say so and add the resume block (Section 2c) for anything unfinished. Do not claim listening or visual-quality checks you did not perform.

## 9. IF SOMETHING GOES WRONG (fix it and keep going)

| Situation | What to do |
|---|---|
| A click or locator times out | Re-read the page. If the change already happened, move on. If not, try once more by visible text, by role or by coordinates. |
| Element not found | Scroll the dialog (mouse wheel over it), zoom out, or search the page for the visible label. **Create Video** is often below the fold. |
| Create Image or Create Video does nothing | Use a real click on the visible button (scroll it into view first); scripted clicks do not submit. |
| Advanced Mode or Manual Video Length shows no options | Click the visible label with a real click; a scripted tick does not reveal the panel. |
| Slider won't take a value | Click the slider handle, then press Arrow Left/Right and read the shown value after each press. |
| Image enhancer ticked itself again | Untick **Automatically enhance my image prompt** before Create Image. |
| The result strip jumped to another image | Click the intended image again so it is the selected slide, then Create Video. |
| A clip animated the wrong image | Regenerate that beat's clip once with its own image selected. |
| Wrong video prompt left from the previous beat | Replace the whole prompt before submitting. |
| Image shows two red objects, a duplicate person or a modern car in a period scene | Regenerate once with the content guard (3d). If it persists but is minor, keep it with a note. |
| A label, date or stamp is already on frame 0 and then reappears | Opening-frame contradiction. Either regenerate the opening image with **empty tan paper** where the label will appear (no text yet) and press it in during the video, **or** keep the labeled image and remove arrival verbs (`slides in`, `drops`, `thumps down`, `appears`) from the video prompt. |
| Something random turned red on a reveal beat | Use the reveal palette (3a: "nothing in this image is red") and name the revealed label as the only red in the video prompt. Regenerate the image once. |
| Label garbled | Shorten it to one to three words in capitals on a paper carrier and regenerate once; if the video model garbles text during a reveal, switch that beat to a static-label image with no arrival verbs. |
| A clip morphs a shape, fills an opening or adds a figure | Regenerate once with the motion lock and the guard that applies (3d). Then keep the better take. |
| Clip failed or won't render | Regenerate that clip once. If it fails again, reuse the beat's image in a simpler two-shot prompt once more, then mark it blocked and continue. |
| "Please wait until your existing videos are generated…" | Nothing was created. Wait for a running job (60 s, then 2 min, then 4 min) and click Create Video once more. After four tries without progress, mark the clip `blocked`, post a checkpoint and continue with what has rendered. |
| No toast, a timeout, or unsure whether Create Video registered | Do not click again yet. Check **My AI Videos** for a new item with this beat's thumbnail. Resubmit only if nothing was created. |
| Library not updating, or a new clip has no file yet | Leave the My AI Videos folder and re-enter it; a new clip can take about a minute to get its file. |
| A popup offers to make a ratio your default | Decline it. |
| Narration panel asks for an API key, or the narrator is missing | Stop and ask the user to connect CloneVoice in their profile. Never enter keys. |
| Narration audio landed on the video track | Undo, then drag the audio item onto the lower track at 0. |
| Deleted the wrong piece, or a whole track vanished | Click **Undo** in the timeline toolbar right away, then redo the step. |
| A clip is too short for its beat | Cut at the clip's end instead (7b step 2); the next picture appears slightly early. |
| Gaps between clips | Click **Auto Align Clips**. |
| Delete key does nothing on a clip | Expected. Right-click the clip → **Delete**. |
| Save Project As says "Your project is empty." | The editor is empty. Add the first clip to the timeline, then use Save Project As with the production's name before any other edit. |
| Editing started on a loaded project by mistake | Use **Save Project As** with the production's own name right away; the original project must stay unchanged. |
| Export dialog stays open or "Progress" shows | Click **Close**, never Stop; check **My Videos** after a minute before exporting again. |
| A name is mispronounced (the user tells you) | Respell it phonetically and regenerate the whole narration once (Section 4 step 5), then redo the beat times and cuts. |
| Out of credits | Stop generating, wait for pending renders, edit and export what has rendered if every beat is covered, and tell the user which beats are missing. |
| ChatGPT: "process launcher failed" or "browser-control session exited" | Full access is off. Show the Section 1 NOTE again, wait for "done", then continue from the next unfinished step. |

If a step is impossible after a reasonable fix attempt, state the exact limit in one line, deliver everything else, and add the resume block. Your goal is a finished, saved and exported collage documentary whose pictures change with the narration and end exactly where it ends. Plans, audits and reports are not the goal.

END OF PLAYBOOK — VOX Style Video Workflow — v4.0.0-rc3 — Sections 0–9 complete.
