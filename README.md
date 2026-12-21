# VOX Style Video Workflow: VideoExpress 4.0 (v4.0.0-rc3)

**Give a story idea (or your own script) and get back a short explainer documentary in a hand-cut paper-collage look: torn paper, halftone cutouts, masking tape, rubber stamps and one hot red accent, animated in small stop-motion steps, with Tyler Brooks narration, exported as a finished video.**

Your AI agent does the rest inside [VideoExpress](https://app.videoexpress.ai/). It writes the script, makes the narration with the CloneVoice integration, splits the story into beats, makes one collage image and one silent animated clip per beat, assembles the timeline, cuts every beat to the narration and exports. No audits and no approval rounds for routine creative steps: one reply from you, one finished video back.

> **Status: release candidate (v4.0.0-rc3, 2026-12-21).** Rewritten for VideoExpress 4.0. Tested on the **dev server only** (`The Great Stink`, London 1858, 64.2 s, 11 beats; `The Great Molasses Flood`, Boston 1919, 200.28 s, 32 beats — **rc2** added the empty-start reveal rule after QA showed labels already visible on frame 0; **rc3** makes the reveal rule consistent and keeps labels with digits or symbols in the image). Production has not been checked yet. See [CHANGELOG.md](CHANGELOG.md) for what changed and what is not yet verified.

**Community page:** VOX Style Video Workflow (see [docs/community-entry.md](docs/community-entry.md))

## Quick start (3 minutes)

1. **Sign in** to https://app.videoexpress.ai/ and make sure your **CloneVoice account is connected in your profile** (you add the key yourself; the agent never types keys).
2. Open a **new chat that can control a browser** (details in [CHATGPT_SETUP.md](CHATGPT_SETUP.md) and [docs/troubleshooting.md](docs/troubleshooting.md)):
   - **ChatGPT desktop app, Mac or Windows (recommended for ChatGPT):** pick **Work** and use the app's **built-in browser**. First set **Settings → General → Permissions → Full access** and choose Full access in the chat's permissions menu. Without it the browser automation can't start. The prompt's first message walks you through this.
   - **ChatGPT web or mobile:** pick **Work** and ask ChatGPT to use its **cloud browser**. It has its own session, so you take over the browser to sign in to VideoExpress there.
   - **ChatGPT Project:** add [PLAYBOOK.md](PLAYBOOK.md) as a Project source and the short loader from [CHATGPT_SETUP.md](CHATGPT_SETUP.md) as the Project instructions.
   - **Codex with browser control:** open this repo and ask it to follow PLAYBOOK.md.
   - **Claude:** Claude in Chrome, or the Claude desktop app's built-in browser.
3. **Paste the short prompt** from [SYSTEM_PROMPT.md](SYSTEM_PROMPT.md) (everything below the line). It tells the AI to open the full [PLAYBOOK.md](PLAYBOOK.md) from this public repo in its browser. No GitHub login is needed. If the page comes back cut off, the AI loads the same playbook in four parts (see Files below).
4. **Answer the four questions** (or fill in the lines at the end of the prompt):

   | Question | Default |
   |---|---|
   | Idea/Script | A story, your own script, a genre ("surprise me" picks a story, "give me ideas" offers three) |
   | Narrator | Tyler Brooks, a calm, precise male documentary voice |
   | Ratio | Landscape 16:9; Vertical 9:16 is also supported |
   | Duration | 1 minute, up to 5 (with your own script the length follows the script) |

   Example: `Idea: the 1858 Great Stink of London. Narrator: default. Ratio: Landscape. Duration: 1 minute.`
5. **Wait.** The agent writes, narrates, makes every beat, assembles and cuts the timeline, saves the project under its own name and exports. It posts a short checkpoint at least every five beats and after the last clip, so a stopped session can be resumed. It ends with the film's real status. It does not download the video.

Routine creative and production steps need no approval from you. The agent comes back to you only if VideoExpress needs you to sign in, accept its one-time Terms, connect CloneVoice or top up credits, or if your AI assistant itself asks you to confirm an action or take over the browser. For those, take over, do it yourself and hand control back; never type a password or code into the chat. The agent never accepts terms, buys credits, upgrades, changes billing or turns on public sharing for you.

## How it works

| Stage | What the agent does in VideoExpress |
|---|---|
| Plan | Script at about 140 words per minute (or yours, verbatim), split into beats of 3.5–8 seconds at sentence and comma breaks, one visual idea per beat, a pace weight per beat |
| Narration | **Import Media → Text to Speech Integration → CloneVoice.ai**, category System, Tyler Brooks, generated once and never edited. Its length sets the film's length |
| Timing | Each beat's start is estimated from the script's pace weights and the measured narration length; each clip is requested one second longer than its beat |
| Images | One collage image per beat in **Create Video From Prompt**: Image Type Other, Creative mode on, enhancer off. Four-part prompt: scene, collage style, palette (one hot red accent), closer with the exact label text |
| Clips | The beat's image selected, then a silent clip (**Video Only**, 3–10 s) written as one paragraph with hard cuts and a stop-motion paper motion lock |
| Edit | Clips added in order, the narration dragged to the lower track at 0, every beat cut at its narration boundary (adjusted to visible pauses), the last clip cut at the narration's end |
| Save and export | **Save Project As** under a new name (never overwriting), **Export Video** (High, FullHD, mp4), then listed in **My Videos**. Not downloaded |
| Checkpoints | A ledger in the chat (beats, times, clip lengths, retries, cuts, export), posted at least every five beats and after the last clip |

## Files

| File | Use it for |
|---|---|
| [SYSTEM_PROMPT.md](SYSTEM_PROMPT.md) | **The prompt to paste.** Short, and loads PLAYBOOK.md from GitHub. Also what goes on the community page |
| [PLAYBOOK.md](PLAYBOOK.md) | **The full instructions** the AI reads from GitHub (or from a Project source). Its last line is the END OF PLAYBOOK marker. Edit this to update every user at once |
| `playbook/` part files | The same playbook in four parts, for when the full page comes back cut off: [part 1](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-1-rules-intake-plan.md) (Sections 0–2), [part 2](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-2-look-and-narration.md) (3–4), [part 3](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-3-timing-images-clips.md) (5–6), [part 4](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-4-edit-deliver-troubleshoot.md) (7–9) |
| [CHATGPT_SETUP.md](CHATGPT_SETUP.md) | **ChatGPT:** the four routes (desktop built-in browser, cloud browser, Project, Codex), the Full access setting, the Project loader and where each prompt goes |
| [PROMPT_COMPACT.md](PROMPT_COMPACT.md) | About 9,300 characters: a backup reference file next to PLAYBOOK.md in a Project, or a paste when GitHub is unreachable. Too long for Custom Instructions |
| [examples/the-great-stink-1858.md](examples/the-great-stink-1858.md) | A complete production, every prompt written out: "The Great Stink", Landscape, 1 minute, 11 beats |
| [skills/vox-style-video-workflow/](skills/vox-style-video-workflow/) | Agent Skill version with the VideoExpress UI map, the collage look and prompt guide, and the narration/timing/timeline guide |
| [AGENTS.md](AGENTS.md) / [CLAUDE.md](CLAUDE.md) | Auto-loaded by Codex / Claude Code: read the instructions, run nothing, do the work in the browser |
| [docs/troubleshooting.md](docs/troubleshooting.md) | How to run it in each assistant, plus symptom → fix |
| [docs/community-entry.md](docs/community-entry.md) | Copy-ready text for the DualUp community page |
| [CHANGELOG.md](CHANGELOG.md) | What changed from the previous workflow and what is not yet verified |
| [GITHUB_UPLOAD.md](GITHUB_UPLOAD.md) | How to put this version into the GitHub repo |

## Make a ChatGPT Project or Claude Project (optional)
Add [PLAYBOOK.md](PLAYBOOK.md) as a Project file (source) and put the short loader from [CHATGPT_SETUP.md](CHATGPT_SETUP.md) in the Project instructions. Then every new chat in the Project can read the full playbook and resume an unfinished production from its checkpoint. [PROMPT_COMPACT.md](PROMPT_COMPACT.md) can sit next to it as a backup file. Don't put either full prompt in ChatGPT's Custom Instructions. (Custom GPTs are being retired; use a Project instead.)

## Good to know
- Each image and video generation uses your VideoExpress credits. A 1-minute film is about 11 images plus 11 clips, the narration and a few retries; a 5-minute film is about five times that.
- The narration is generated once and never edited. The film ends exactly where the narration ends, so the final length can differ a little from the requested minutes.
- Pictures change with the narration at sentence and comma breaks. The break times are estimated from the script and adjusted to pauses visible on the timeline, so a cut can land a fraction of a second early; it is never meant to land late.
- Short labels (a date, a number, one word) come out readable; a longer label can be slightly garbled. Paper animation can still drift a little (a shape that changes, a small extra figure); the prompts guard against the failures seen in testing, but review the result before you publish.
- Exports stay in **My Videos** for up to 50 days. Nothing is ever shared to the public gallery.
- **Live checks.** The app steps, the look and the prompt form were checked in a full run on the VideoExpress **dev** server on 2026-12-21. A second dev run (The Great Molasses Flood, 3 minutes, 32 beats) made every beat cut by hand on the timeline. Not yet verified: the production server, Vertical 9:16 end to end, and the rc2/rc3 label-reveal rules on fresh generations. See [CHANGELOG.md](CHANGELOG.md).
