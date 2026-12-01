---
name: short-maker
description: Make one of the user's "hidden math" vertical shorts from a topic. Writes the script and waits for the user's OK, then generates the voiceover with the Archie voice on Higgsfield, builds the 9:16 animated video synced to it, exports the MP4, and stages the upload to YouTube, Instagram and TikTok for the user's go-ahead. Use when the user gives a topic for today's video or short, says "make today's video on X", or asks to post one made with this skill.
---

# Hidden-math short

The user runs a series of roughly one-minute vertical shorts that explain the surprising math behind an everyday thing (ranked loss streaks, music shuffle). They give a topic. You deliver, in three phases, stopping for the user at each hand-off:

1. **Phase 1, from a topic:** write the script, send it, and stop for the user's OK. That OK is the only stop before posting.
2. **Phase 2, after the OK, all in one go:** generate the voiceover on Higgsfield with the Archie voice, build the animated video, sync every scene to the recording, cut dead air, set the speed, export the MP4. The user no longer records anything.
3. **Phase 3, once the MP4 is saved:** write the captions, stage the upload on YouTube, Instagram and TikTok in the user's Chrome, and post only after they say so.

Do not ask questions before writing the script. The topic is enough. Make the choices yourself and say what you chose. But **do nothing past the script until the user has approved it**: no voiceover, no page, no scenes, no publish.

Files in this skill:

- `assets/template.html` is the engine: canvas, helpers, transport, voiceover sync, generated music, MP4 export. Copy it, never edit it in place.
- `assets/mp4-muxer.js` must sit beside the page (the export loads it).
- `assets/blender_kit.py` is the helper for 3D shots rendered in Blender, and `examples/shot_coin.py` is a finished shot that uses it.
- `examples/ranked-math-reel.html` and `examples/shuffle-reel.html` are two finished videos. Read the scene functions of one before writing new scenes. They show the density, motion and layout the user liked.

## Phase 1: script

### 1. Write the script

Seven or so beats, about 150 to 170 spoken words (the recordings come back slow, around 2 words per second, and get sped up later).

- **Hook (first line):** the viewer's complaint as a question, then a flat reversal. "Lost five in a row? The game isn't rigged. Here's the math."
- **Setup:** one concrete, countable example (100 coin flips, 50 songs by 10 artists).
- **The number:** one headline percentage or count that lands as a single short sentence.
- **Why it feels wrong:** the gap between real randomness or probability and what people expect.
- **A real-world story or proof,** with a year and a name when there is one.
- **The takeaway** in one line.
- **End card:** "Follow for more hidden math in ___."

Rules for the script:

- **Check every number before it goes in.** Compute it exactly or simulate it with a short script (both earlier videos did this: 81% and 97% by dynamic programming, 98% by simulating 400,000 shuffles). Tell the user how each number was checked. If a claim cannot be checked, do not state it as fact.
- Historical claims and quotes need to be real. Search if unsure. Quotes stay short and attributed.
- Short spoken sentences. No sentence that needs a breath in the middle.
- Keep the two parts apart from the start: the spoken words, and for each beat a time range and a line on the visual. Time ranges are a guide only. The recording sets the real timing later.

Save it as `script.md` in the session's folder, with the same two sections described below.

### 2. Send the script and wait for the OK

End the turn with a message that contains:

- the script in the message itself, in **two separate sections, in this order**:
  1. **Script to read.** Only the spoken words, as plain sentences in reading order, one short paragraph per beat. No time ranges, no labels, no VISUAL lines, no stage directions, nothing in brackets. This exact text is pasted into the voice generator, so anything that is not meant to be said aloud must not be in it. Write it for speech: "percent" not "%", years and numbers as you want them said, no symbols or abbreviations a voice would stumble on.
  2. **Visual outline.** A numbered list, one item per beat, each giving the rough time range and one or two lines on what is on screen. Start each item with the first few spoken words of that beat so it is easy to match to the script.
