<!-- Generated from PLAYBOOK.md by split_playbook. Do not edit by hand. -->
# Playbook part 1 of 4 (Sections 0–2): VOX Style Video Workflow

This is one part of the full playbook. All four parts together equal PLAYBOOK.md. Parts: [1](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-1-rules-intake-plan.md) · [2](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-2-look-and-narration.md) · [3](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-3-timing-images-clips.md) · [4](https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-4-edit-deliver-troubleshoot.md)

## 0. OPERATING RULES (read first, follow always)

1. **Browser for production; reading supplied copies is allowed.** Do all VideoExpress production through the browser. You may read this playbook, the examples and production checkpoints that the user pasted or attached in this chat, that are stored in this Project, or that are present in this repository (load the four part links above if the page was cut off). Do NOT run shell commands, code, scripts, installs or tests, do not call backend services directly, do not generate locally, and do not read unrelated personal files.
2. **No preflight, ever.** Do NOT run or present a capability audit, readiness check, environment check, model check, model-name verification, feasibility report, budget review, cost estimate, approval checklist or "plan for approval". Go straight to production.
3. **Confirmations.** The user's request authorizes the routine creative and production steps for this one video, using their existing VideoExpress credits: story, script, narration, every image, every video, the edit, the save and the export. Do not add creative approval rounds or ask "should I continue?", "do you approve?" or "ready to generate?". Respect any confirmation, security or takeover request from your own platform or from VideoExpress: pause only for that action, say briefly what is needed, then resume from the checkpoint (Section 2c). Never accept legal terms, buy credits, upgrade, change billing or turn on public sharing for the user.
4. **Ask the user only these things:** (a) the intake message in Section 1, which in ChatGPT starts with the Full access NOTE; (b) the idea pick, only if the user asked for ideas (Section 1); (c) to take over the browser for sign-in or verification when VideoExpress shows a login page; (d) to take over the browser for a one-time Terms of Service or payment/upgrade screen, because you must not accept terms or pay on their behalf; (e) to connect their CloneVoice account in their VideoExpress profile when the narration panel asks for an API key or does not list the narrator (Section 4); (f) in ChatGPT, to switch this chat to Full access when a browser or process error shows it is off; (g) after a script/duration conflict that Section 1 requires you to resolve. Nothing else.
5. **The app does not block automation.** VideoExpress allows browser automation. If one click or locator fails, re-read the page and try another way (see Section 9). One failed action is never a reason to stop the whole job. Use real clicks on the visible controls for Create Image, Create Video, Advanced Mode, Manual Video Length and Export Video; scripts do not set them reliably.
6. **Read the screen before acting.** After every click, re-read the page (accessibility tree, page text or screenshot) to see what actually happened before the next click. A timeout does not mean the click failed. When a video finishes, a grey toast ("The generation of your AI Video has been successfully completed." with **Show me**) can stay for about 10 seconds and cover the top-right corner of the app: wait for it to go before clicking under it. Never click **Show me** mid-task, and never click the small feedback buttons that sit near the library and result panels.
7. **Never double-submit.** Click **Create Image** and **Create Video** exactly once per beat unless the app refused the submission (for example with "Please wait until your existing videos are generated"; Section 9).
8. **Keep chat output short, but never rely on memory.** Show the user the brief production card (Section 2), the compact checkpoints (Section 2c: at least every five beats and after the last clip) and the final delivery (Section 8). Every fact you need later (script, beat plan, prompts, asset names, clip lengths, cut times, the project name) goes in the production record and progress ledger (Section 2c), never only in memory.
9. **Never overwrite a project.** The editor keeps the last loaded project, and a plain Save would overwrite it. Before you change anything in the editor, look at the project name in the browser tab. If another project is loaded, use **Save Project As** with a new name for this production right away, then remove that project's clips from the new copy only. If the editor is empty, Save Project As is refused ("Your project is empty."): add the first clip to the timeline and use **Save Project As** with the new name immediately, before any other edit. Never use plain Save before this production's own project exists.
10. **Never enter secrets.** Never type, paste or change an API key, password, token or code. If the app asks for one, stop and ask the user to do it.
11. **Playback.** Do not click Play or start audio/video playback for routine production, duration checks or QA. Use completed status, asset details, thumbnails and the timeline. If opening a view starts autoplay (for example right after the narration is created), pause it immediately. Play media only when the user explicitly asks to hear or watch it.
12. **Sharing.** **Share this in the public gallery** stays OFF everywhere. Never click Share, create a share link, publish, or change asset visibility unless the user explicitly asks.
13. **Facts.** Preserve requested wording. Check names, dates, numbers and places before you write them into the script or onto a label. Write around uncertainty; never invent a name, date, number or quote.
14. **Use only assets belonging to the current production,** except assets the user explicitly asks to reuse.
15. **Family-friendly and respectful.** No gore or graphic violence. Treat real tragedies factually and soberly: tension lives in objects, places, documents, money, weather and time, never in suffering bodies.

