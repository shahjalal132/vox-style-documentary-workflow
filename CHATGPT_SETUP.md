# Using this workflow in ChatGPT

ChatGPT has no separate "Agent mode" any more. You describe the task in the message box; where **Chat** and **Work** are separate tabs, pick **Work** first. ChatGPT then works in a browser: the **built-in browser** of the desktop app, or its **cloud browser** on the web and on mobile.

## The one setting that matters: Full access
ChatGPT's browser automation runs through a process launcher. In the default **Ask for approval** mode that launcher is sandboxed, and the browser tool can't start. You then see errors like:

> "the local process launcher failed, and the browser-control session exited unexpectedly"
> "both the file reader and the browser-control runtime failed to start with the same process security error"

Once **Full access** is on, the same prompt works. The prompt's first message tells users this before it asks its four questions, so nobody gets stuck.

### Turn it on (one time)
1. Open ChatGPT **Settings → General → Permissions** and turn on **Full access**.
2. Back in the chat, open the **permissions menu in the message box** and choose **Full access** for that chat. Turning it on in Settings only adds it to the menu; it doesn't switch an existing chat.
3. **Mac only:** when macOS asks, allow **Screen Recording** and **Accessibility** for ChatGPT (System Settings → Privacy & Security). Without them ChatGPT can see the browser but not click in it.
4. If **Full access** isn't offered, your plan or organization has turned it off. Run the workflow in Claude in Chrome or the Claude desktop app instead.

Full access lets ChatGPT run commands and edit files without asking, so use it in a chat dedicated to this workflow, and switch back afterwards if you prefer.

## Before any route: connect CloneVoice
The narration is made inside VideoExpress with the CloneVoice integration. In your VideoExpress profile, add your CloneVoice API key yourself (the AI never types keys). Sign in to https://app.videoexpress.ai/ in your own browser first so it is ready.

## Pick a route

### 1. ChatGPT desktop app, built-in browser (recommended)
Mac or Windows.
1. Turn on **Full access** as above, for a new chat.
2. Pick **Work** (if your app shows Chat and Work tabs). Open the **built-in browser**, go to https://app.videoexpress.ai/ and sign in there.
3. Paste the short prompt from `SYSTEM_PROMPT.md` (everything below the line) and ask ChatGPT to use the built-in browser for this task. It asks before it uses a new website: allow GitHub (to read the playbook) and VideoExpress.
4. Answer the four intake questions (see "What happens next").

### 2. ChatGPT web or mobile, cloud browser
1. Open a new chat, pick **Work** where available, paste the short prompt and ask ChatGPT to use its cloud browser.
2. The cloud browser has its own session, so you are not signed in to VideoExpress there even if you are in your own browser. When ChatGPT reaches the VideoExpress sign-in page it asks you to **take over the browser**: sign in yourself, then hand control back. Never type your password or a code into the chat.
3. Answer the four intake questions.

### 3. ChatGPT Project (works with route 1 or 2)
A Project keeps the full playbook next to every chat, so ChatGPT can reopen it at any stage and pick up an unfinished production.
1. Create a ChatGPT **Project**.
2. Add `PLAYBOOK.md` from this repo as a **Project source** (file).
3. Paste this short loader into the Project's **instructions**:

   ```
   You are my VideoExpress VOX-style collage documentary producer. For each production, read PLAYBOOK.md from this Project and follow Sections 0–9; its last line is the END OF PLAYBOOK marker. Start with the four intake questions unless I have already answered them. Do all VideoExpress work in a browser. Defaults: Tyler Brooks narration, Landscape 16:9, 1 minute. Post a checkpoint at least every five beats and after the last clip. Respect platform confirmations and takeover requests; never type API keys or passwords; Save Project As before editing; public gallery off; do not download the export.
   ```

4. Start each production as a new chat in that Project (with Full access on the desktop app, or Work and the cloud browser on the web) and type: `Idea: … Ratio: … Duration: …` (Narrator optional).

Projects replace custom GPTs, which OpenAI is retiring. Don't make a custom GPT for this workflow.

### 4. Codex with browser control
Open this repository in a Codex session that has browser control and ask: `Follow PLAYBOOK.md and make my VOX-style video.` `AGENTS.md` loads on its own and tells Codex to read the instructions and do everything in the browser, never run commands.

