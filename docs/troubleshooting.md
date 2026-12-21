# Troubleshooting

## Why browser-only
This workflow is a prompt package, not software. Agents that try to run commands, scripts or tests in a sandbox crash their browser runtime. The only tool needed is the browser, and the AI makes everything inside the VideoExpress web app.

## How to run it so this never happens
Use a chat that can operate a browser, give it the short prompt from `SYSTEM_PROMPT.md`, and answer the four intake questions.

### ChatGPT desktop app, built-in browser (recommended for ChatGPT)
Mac or Windows. Settings → General → Permissions → **Full access**, then pick Full access in the chat's permissions menu. Pick **Work**, open the built-in browser, sign in to https://app.videoexpress.ai/, paste the prompt. Allow GitHub and VideoExpress when asked.

### ChatGPT web or mobile, cloud browser
Pick **Work** where available and ask for its cloud browser. It has its own session: take over the browser to sign in to VideoExpress, then hand control back.

### ChatGPT Project
Add `PLAYBOOK.md` as a Project source and the short loader from `CHATGPT_SETUP.md` as the Project instructions. Start each video as a new chat in the Project.

### Codex
Open the repo in a session with browser control and say: `Follow PLAYBOOK.md and make my VOX-style video.` `AGENTS.md` loads automatically.

### Claude
Claude in Chrome, or the Claude desktop app's built-in browser. `CLAUDE.md` loads in Claude Code.

### Compact version
When GitHub is unreachable, paste `PROMPT_COMPACT.md` (about 9,300 characters) into the chat, or attach it to a Project next to `PLAYBOOK.md`.

## Symptom → fix

### Setup and browser

| Symptom | Fix |
|---|---|
| "process launcher failed", "browser-control session exited" (ChatGPT) | Full access is off for this chat. Turn it on (Settings, then the chat's permissions menu), reply `done`; the AI continues from its last checkpoint. |
| ChatGPT sees the browser but clicks do nothing (Mac) | Allow Screen Recording and Accessibility for ChatGPT in System Settings → Privacy & Security, restart ChatGPT. |
| The playbook page comes back cut off (no END OF PLAYBOOK line) | Tell it to load the four part links listed at the top of `PLAYBOOK.md`, or attach `PLAYBOOK.md` to the chat. |
| It can't reach GitHub | Attach `PLAYBOOK.md` or `PROMPT_COMPACT.md` to the chat or Project and say: `Read the attached file and follow it.` |
| It stops to ask you something | If it is a sign-in, verification, Terms, disclaimer or platform confirmation, do that one action yourself and say: `Done. Continue from your last checkpoint.` |
| VideoExpress shows a sign-in page | Take over the browser, sign in yourself, hand control back. Never paste a password into the chat. |
| A session stopped partway | Paste the last checkpoint or resume block and say `Resume this production from the checkpoint.` It checks My AI Images, My AI Videos, My AI Audio, saved projects and My Videos before making anything again. |

### Narration

| Symptom | Fix |
|---|---|
| The narration panel asks for an API key, or Tyler Brooks isn't listed | Connect your CloneVoice account in your VideoExpress profile yourself (and export the voice in the CloneVoice app if needed). The AI never enters keys. |
| The narration autoplays after it is created | Normal; the AI pauses it. |
| A name is mispronounced in the narration | Tell the AI which word. It regenerates the whole narration once with the word respelled phonetically, then redoes the beat times and cuts. |
| The film is a few seconds longer or shorter than requested | Expected: the film is exactly as long as the locked narration. |

### Images and clips

| Symptom | Fix |
|---|---|
| The image doesn't look like paper collage (glossy, 3D, cartoon) | Image Type must be **Other** with Creative mode on and the image enhancer off; the prompt keeps all four parts (scene, style, palette, closer). Regenerate once. |
| Two red objects, or the red is on the wrong thing | Name the one red object in the scene and give other details black or mustard on purpose. Regenerate once. |
| A label, date or stamp is already on frame 0 and then reappears | Opening-frame contradiction. Either regenerate the opening image with empty tan paper where the label will land (no text yet) and press it in during the video, or keep the labeled image and remove arrival verbs (`slides in`, `drops`, `thumps down`, `appears`). |
| Something random turned red on a reveal beat | When the revealed label is the red accent, the image needs the reveal palette ("nothing in this image is red") and the video calls the label the only red. Regenerate the image once. |
| A label is garbled | Keep labels to one to three words in capitals on a paper carrier; regenerate once. If the video model garbles text during a reveal, switch that beat to a static-label image with no arrival verbs. |
| A modern car or sign in a historical scene | Add "no cars, no modern vehicles, no modern signs" and regenerate once. |
| A second copy of a person appears in a clip | Write "exactly one man, the only person in the picture" in the image and "he stays the only person; no copy of him appears" in the video prompt, then regenerate that clip once. |
| A clip does the opposite of the story (fills, closes or removes something) | State the direction of change and what stays ("the openings stay open and dark") and regenerate once. |
| A shape morphs into something else | The motion lock ("every cutout keeps its outline and nothing morphs") must be in the video prompt; keep the action to sliding, dropping, folding or stamping paper. Regenerate once. |
| A clip barely moves | Ask for a clearer paper action in each shot (a slide, a drop, a stamp) and regenerate once. |
| "Please wait until your existing videos are generated…" | Nothing was created. The AI keeps making images, then retries after 60 s, 2 min and 4 min; after four tries it marks the clip blocked and continues. |
| The wrong image went into a clip | The result strip advances on its own. The AI clicks the beat's image right before Create Video; ask it to redo that clip. |

### Edit and export

| Symptom | Fix |
|---|---|
| The narration landed on the video track | Undo, then drag the narration from **My AI Audio** onto the lower track at 0. |
| A picture changes a little before its words | Expected within about a second: cuts are estimated from the script and adjusted to pauses, and they are placed early rather than late. Ask the AI to move a specific cut if it bothers you. |
| A picture changes after its words have started | Ask the AI to redo that boundary: playhead at the start of the pause before those words, Cut, Delete, Auto Align. |
| Gaps between clips | Click **Auto Align Clips**. |
| The Delete key does nothing | Expected: right-click the clip → **Delete**. |
| Cut or delete removed the wrong thing | Click **Undo** in the timeline toolbar at once and redo the step. |
| The project looks different from what you saved | The editor keeps the last project loaded. The workflow always uses Save Project As with a new name before any other edit (after the first clip when the editor is empty); if an older project was changed by mistake, reopen it from **Open**. |
| The export isn't in My Videos yet | It can take a few minutes; reopen **My Videos**. If a Progress box shows, close it (never Stop). |
| You wanted a download | The AI doesn't download. Use the download icon next to the film in **My Videos**. |