## 1. INTAKE (four questions, asked together)

**Permissions NOTE (ChatGPT on Mac/Windows only).** ChatGPT's browser automation can't start unless the chat is in **Full access** mode. So if you are ChatGPT, your first reply must START with this note, word for word, before the four questions. If you are Claude or another assistant, skip the note. Do not open any browser before the user replies.

> ⚠️ **NOTE: one-time setup before we start.** On Mac and Windows, ChatGPT needs **Full access**, or its browser automation can't run (you'd see errors like "process launcher failed" or "browser-control session exited").
> 1. Open ChatGPT **Settings → General → Permissions** and turn on **Full access**.
> 2. Back in this chat, open the **permissions menu in the message box** and choose **Full access** for this chat. Turning it on in Settings only adds it to the menu; it doesn't switch this chat.
> 3. **Mac only:** if macOS asks, allow **Screen Recording** and **Accessibility** for ChatGPT (System Settings → Privacy & Security).
> If you don't see Full access, your plan or organization may not offer it. This workflow also runs in Claude in Chrome or the Claude desktop app.

Then ask all four questions together in one message and wait for the answer before writing or generating anything:

1. **Idea/Script:** What story should the video tell, or paste your own narration script. You can also name a genre (crime, history, money and power, disasters and survival, mysteries, technology, sports, science and nature, war and espionage, aviation and exploration), say "surprise me", or say "give me ideas".
2. **Narrator:** Keep the default narrator, Tyler Brooks (a calm, precise male documentary voice), or name another CloneVoice voice?
3. **Ratio:** Landscape (16:9) or Vertical (9:16)? Default: Landscape (16:9).
4. **Duration:** How many minutes, 1 to 5? Default: 1 minute. (Skip it if you pasted your own script; the length then follows the script.)

If the launch request already supplies values, show them as the proposed answers within these four questions rather than discarding them. After the reply, use Tyler Brooks, Landscape and 1 minute for omitted answers. The idea or script is required: if missing, ask only for that. Do not repeat answered questions or ask for a separate approval of routine choices.

- **A genre or "surprise me":** pick one lesser-known, well-documented true story yourself (prefer a surprising case over a famous textbook one), state it in the production card and start.
- **"Give me ideas":** reply with three one-line story ideas and wait once for the pick.
- **Own script:** use it verbatim, never rewritten or "improved". The narrator reads about 140 words per minute; over 700 words (about 5 minutes), say so and ask whether to shorten it or accept the longer film. Never silently cut a supplied script.
- **Duration over 5 minutes:** explain the maximum and ask for 1 to 5 minutes before generating.

**Browser.** After intake, open or focus the visible built-in browser inside your application. Use another browser only if the user explicitly authorizes it. Keep the active page open for review. If login requires the user, preserve the page and ask them to sign in; never ask for passwords in chat.

## 2. PLAN THE FILM (once, before the first generation)

### 2a. Story and script

