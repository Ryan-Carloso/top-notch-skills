---
name: vox-explainer-video
description: "Produce Vox-style vertical explainer videos (1080x1920, ~55-75s): editorial mixed-media collage, mystery hook, late reveal, verified cause chain, voiceover-first, burned captions, unique generated image per beat, varied persona visuals, strict top/bottom safe zones, and a mandatory blind QA loop (maker != QA, PASS/FAIL, max 5 rounds) before delivery. Use to create, script, edit, or QA a short explainer video in this style."
---

# Vox Explainer Video

Editorial explainer shorts in the Vox visual grammar: paper collage, cutouts with white
sticker borders, aged cream paper, halftone dots, washi tape, one accent color, bold
condensed type. Inspired by [CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill);
this is an original adaptation that runs locally (script beats -> voiceover -> keyframes ->
ffmpeg motion/assembly). No paid animation API required.

## Setup (first run, before anything else)

1. Check for a saved persona photo / persona choice in the project or user config.
2. If none is saved, ASK the user, exactly two options:
   - **Send a photo** to use as the persona (the channel reads as theirs), or
   - **Full edit with no persona photo** (collage + data scenes only).
3. Save the choice (photo path or "none") so later runs never ask again.
4. With a persona: generate varied visuals from the reference photo — different pose,
   expression, setting, and crop per appearance, identity preserved. Never the same photo
   twice in one video, never a different person, discard any identity drift. Persona covers
   roughly 30% of runtime in 5-6 short moments (fast hook, turns, CTA), never parked.

## Storytelling rules (non-negotiable)

- **Mystery hook:** open with the paradox, withhold the best reveal (name, answer, twist)
  until mid/end. Example shape: "X nearly doubled its stake in one of America's biggest
  homebuilders. Then the stock fell hard. Here's the story."
- **Explain WHY it moved:** every price/event move gets a verified cause chain
  (rates up -> buyers away -> orders down -> profit down -> stock fell), never just
  "it fell". Research live sources; every number sourced in a project brief; claims
  scoped exactly; never claim motive/insider intent from records alone.
- **Adult beginner:** audience is an adult who does not know the subject, not a child and
  not a specialist. Explain only non-obvious names/terms, in one short clause integrated
  into the story ("Berkshire Hathaway, Warren Buffett's investment firm, ...").
  Never explain obvious basics, never a separate definition beat/card. Every second counts.
- **No mechanics narration:** never narrate filing/report mechanics ("not a live report",
  "bought on X, reported on Y", "47 days later"). That kills the story. Source at most in
  one short clause; dates/lag belong in the description if needed.
- **Disclaimer:** "not financial advice" (or equivalent) goes in the video description
  ONLY — never spoken, never on screen.
- One concrete money example per big percent move ("$100 became about $78").
- Arc: cold-open paradox -> context -> escalating explanation -> complication/twist ->
  resolution/reframe -> CTA.

## Format

- 1080x1920, 30 fps, ~55-75 s. Voiceover recorded FIRST, per beat; visuals cut to the VO.
- Visual change every ~3-4 s; every scene visibly moves (push-in, pan, count-up, draw-on).
  Never static-card videos.
- **Unique generated image per beat:** 6-8 collage images, each used exactly once, never
  reuse an image in the same video. No text/logos inside generated images.
- Code-built animated data scenes for numbers. Numbers never contradict the narration at
  any frame (static final values, or count-ups that finish before the number is spoken).
- Burned captions, bold with heavy outline, key numbers highlighted, synced to VO.
- Music bed ducked under voice. Thumbnail matches the actual content (title, thumbnail,
  and video promise the same thing).

## Safe zones (hard rule)

Phone UI and cropping vary per device/app. Therefore:

- **No information in the top 20-25% of the frame.**
- **No information in the bottom 20-25% of the frame.**
- Titles, banners, values, labels, and captions all live inside the middle safe area
  (roughly y = 25%..75% of 1920, i.e. ~480..1440 px). Backgrounds/persona may fill the
  full frame; information may not.
- Every value fully inside the frame: no clipping, no overlap with lines/labels/captions.

## Pipeline

1. Setup check (persona photo or none, above).
2. Research: verify every fact/number from live sources; write `brief.md` with sources.
3. Script beats (hook/reveal/why/contrast/lesson/CTA) -> voiceover per beat.
4. Keyframes: unique collage per beat + varied persona visuals + data scenes.
5. Assembly: ffmpeg motion per scene, captions burned, music ducked, loudness checked.
6. Thumbnail from real frames/persona, matching title/content.
7. **QA loop (below). Deliver/schedule only after QA PASS.**

## QA loop (mandatory, final gate)

Maker is never the QA. After rendering:

1. A blind QA reviewer (separate agent/person, no maker context) extracts frames every
   ~2 s plus a contact sheet and actually views them.
2. QA checks: safe zones (nothing informative in top/bottom 20-25%), every value visible
   and unclipped, no line/label/caption overlaps, captions synced and readable, no
   repeated images, persona variety + identity, mystery hook/late reveal, why-it-moved
   cause present, no mechanics narration, no disclaimer in video, thumbnail/title match.
3. Verdict is **PASS** or **FAIL** with timestamped defects. FAIL -> fix, re-render,
   re-QA. Max 5 rounds; if still failing, report the exact defect instead of delivering.
4. Only a QA PASS video is delivered or scheduled.