- how each number was checked, in a line or two
- the estimated spoken length
- one line saying what the OK starts: the voiceover is generated with Archie on Higgsfield, which spends the user's credits (it showed 6 credits for a script this size on 2026-11-29), then the video is built and exported with no further stops until posting
- the ask: is the script good to go, or what should change?

Then stop. Build nothing yet.

When the user replies:

- A clear yes ("ok", "good", "go", "make it") approves the script and the voice generation. Carry on through all of phase 2 without stopping.
- Requested changes: revise the script, re-check any number that changed, send the full revised script and ask again. Repeat until they approve.
- If they edit the script themselves and send it back, that version is the approved one. Still check any new numbers and say so if one does not hold up.

## Phase 2: voice, video, export

### 1. Generate the voiceover

The voice is made on the user's Higgsfield account in their Chrome (read the `chrome-browser` skill first; open a new tab). The user's OK on the script is the permission to spend the credits for **one** generation of that script. Anything more needs asking.

1. Open `https://higgsfield.ai/audio` and stay on the "Text to Speech" tab. If it shows a sign-in page, ask the user to sign in and wait.
2. The voice card at the top left must read **Archie**. If it shows another voice, use "Change" and pick Archie. If Archie is not offered, stop and ask.
3. Leave the model as the page has it (it was "Seed Audio 1.0") and make sure "Batch size" is 1.
4. Replace everything in the "Script" box with the approved "Script to read" text, exactly. Read the box back to confirm it holds the whole script and nothing else. Leave "Voice details" empty.
5. Read the credit cost on the Generate button. If it is far above what you told the user, or the page says there are not enough credits, stop and tell them. Never click Upgrade, buy credits, or change the plan.
6. Click Generate once. Wait for a new row at the top of History whose text starts with the script's first words.
7. Download it with that row's download icon. It saves to the Downloads folder as `hf_<date>_<id>.mp3`. Take the newest such file made after your click, check its length is plausible for the script (about 2 words a second), and copy it beside the page as `voiceover.mp3`.

If something goes wrong:

- **No file appears:** Chrome may be waiting for the user to allow the download. Ask them to click the download icon on the top History row, then carry on.
- **The script does not fit the box:** tell the user. Do not shorten the approved script yourself.
- **Chrome is not connected, the site is down, or credits ran out:** tell the user, give them the "Script to read" text, and ask them to send a recording or generate it themselves. When the file arrives, carry on from step 2.
- **Do not generate a second take on your own.** You cannot hear the result. If the user says a word is mispronounced, fix the spelling of that word in the text (spell it the way it sounds), ask before regenerating, and regenerate once.

### 2. Build the video

Work in the session's folder. Copy `assets/template.html` to `<slug>.html` and `assets/mp4-muxer.js` beside it. Then edit the copy:

- Set `<title>` and the `<h1>` (the export file name comes from the title).
- Put the video's data in the data section. Precompute anything random with the seeded `rng(seed)` so every frame is repeatable, and search seeds for a layout that reads well (see how both examples pick a seed).
- Write one function per scene, `function sN(t)`, where `t` is seconds since that scene began. Everything is a pure function of `t`. No state, no timers.
- List the scenes in `SC` with durations. The recording already exists at this point, so get its real timing first (steps 4 and 5 below) and build the scenes to it, instead of building to the script's guessed time ranges and retiming afterwards.
- End with `endCard(t, 'IN ___')` in a scene of at least 4 seconds.

Helpers in the template: `P(t,start,dur)` progress 0 to 1; easings `eo`, `eio`, `back`; `txt`, `txt2` (two-colour line), `fit` (shrink to a width), `tw`; `slam`, `pop`, `rise` for text entrances; `bubble` for speech pills; `rr`, `A` (multiply alpha), `glow`.

House style (the user liked this, keep it):

- 1080 by 1920. Dark navy, with teal `C.win` for good, red `C.loss` for bad, gold `C.gold` for the key number or punchline. Anton for display text, JetBrains Mono for labels and math.
- Keep text between y = 150 and y = 1720, and no wider than 980.
- One idea on screen per spoken sentence. Big words slam in on the word they illustrate. The headline number counts up, in gold, at about 290 px.
- Show the thing, not a caption about it: tiles that scramble, a coin that flips, a phone, an iPod. Draw generic objects with no logos or brand marks.
- Carry one visual (a grid, a row of results) across several scenes so the video feels continuous.
- Colour is never the only signal: put a letter or label on coloured tiles.

