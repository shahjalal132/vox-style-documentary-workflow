# Narration, beat timing, timeline cuts and export

system prompt Sections 4, 5 and 7. Seen live on the VideoExpress dev server on 2026-12-21 unless marked "not verified".

## Narration (once, then locked)
- Import Media Text to Speech → Text to Speech Integration → CloneVoice.ai → Category **System** → Language **English** → **Tyler Brooks** (first one if listed twice) → Boost Similarity on → paste the whole script → **Import Speech** once. Saved to **My AI Audio** (64.2 s of speech took about 20 seconds). Pause any autoplay.
- API key missing or voice not listed: the user connects CloneVoice in their profile. Never enter keys. Fallback on request: make it in the CloneVoice app and import via My CloneVoice.ai Audio.
- Read the duration A from details or the timeline without playing it. A is the film's length.
- Never regenerate, cut, trim, stretch or speed up the narration. One whole regeneration only for a mispronounced name the user reports, respelled phonetically; then redo the beat times and cuts.
- About 140 words per minute (150 words → 64.2 s with Tyler Brooks).

## Beat times (no transcription needed)
- Pace weight per beat = words + 3 per sentence end (. ! ?) + 1.5 per comma, colon, semicolon or dash.
- W = sum of weights. Beat 1 starts at 0; each next beat starts at A × (earlier weights) ÷ W; the last ends at A. Round to 0.1 s.
- On the test script the estimate landed within about 1.5 s of the real word starts (plain word counts: up to 2.1 s). Not yet verified on other scripts or voices.
- Clip length = estimated beat length + 1 s, rounded up, 3–10 s. Split a beat whose estimate is over 9 s.
- Rendered lengths: 4 → 4.46, 5 → 5.17, 6 → 6.58, 7 → 7.29, 8 → 8.71, 9 → 9.42, 10 → 10.13 s.

## Timeline
1. My AI Videos → right-click each clip → **Add to Timeline** in beat order (appends to the upper track). Empty editor: **Save Project As** right after the first clip. **Auto Align Clips**.
2. **Drag** the narration from My AI Audio onto the lower track at 0 (Add to Timeline puts audio on the video track; if it does, Undo and drag). Save.
3. Per boundary, first to last:
   - Target = next beat's estimated start; zoom in; if a flat pause in the narration waveform lies within 1.5 s, use its middle. (Reading the waveform is not yet verified for agents.)
   - Never late: if the left clip ends before the target, the target becomes its end.
   - Click the ruler to set the playhead; read the time under the player. Select only the left clip, **Cut**, right-click the right piece → **Delete**, **Auto Align Clips**. Record the cut.
4. Last clip: playhead on the narration's right edge, Cut, Delete the excess.
5. Save after every five cuts and at the end. Never cut, move or trim the narration.
- Properties has only Volume and Resize and move changes the picture's frame, so there is no numeric timing field.
- In the test the cuts were placed programmatically and landed within one frame of their targets in the export. The full manual procedure (steps 3–4 at every boundary) is not yet verified.

## Save and export
- Save (the project has its own name) → **Export Video** → High / FullHD / mp4 → **Create**. In the test the export was listed in My Videos after about a minute (1920×1080, 64.25 s, stereo narration). Don't download.
