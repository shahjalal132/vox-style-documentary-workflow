# VideoExpress UI map (4.0)

Controls and quirks used by the VOX Style Video workflow. Seen live on the VideoExpress **dev** server on 2026-12-19 and 2026-12-21 unless marked "not verified". Labels can differ slightly on production; read the page and use the visible label.

## Top bar
- **New**, **Open**, **Save** (with a small arrow menu holding **Save Project As** and **Export Project**), **Export Video**, **My Videos**, **My Purchases**, **Public Gallery**, **Workflows**.
- The project title appears in the browser tab ("Video Express - [project name]"). The editor keeps the last loaded project: **always Save Project As with a new name** before any other edit. An empty editor refuses it ("Your project is empty."), so then add the first clip and save immediately.
- **Save Project As** opens a "Save project" dialog with a Project name field and **Save**. A toast says "Project is successfully saved."
- **Export Video** opens a dialog: File name, Quality (High), Resolution (FullHD), Format (mp4), **Create**, **Close**. A toast says the movie creation is number N in the queue and will run in the background.
- **My Videos** lists exports (play, download, delete). A new export can take a few minutes to appear; reopening the dialog refreshes it. Hosted for up to 50 days.
- At narrower widths **New** and **Open** may sit in a menu at the top right (not verified on dev).
- Small feedback buttons (thumbs, "Good" / "Bad") can sit near the library and result panels. Never click them; a stray click sends feedback.
- A grey completion toast ("The generation of your AI Video has been successfully completed." with **Show me**) can cover the top-right corner for about 10 seconds. Never click **Show me** mid-task.

## Right sidebar
**Media Library**, **Create with AI**, **Import Media Text to Speech**, **Text Animations**, **Filters**, **Fast Cut**, captions and more.

## Create with AI → Create Video From Prompt (the generation dialog)
- Ratio buttons at the top: **Landscape 16:9** and **Vertical 9:16**. Click the chosen one first. Decline any popup offering to make a ratio your default.
- The dialog has a **Minimize** button in its header: minimise it to use the editor and restore it later with **Restore Create Video From Prompt** (bottom right); the result strip and options stay.
- Two prompt boxes: **Image Prompt** (left) and **Video and Audio Prompt** (right, with a "New Multi-Shot" badge).
- **Image Type** dropdown: Human, 2D, 3D, Photorealistic (Cinematic), Other. It is disabled while **Use Consistent Character** is on.
- Checkboxes: **Use Creative mode**, **Automatically enhance my image prompt**, **Use Consistent Character**, **Lipsync HD Video**, **Narration Video (Choose my Audio)**, **Share this in the public gallery**, **Advanced Mode**.
- **Advanced Mode** reveals: **Automatically enhance my video prompt**, **Video Only (No Sound)**, **Manual Video Length, sec** (a slider from 3 to 10 that appears when ticked). Turn these on with real clicks on the visible labels; a scripted tick does not reveal the panel.
- Buttons: **Enhance Prompt**, **Create Image**, **+ Consistent Character**, **Create Video**. Use real clicks and scroll the button into view first. **Create Video** is disabled until an image is selected.
- Footer: the last generation ID (with a copy icon) and **Close**.
- When Lipsync HD is on, the video prompt and Advanced Mode are disabled (not used in this workflow).

### Results strip
- Generated images appear in a slider above the prompts; it **auto-advances** every few seconds and to the newest image. The selected slide is the one used by **Create Video**: click the intended image right before submitting and check the selected thumbnail. The slide order is the order generated in the open dialog.
- With **Image Type Other** and **Creative mode ON** an image takes about 30–70 seconds.
- Hover an image for **Save Image** (to My AI Images), **Save character** (asks for a title, saves to My AI Characters) and **Save place**.