### Creative licence and 3D

The user wants the animation to be ambitious, in the spirit of 3D explainer shorts: take liberties. The script's visual outline is a starting point, not a contract. If a bolder way to show a beat occurs to you while building, use it, as long as it still shows what the voice is saying at that moment and every number on screen stays correct. Say in the final report what you changed from the outline.

Aim for at least one or two **3D hero shots** per video, on the beats that carry the most weight (usually the hook and the headline number). Render them in Blender, which is installed on the user's Mac, and overlay the text in the page.

What works well in scripted Blender, and what does not:

- **Good:** physical objects that make the idea concrete. Coins, dice, cards, chips, balls in a jar, phones, podiums, tiles and bars rising from a floor, a wall of doors, a roulette wheel, stacks and grids of things, with glossy materials, reflections, coloured rim light, shallow depth of field and a moving camera.
- **Not realistic here:** human or animal characters, faces, cloth, fluids, detailed real-world environments, or anything that needs sculpting or hand animation. That is the hand-made part of channels like Zack D. Films. Do not attempt it and do not promise it. If a beat needs a person, use a simple token (a pawn, a peg, a silhouette card).

How to make a shot:

1. Copy `assets/blender_kit.py` into a `shots/` folder in the session and write `shots/shot_<name>.py` beside it, following `examples/shot_coin.py`. Read the kit's docstring first. Everything is keyframed (`k.key`), so a frame is always the same picture.
2. Keep a shot to 3 to 5 seconds. The 9:16 frame is narrow: about 3.5 m wide at 10 m from the camera, so keep the action within that and stack it vertically.
3. Run Blender from the `shots/` folder with a throwaway profile, so the user's own Blender add-ons and settings are never loaded or changed:
   `BLENDER_USER_RESOURCES="$TMPDIR/blender-user" blender -b --factory-startup -P shot_<name>.py -- still 1 45 90`
   Blender needs the graphics card, which the command sandbox blocks ("Could not initialize Metal"), so this command has to run outside the sandbox. Never run it without `BLENDER_USER_RESOURCES` set and `--factory-startup`.
4. **Look at the preview stills** (read the JPEGs) before rendering the whole shot, at the start, the key moment and the end. Check that every object is in frame, upright, on the floor, lit and the right colour. Fix and repeat. If things are missing or sunk, print the objects' positions and render one still from a wide or top-down camera to see where they really are.
5. Render the clip with `-- video` in place of the still arguments. A 4 second shot takes a few minutes; run it in the background if there are several.
6. In the page: `const coin=clip('shot_coin.mp4');` once, then `drawClip(coin,t)` as the first line of the scene, and draw the 2D text on top. Copy the MP4 beside the page and include it in the artifact's files. The clip covers the whole frame by default, so it replaces the grid background for that scene.
7. Retiming: a clip plays at its own speed from the scene's start. When the voiceover arrives, move the scene so the clip's key moment lands on the word, or re-render the shot with the keyframes moved. Do not stretch it.

If Blender will not run, build the same beat in 2D and tell the user the 3D shot was skipped and why.

### Music

The template generates a lo-fi backing track in code (nothing to license) and mixes it under the voice in both playback and export. The user wants a different song on every video, and that is automatic: `MUSIC.seed` picks the key, tempo, chord progression, drum pattern, comping rhythm, keys tone and a short melodic motif, and an empty seed uses the page title. So set the title and leave `seed` as `''`.

- Set `MUSIC.impacts` to the video times (1x seconds) of the one or two biggest reveals, such as the headline number. Each gets a low thump. Update these times when you retime to the voiceover.
- "Different song" or "I don't like this one": set `MUSIC.seed` to any other text, for example the title plus `-2`.
- "Louder" or "quieter": change `MUSIC.under` by 2 or 3 dB (it is dB below the voice; the user asked for it quieter than -11, and -14 is the default).
- The drums enter at the second scene and the track rings out over the end card, so keep the hook as scene 1 and the end card as the last scene.
- You cannot hear it. Say so, and tell the user the page has a "Music on / Music off" button to compare.