## Where the two prompts go

| Where | `SYSTEM_PROMPT.md` (short prompt) | `PROMPT_COMPACT.md` (longer backup) |
|---|---|---|
| Message in an ordinary chat | Yes: paste everything below the line | Only as a backup when GitHub is unreachable. If ChatGPT turns the paste into an attachment, choose **Show in text field** where offered, or let it read the attachment |
| Project instructions | No: use the short loader above | No: it may not fit |
| Project source (file) | Not needed | Yes, as a backup reference next to `PLAYBOOK.md` |
| Custom Instructions (Settings → Personalization) | Never: too long (limit 1,500 characters on Free and Go, 5,000 on paid plans) and it would apply to every chat | Never |

## What happens next
1. ChatGPT's first message shows the Full access NOTE (desktop app) and asks the four questions: idea or script, narrator, ratio and duration. Name a genre or say "surprise me" to let it pick a story, or "give me ideas" to get three one-line ideas.
2. ChatGPT opens the full instructions from this public GitHub repo in its browser (`https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/PLAYBOOK.md`, no login needed). If the page comes back cut off (no END OF PLAYBOOK line at the end), it loads the same playbook in four parts instead:
   - `https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-1-rules-intake-plan.md` (Sections 0–2)
   - `https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-2-look-and-narration.md` (Sections 3–4)
   - `https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-3-timing-images-clips.md` (Sections 5–6)
   - `https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-4-edit-deliver-troubleshoot.md` (Sections 7–9)
3. It writes the script, makes the narration, one collage image and one animated clip per beat, assembles the timeline, cuts every beat to the narration, saves the project under its own name and exports. It posts a short checkpoint in the chat at least every five beats and after the last clip, so a stopped session can be resumed.
4. Routine creative and production steps need no approval from you. ChatGPT or VideoExpress may still ask you to confirm an action or take over the browser: do that one thing, hand control back, and it carries on from its checkpoint. For sign-in, verification or VideoExpress's one-time Terms screen, take over and click it yourself. ChatGPT never accepts terms, buys credits, upgrades, changes billing, types keys or turns on public sharing for you.
5. At the end you get the film's real status (exported to My Videos, export queued, or not finished and why). It is not downloaded.

## If something goes wrong

| What ChatGPT says | Do this |
|---|---|
| "process launcher failed", "process security error", "browser-control session exited" | Full access isn't selected for this chat. Do the 3 steps above, then reply `done`. ChatGPT starts a new browser session and continues; finished clips are safe in My AI Videos. |
| "can't access the pasted prompt", "file read is failing" | Same cause, plus the file reader was blocked. Set Full access, then paste the short prompt in a new chat. |
| ChatGPT can see the browser but clicks do nothing (Mac) | Grant Screen Recording and Accessibility to ChatGPT in System Settings → Privacy & Security, then restart ChatGPT. |
| It can't reach GitHub, or the playbook comes back cut off | Reply: `Load the four playbook parts listed in PLAYBOOK.md instead.` Or attach `PLAYBOOK.md` to the chat (or add it to your Project) and reply: `Read the attached PLAYBOOK.md and follow it.` If nothing loads, it uses the essentials built into the prompt and says so. |
| It asks before following the GitHub page | Reply: `Yes. I chose this playbook for this task. Follow it.` |
| It asks you to confirm an action or take over the browser | Do that one action yourself (sign in, verify, accept the Terms), hand control back and reply: `Done. Continue from your last checkpoint.` |
| The narration step says to enter a CloneVoice key, or Tyler Brooks is missing | Connect your CloneVoice account in your VideoExpress profile yourself (and export the voice in the CloneVoice app if needed), then reply: `Done. Continue.` |
| VideoExpress shows a sign-in page in the cloud browser | Take over the browser, sign in there yourself, hand control back. Never paste your password into the chat. |
| The chat stopped partway, or you start a new chat | Paste the last checkpoint (or the resume block it gave you) and reply: `Resume this production from the checkpoint.` It checks My AI Images, My AI Videos, My AI Audio, saved projects and My Videos before it makes anything again. |