### Consistent character and reference
- Tick **Use Consistent Character** to show **Reference Photo 1** and an optional **Reference Photo 2**.
- Buttons under the slots: **Use Library**, **Use Character**, **Use Place**. **Use Character** opens a "Select Character" picker (sorted Newest, with a Search box); click a card and **Choose**. The thumbnail appears in Reference Photo 1.
- With a reference set, **Create Image** generates a consistent-character image.

### Submission results
- Creating a video shows a toast and records an ID in the footer. If the account is already running its limit the app refuses with "Please wait until your existing videos are generated…" and creates nothing. (On 2026-12-21 thirteen submissions in a row were accepted; on 2026-12-19 the limit was about three.)
- The app rewrites every image-to-video prompt; the clip's name in My AI Videos is that rewritten text ("Starting from the opening frame…", "The scene begins with…"), so clips are matched by thumbnail and order, not by your prompt.
- Finished clips appear in **Media Library → My AI Videos**. A new clip may not have its file for about a minute.
- Requested lengths come out snapped: 4 s → 4.46 s, 5 → 5.17, 6 → 6.58, 7 → 7.29, 8 → 8.71, 9 → 9.42, 10 → 10.13. Clips render in about 1–3 minutes; a new clip shows a progress ring in My AI Videos first.
- With **Video Only (No Sound)** the clip has no audio track.

## Import Media Text to Speech
- Tabs include Text to Speech (built-in voices) and **Text to Speech Integration → CloneVoice.ai**.
- CloneVoice panel: Category (Cloned, Designed, Public library, **System**), Language, a voice list (on dev Tyler Brooks appears twice; either works), **Boost Similarity v4.0 (Beta)** (on by default), the script box and **Import Speech**. A minute of speech took about 20 seconds. Only voices exported in the CloneVoice app appear. The panel notes if the API key is missing ("Please enter the API key in your user profile"): the user connects it, never the agent.
- Imported speech is saved to **My AI Audio** and may autoplay: pause it.

## Media Library
- Folders under My Media: Audio, Default, Images, **My AI Audio**, **My AI Characters**, **My AI Images**, **My AI Videos**, Videos. Double-click a folder to open it; the purple back arrow returns.
- Right-click a library clip: Play, Download, **Add to Timeline**, Details, Redesign, Fix Video, Voice Changer, Save Audio, Save Last Frame, Organize, Delete, Create work copy. (Download, Redesign, Fix Video and the others are not used in this workflow.)
- Library items carry numeric IDs; match clips by beat, thumbnail and creation order.
- Right-click → **Add to Timeline** appends a video clip after the last clip on the upper track. On an **audio** item it also lands on the video track: drag audio items onto the lower track instead.

## Timeline editor
- Toolbar: **Undo**, **Redo**, zoom out/in, buttons for add/insert, copy/paste, **Cut** (scissors).
- Per-track header: **Auto Align Clips** (`+|+` icon, tooltip "Auto Align Clips"), group, volume, visibility and a trash icon (not tested: it most likely deletes the whole track, so avoid it and delete single clips through the right-click menu).
- Right-click a timeline clip: Properties, Resize and move, Voice Changer, Save Audio, Separate Audio and Video, Transition In/Out/Between, Add voiceover, **Delete**. The **Delete** key does nothing: use right-click → Delete.
- **Properties** shows only a Volume slider. **Resize and move** ("Filters - Resize and move") changes the picture's size and position in the frame, not its timing. There is no numeric start or length field: cuts are made with the playhead, **Cut**, right-click **Delete** and **Auto Align Clips**.
- The narration's waveform is drawn in its clip on the lower track; zoom in to see pauses as flat stretches (reading them is not yet verified for agents).
- Audio dropped from the library can land at an arbitrary time: set and verify its start.
- The playhead time readout sits under the player.

## Not used in this workflow
Use Consistent Character, Use Character, Save character, Lipsync HD, Narration Video (Choose my Audio), Fix Video, Redesign, Save Place, Use Place, First Frame / Last Frame, Text To Video, Voice Changer, Stylize Character.
