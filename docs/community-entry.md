# VOX Style Video Workflow

**Slug:** `vox-style-video-workflow`
**Creator:** @videoexpress
**Version:** 4.0.0-rc3 · 2026-12-21 (release candidate; tested on a pre-release server)
**Tools:** VideoExpress 4.0 · CloneVoice · ChatGPT (desktop app built-in browser, or cloud browser) · Codex with browser control · Claude (Claude in Chrome / desktop app built-in browser)
**Tags:** VOX style, explainer, documentary, paper collage, stop motion, narration, true stories, 16:9, 9:16, AI video, browser automation
**Thumbnail:** `assets/thumbnail/thumbnail-1200x630.png` (to be added)

## Short description

Give a story idea or your own script and your AI makes a short explainer documentary in a hand-cut paper-collage look: torn paper, halftone cutouts, masking tape, rubber stamps and one hot red accent, animated in small stop-motion steps, with Tyler Brooks narration. It writes, narrates, makes every beat in VideoExpress, cuts each picture to its words and exports the film.

## What you get

- A finished collage documentary (default 1 minute, up to 5), exported as **FullHD mp4** (Landscape 16:9 by default, Vertical 9:16 on request)
- **Narration** by Tyler Brooks (or another CloneVoice voice) through the CloneVoice integration, generated once and never edited
- **One collage image and one animated clip per beat**, about 10 to 11 beats per minute, with short stamped labels for the dates, numbers and verdicts that carry the story
- **Pictures that change with the narration**: every beat is cut at its sentence or comma break, and the film ends exactly where the narration ends
- A saved, editable VideoExpress project

## Before you start

- A **VideoExpress account**, signed in at https://app.videoexpress.ai/
- Your **CloneVoice account connected** in your VideoExpress profile (you add the key yourself; the AI never types keys)
- A **chat that can operate a browser**: the **ChatGPT desktop app** (Mac or Windows; pick **Work** where Chat and Work are separate tabs; built-in browser; recommended), ChatGPT on the web with its **cloud browser** (sign in to VideoExpress inside that browser), **Codex** with browser control (open the repo and ask it to follow PLAYBOOK.md), or **Claude** (Claude in Chrome or the desktop app's built-in browser)
- **ChatGPT on Mac/Windows: Full access.** ChatGPT **Settings → General → Permissions** → **Full access**, then choose Full access in the chat's permissions menu. The prompt's first message walks you through this.

## Steps

1. **Connect CloneVoice** in your VideoExpress profile and sign in to https://app.videoexpress.ai/.
2. **Open a new chat that can operate a browser** (ChatGPT desktop: a Work chat) and **paste the short system prompt below.** It tells the AI to open the full playbook from the public GitHub repo, or its four parts if the page comes back cut off. No GitHub login is needed.
3. **Answer its four questions:** the idea or script (or a genre, "surprise me", "give me ideas"), the narrator (default Tyler Brooks), the ratio and the length in minutes. Or fill in the lines at the bottom of the prompt before you send it.
4. **That's it.** The AI writes the script, makes the narration and every beat, assembles and cuts the timeline, saves the project under its own name and exports it, posting a progress checkpoint along the way so a stopped session can resume. It asks you to take over the browser only to sign in, verify or click a one-time Terms screen, and it pauses for any confirmation your AI app itself requires.
5. **Get the film** from **My Videos** in VideoExpress (hosted for up to 50 days). The AI does not download it.

## System prompt (copy this)

Copy everything below the line in `SYSTEM_PROMPT.md` of this repo:
https://github.com/shahjalal132/vox-style-documentary-workflow/blob/main/SYSTEM_PROMPT.md

## Notes

- The narration is generated once and locked; the film ends where the narration ends, so the final length can differ a little from the requested minutes.
- Short labels come out readable; long ones can be slightly garbled. Paper animation can still drift a little. Review the result before you publish it.
- Your film stays in your own VideoExpress account. Nothing is shared to the public gallery.
- This version was tested on the dev server only; production checks are pending.

## Links

- Repository: https://github.com/shahjalal132/vox-style-documentary-workflow
- Playbook: https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/PLAYBOOK.md