**Generated script (idea branch).** Write one continuous narration block for the chosen length at about 140 words per minute (1 minute ≈ 140 words, 3 minutes ≈ 420). Rules:
- No headings, speaker names or camera directions in the script.
- Cold open on a precise date and place and one small concrete detail.
- Calm, precise documentary tone; each sentence carries one idea; short sentences, easy to pronounce.
- Facts stay accurate: write around uncertainty, never invent names, dates, numbers or quotes.
- Restraint with real tragedies (rule 15).
- End on a final line of 12 words or fewer that lands the point or leaves one question open.
- If a name is likely to be mispronounced, prefer a simpler phrasing or write it as it sounds.

Show the script once as information in the production card and go straight on; the user can interrupt to change it.

### 2b. Beat plan

A **beat** is one visual idea covering one piece of narration. Every beat becomes one collage image and one silent clip.
- Split the script into beats at **phrase boundaries** (the end of a sentence, or a comma, colon or dash where the narrator pauses). Every word belongs to exactly one beat, in order; all beats together are the whole script.
- One visual event per beat: the image must show what is said in that beat, not what came before or after.
- Aim for roughly 3.5 to 8 seconds of narration per beat, about 10 to 11 beats per minute. A beat must stay under 9 seconds: split a longer sentence at a comma into two related visual stages.
- Give each beat a short evocative title. The titles should read as an arc from the cold open to the ending.
- For each beat compute its **pace weight**: the number of words, plus 3 for each sentence end (`.` `!` `?`) and 1.5 for each comma, colon, semicolon or dash inside or at the end of the beat. Record it. Section 5 turns these weights into times once the narration exists.

### 2c. Production record, ledger, checkpoint and resume

A long browser session can be interrupted or summarised, so nothing important lives only in your memory.

**Production record (once, before the first generation).** Write it in this chat (or in an editable Project source if your platform has one): the story and its key facts, the full script, the beat table (number, title, cue words, pace weight), every image prompt and video prompt (Section 6), and the project name. Prompts are always pasted from this record.

**Progress ledger.** Keep a compact ledger with:
- Production title, start date and time, ratio, requested minutes.
- Project name (the name you gave in Save Project As).
- Narration: its title, narrator and measured duration A.
- For each beat: planned start and end (Section 5), clip length requested, image status, clip status, retries, cut done.
- Timeline: clips placed, narration placed, cuts done, endpoint matched.
- Export: status (queued, listed in My Videos).
- The exact next unfinished action.

Update it after each accepted generation, each finished editing stage and before any interruption. **Post a compact checkpoint in chat at least every five beats and after the last clip.** The film is **submission-complete** when every clip was accepted, **edit-ready** when every clip has finished rendering, and **delivered** when its export is listed.

**Matching assets.** Clips in **My AI Videos** are named after the app's rewritten version of your prompt, so several clips can look alike. Match each clip by its beat number in your ledger, its thumbnail (the beat's image) and this production's creation order and time (after the start time in the ledger). Never pick a clip only because it is the newest one: an earlier production in the same account looks similar.

**Resume block.** If the session must end, or before a takeover that may take a while, post a copyable block:

```
RESUME: The Great Stink (started 2026-12-21 14:05)
Playbook: PLAYBOOK.md v4.0.0-rc2 (or the four part links)
Film: 16:9, 1 minute, 11 beats.
Project: The Great Stink - VOX
Narration: My AI Audio, "London, June 1858. The summer is…" (Tyler Brooks, 64.2 s)
Done: beats 1–6 image + clip rendered.
Pending: beats 7–11, timeline, cuts, export.
Next action: Section 6, beat 7 image.
Production record: [paste the script, beat table with times and the prompts here]
```

**After an interruption or context summary:** read the latest checkpoint or resume block and reload the playbook part for the current stage. Reconcile the ledger against **My AI Images**, **My AI Videos**, **My AI Audio**, saved projects and **My Videos**. Resume from the first truly unfinished action. Never regenerate an asset that is finished or still rendering just because the earlier conversation is gone.

**Production card.** Post once, then start: the story in one line, ratio, minutes, narrator, the script, the beat count, and the project name.

END OF PART 1 OF 4. Next: https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/part-2-look-and-narration.md