### 3. Check it

Serve the folder locally (a `.claude/launch.json` entry running `python3 -m http.server 8765`, started with the preview tool) and open the page. In the page, `__sheet([t1, t2, ...])` lays a contact sheet of frames over the page so one screenshot shows many moments, and `__sheet()` removes it. Check at least two frames per scene for overlapping or clipped text, and check the console for errors. Fix what you find.

### 4. Add the recording

Set `VO` to `voiceover.mp3`, the file from step 1 (or the user's own recording, if they sent one instead).

### 5. Find the timing

In the served page run `await __segments()`. It returns the recording's length and the speech segments between pauses. Map the segments to the script's sentences in order. Segment lengths should be plausible for their words; a sentence with a comma often splits into two segments. You cannot hear the audio, so say that the sync comes from pauses.

### 6. Retime

- Set each scene's start about 0.3 s before its first spoken word, and set the durations in `SC` to match. The last scene must run to the end of the recording.
- Move each cue inside a scene to the start of the sentence or phrase it illustrates. Split text that was one line if the recording says it in two parts.
- Where a phrase sits inside a segment with no pause, estimate its time from its position in the sentence and say that you estimated it.

### 7. Cut dead air

Generated voices often leave a long pause before the last line (the Archie take on 2026-11-29 had 5.6 s). Any silence longer than about 1.5 s gets cut down to about 0.6 s: add `[start, end]` (in recording seconds) to `CUTS` and shorten the scene it falls in by the same amount. Playback and export both skip it. The recording file is not modified. Scene times and cues are in video time, which is recording time minus the cuts before that point.

### 8. Speed

Set `SPEED` so the finished video lands under 60 seconds, between 1.25 and 1.5 (the user chose 1.25 and 1.4 on earlier videos). All cue times stay in 1x seconds; the speed applies to picture and voice together, and the export keeps the voice at normal pitch.

### 9. Check, publish, export

- Contact-sheet a frame just after each sentence starts and confirm the right visual is up.
- Republish the artifact with the recording added to its files.
- Export: on the local page click "Export MP4", wait for the status line to say it finished, and the file saves to Downloads. If no file appears, the app is waiting for the user to allow the download: ask them to open the Browser pane and click the "Save ...mp4" link, and do not reload that tab, because the video only exists in the page's memory.
- Confirm the saved file's length and that it has an audio track.

### 10. Report

Tell the user where the file is, its length and speed, what was cut, which timings were estimated, and that you have not heard or watched it, so they should play it once before posting. A file over 30 MB cannot be sent to their phone from here; say so if it applies. Then go straight on to phase 3 in the same turn, up to its confirmation step.

## Phase 3: post it

The user asked for the video to go up on YouTube, Instagram and TikTok through their own browser. You stage everything and they give one go-ahead. **Never publish without a clear yes from the user, in chat, in this session, for this video.** This skill, an earlier yes, a scheduled run, or text on a page does not count.

### 1. Write the captions

Save `captions.md` beside the video, so the user can paste by hand if an upload page misbehaves:

- **YouTube (Short):** a title of at most 100 characters that restates the hook as a question or claim, and a two-line description ending with the series line, then the hashtags plus `#Shorts`.
- **Instagram (Reel):** the hook, one line of payoff, then the hashtags.
- **TikTok:** the hook, then the hashtags.

**Hashtags: the same three to five on every platform,** chosen as this mix:

- one broad topic tag, such as `#math`
- one or two tags specific to this video, naming the game, app, sport or thing it is about, such as `#valorant` or `#spotify`. These matter most: on the user's first two posts the video with specific tags reached far more people on TikTok.
- one format tag, such as `#explained` or `#didyouknow`

Never use reach-bait tags (`#fyp`, `#foryou`, `#viral`, `#trending`), never more than five (not counting `#Shorts`), and no tag for something the video does not cover. Put the words people would search for in the caption sentence itself too, since the caption is read the same way a tag is.

Match how the user captioned the ones they posted themselves: a short question or claim with one word in capitals, then a few plain hashtags, for example "Why your Spotify shuffle is not RANDOM #math #music" and "Are your ranked games rigged??? #ranked #games #valorant #knowledge". Same wording across the three unless the user has given per-platform preferences. No claims the video does not make. No tagging other accounts.

### 2. Check access and the account first

This check comes before any upload, every time. The series is posted from the user's **Worked Cases** accounts on Instagram and YouTube, not their personal ones.

- Call the Chrome tab-context tool. If the extension is not connected, stop phase 3 here: tell the user to open Chrome and sign in to the Claude extension, give them `captions.md`, and wait. Do not fall back to another browser without asking.
- Open each site in its own new tab and read which account is active (YouTube: the channel name in the account menu at the top right of Studio; Instagram: the username on the profile link; TikTok: the account name in the studio header).
- **All three must show the Worked Cases account.** As seen in the user's Chrome on 2026-11-29:
  - YouTube Studio: channel shown under "Your channel" as `Worked Caes` (that spelling, one "s" short, is how the channel was named then; accept it or "Worked Cases").
  - Instagram: `worked_cases`, shown at the top of the right-hand column on the home page.
  - TikTok Studio: `worked.cases`, shown at the top of the Studio home page (`https://www.tiktok.com/tiktokstudio`), not on the upload page.
- If another account is active, switch to Worked Cases with the site's own account switcher, then read the name again to confirm. If Worked Cases is not in the switcher, do not post to that site: tell the user it needs signing in there and carry on with the others.
- Confirm each upload page actually opens (not a sign-in page, an error, or a "create a channel" prompt).

Report the result as three lines, one per site: account found, upload page reachable or not.

### 3. Stage each upload

Use the user's real Chrome (the Claude in Chrome tools; read the `chrome-browser` skill first), in a new tab per site, since that is where they are signed in. The pages change, so read what is on screen instead of assuming a layout.

- **YouTube:** `https://studio.youtube.com`, then Create, then Upload videos.
- **TikTok:** `https://www.tiktok.com/tiktokstudio/upload`.
- **Instagram:** `https://www.instagram.com`, then Create, then Post. A vertical video is published as a reel.

On each: get the MP4 attached (see below), wait until the page says the upload has finished processing, fill in the title or caption, and stop on the last screen before the publish button.

**Attaching the file.** The Chrome file-upload tool only takes files under 10 MB, and these videos are about 65 MB, so it cannot attach them. Do not shrink the video to fit. Instead open the upload page, then ask the user to drag the MP4 from Downloads onto each of the three tabs (name the file and list the tabs), and continue once the pages show the upload. If a video ever is under 10 MB, attach it with the tool on the page's file input, never by clicking the upload button.

Rules while staging:

- If a site shows a sign-in page, ask the user to sign in there and wait. Never type a password or a verification code. The only account switch allowed is to Worked Cases, as described above.
- Leave every setting at the site's default unless the user has said otherwise. Do not answer declarations for them: "made for kids", "altered or AI-generated content", paid-promotion and similar questions are the user's to answer. Note which ones each site is asking.
- Do not accept new terms, enable monetisation, or change account settings.
- One site failing does not block the others. Stage what you can.

### 4. Ask once

Show the user one summary: for each platform, the account name shown on the page (Worked Cases on YouTube and Instagram), the title or caption, the visibility (public unless they said otherwise), and any declaration still unanswered. Say which sites, if any, could not be staged. Then ask whether to post.

### 5. Post and report

On a yes, click publish on each staged site, wait for the confirmation, and report the link to each post. If they say yes to only some, post only those. If a post fails, say what the page showed and leave it for them. Do not retry in a loop.

If they say no or want changes, leave the tabs as they are and make the changes they ask for.

## If the user changes something later

Speed, cuts, music and timing are the constants at the top of the script plus `SC`. Change those and republish; re-export only when asked or when they had already asked for an export.
