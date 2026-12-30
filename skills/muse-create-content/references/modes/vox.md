# Vox Explainer Video Pipeline

> Mode file of `muse-create-content` (mode `vox`, ex-`vox-explainer-video`). Paths below are relative to the `muse-create-content/` skill root. Load this file only in vox mode.

Produce a complete, narrated, subtitled, scored explainer video from a single topic, in
the format and length the user asks for. The pipeline runs in six stages, each producing
artifacts the next stage consumes. Voiceover is generated BEFORE animation because VO
duration drives all timing decisions.

```
TOPIC → 1.Script → 2.Voiceover → 3.Keyframes → 4.Animation → 5.Music → 6.Assembly → QA
         (you)      (TTS)          (image gen)    (image-to-video    (music gen)  (ffmpeg)   (blind)
                                                    or ffmpeg motion)
```

Derived from [CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill)
(MIT, Kingsley) and extended with persona setup, format flexibility, safe zones,
storytelling rules, and a blind QA loop. This skill is provider-agnostic on purpose:
it names capabilities, not exact models, because models, endpoints, and prices change.
Use the image/video/TTS/music tools you actually have; local ffmpeg motion always works
with no paid animation API at all.

## Setup (first run, before anything else)

1. Check for a saved persona photo / persona choice in the project or user config.
2. If none is saved, ASK the user, exactly two options:
   - **Send a photo** to use as the persona (the channel reads as theirs), or
   - **Full edit with no persona photo** (collage + data scenes only).
3. Save the choice (photo path or "none") so later runs never ask again.
4. With a persona: generate varied visuals from the reference photo — different pose,
   expression, setting, and crop per appearance, identity preserved. Never the same
   photo twice in one video, never a different person, discard any identity drift.
   Persona appears in short moments (fast hook, turns, CTA), never parked on screen:
   roughly 30% of runtime in 5–6 moments in a short; recurring hook/turn/CTA moments
   in a long video.

## Format: follow the user's request, never assume short

Format and duration come from the user. If they did not say, ask once or use the
platform default they named — do not silently limit the video to a short.

| Format | Canvas | Typical length | Beats | Visual change |
|---|---|---|---|---|
| Short vertical 9:16 | 1080x1920 | ~55–75 s | 6–8 | every ~3–4 s |
| Long horizontal 16:9 | 1920x1080 | ~3 min and beyond | 16–22 for ~3 min, scale with length | per beat, 8–14 s beats |
| Square / other | as asked (e.g. 1080x1080) | as asked | scale with length | per beat |

- 30 fps unless the user asks otherwise. Voiceover recorded FIRST, per beat; visuals
  cut to the VO.
- Beat count and beat duration scale with target length (see beat budgeting in
  `references/production/vox/vox-style-guide.md`). Speaking rate ≈ 150 wpm at documentary pace.
- Every scene visibly moves (push-in, pan, parallax, count-up, draw-on). Never
  static-card videos.
- Thumbnail matches the actual content: title, thumbnail, and video promise the same
  thing.

## Editing is vox, always

The edit follows this vox-explainer flow — persona/image opening, statics ≤ 2 s each
with varied persona moments (never the same image twice), animated data scenes
(~3 s), mystery/reveal structure, burned captions, safe zones. A wall of
giant-number cards is NOT a substitute for vox editing: big numbers belong inside
animated data beats, not as the whole film. If a cut could be a slide deck, it is
not vox — rebuild it as beats.

**Clean background, never animated patterns:** no animated diagonal stripes or any
moving pattern/texture behind the content — it looks strange and distracts.
Backgrounds are a clean solid color or a subtle STATIC gradient. Motion comes from
the cards, numbers, and images, never from the background.

## Opening: talking head, with an image fallback

Default opening (persona films): a ~5 s talking-head clip of the persona speaking
the hook, hook text on screen + burned captions. Never a parked still photo.

**Image fallback — only when the video-generation budget is exhausted**
(e.g. a `video_daily_budget_exhausted` error): do not block the film waiting for
the budget reset. Build the opening from persona IMAGES changing every 2 s across
the ~5 s opening, the hook dubbed with the film's fixed TTS voice, hook text on
screen + burned captions. QA adapts in this case: lip-sync is N/A (no spoken clip)
and the 2 s image changes satisfy the statics ≤ 2 s rule. This fallback is ONLY for
budget exhaustion — transient errors (503 / model overloaded / outcome unknown)
keep the retry path, they do not trigger the image opening.

## Storytelling rules (non-negotiable)

Run `references/storytelling.md` §Vox — the single source for vox storytelling: mystery hook, late reveal, verified why-it-moved chain, adult-beginner, no mechanics narration, finance disclaimer placement, the Hormozi 5-step structure and the 3 copy gates. Edit those rules only there; this mode file keeps the pipeline stages.

## Safe zones (hard rule)

Platform UI and cropping vary per device/app. Information stays inside the safe area;
backgrounds and persona may fill the full frame.

- **Vertical (9:16): no information in the top 20–25% of the frame, and none in the
  bottom 20–25%.** Titles, banners, values, labels, and captions all live inside the
  middle safe area (roughly y = 25%..75% of 1920, i.e. ~480..1440 px).
- **Other formats:** keep titles, values, labels, and captions inside safe margins
  away from platform UI and cropping (at minimum ~5% on every side; more where the
  target platform overlays UI).
- Every value fully inside the frame: no clipping, no overlap with lines, labels, or
  captions.

## Prerequisites

- `ffmpeg` and `ffprobe` installed (with libass for subtitle burning)
- Python 3.10+ (or equivalent scripting) for orchestration
- Whatever generation capabilities are available to you, by capability, not by brand:
  - image generation with reference/edit support (for keyframes + style anchor +
    persona consistency), or plain text-to-image as a fallback;
  - image-to-video animation if available, otherwise local ffmpeg motion (Stage 4);
  - text-to-speech for the voiceover (or a recorded human voice);
  - instrumental music generation, or a licensed/local music bed.
- If any stage is paid: quote the user a rough cost before the first paid-heavy stage
  (see budgeting in `references/production/vox/provider-pipeline.md`), and verify current provider
  docs, endpoint paths, and parameter names before API calls — media APIs evolve
  quickly. Trust the provider's live docs over any reference file.

## Project structure

Create this layout for every film and keep it — every stage reads from and writes to it:

```
project/
├── brief.md            # topic, angle, format, target length, audience, sources
├── script.json         # beats with narration, shot descriptions, captions
├── audio/
│   ├── vo/             # beat_01.mp3 ... beat_NN.mp3
│   ├── vo_durations.json
│   └── music.mp3
├── frames/             # keyframe_01.png ... style_anchor.png
├── clips/              # clip_01.mp4 ... (silent animated/motion clips)
├── subs/               # captions.ass
├── prompts.log         # every generation prompt + raw response
└── final/              # film.mp4
```

## Stage 1 — Script

You write this yourself. No API call. This is the stage that most determines quality —
a great script with average visuals beats the reverse.

First research: verify every fact/number from live sources; write `brief.md` with the
angle, format, target length, audience, and sources.

Read `references/production/vox/vox-style-guide.md` (Writing section) before drafting. Core rules:

1. **Structure as beats.** A beat = one narration paragraph (1–3 sentences) + one
   visual. Beat length follows the format: ~3–4 s visual changes inside short-form
   beats; 8–14 s beats in long-form. A 60-second film is 6–8 beats; 3 minutes is
   16–22 beats; scale beyond that with target length.
2. **Vox narrative arc:** cold-open hook (a surprising concrete fact or question) →
   context ("to understand X, you have to go back to...") → escalating explanation
   with one clear throughline → complication or twist → resolution that reframes the
   hook → CTA. Withhold the best reveal until mid/end (mystery hook —
   `references/storytelling.md` §Vox).
3. **Voice:** second person welcome ("you've probably seen..."), present tense for
   historical narrative, concrete numbers over abstractions, short declarative
   sentences. No throat-clearing, no "in this video we will."
4. **One idea per beat.** If a sentence introduces a second concept, split the beat.

Write `script.json`:

```json
{
  "title": "Tang Golden Age",
  "topic": "How Tang Dynasty China built the world's largest city",
  "format": {"aspect": "16:9", "width": 1920, "height": 1080, "fps": 30, "target_seconds": 180},
  "style_seed": "mixed-media paper collage, ink-wash Chinese mountains, vermillion red and aged cream palette",
  "accent_color": "#C0392B",
  "persona": "none",
  "beats": [
    {
      "id": 1,
      "narration": "In the seventh century, Tang China built Chang'an — the largest, richest city on Earth. The whole world came to its gates.",
      "visual": "Emperor Taizong enthroned at center as paper cutout, court figures flanking, pagodas and ink-wash mountains behind, red seal stamp upper right",
      "caption_text": null,
      "motion": "slow push-in on emperor, clouds drift left, subtle parallax between cutout layers"
    }
  ]
}
```

`caption_text` marks an on-screen kinetic-typography moment (a key stat or term) —
most beats leave it null; narration subtitles are handled at assembly. Kinetic type is
built in code at assembly, never rendered inside a generated image (see Stage 3).
`motion` becomes the animation/motion prompt in Stage 4. `persona` is the saved setup
choice: a reference-photo path or `"none"`.

## Stage 2 — Voiceover (TTS)

Generate one audio file per beat, then measure durations. These durations are the
master clock for the whole film.

Use whatever TTS capability is available (see `references/production/vox/provider-pipeline.md` for the
capability checklist and the submit-then-poll pattern). Pick ONE voice for the whole
film. Vox register: measured, warm, slightly wry — avoid "movie trailer" voices.
Audition 2–3 voices on beat 1 before committing, when the tool allows it.

After generation, probe every file and write `audio/vo_durations.json`:

```bash
ffprobe -v error -show_entries format=duration -of csv=p=0 audio/vo/beat_01.mp3
```

```json
{"beats": [{"id": 1, "file": "audio/vo/beat_01.mp3", "duration": 9.83}], "total": 61.2}
```

Sanity-check total length against the brief. If a beat runs long, tighten the
narration and regenerate that beat only.

## Stage 3 — Keyframes (image generation + style anchor)

One keyframe per beat, all in a consistent visual style. Consistency is the hard
problem; solve it with the **style anchor pattern**:

1. **Generate the anchor.** Use text-to-image for beat 1 (usually the title/hook
   frame). Build the prompt from the style block in `references/production/vox/vox-style-guide.md`
   (Visual Grammar section) + the beat's `visual` + the film's `style_seed` and
   `accent_color`. Request the chosen format's aspect ratio at the highest resolution
   available (2K or better where offered).
2. **Review the anchor before proceeding.** Regenerate until the style is right —
   every other frame inherits it.
3. **Generate remaining frames with reference/edit support.** Pass the anchor as a
   reference image (plus optionally the previous frame, and the persona reference
   photo on persona beats). Prompt: "Keep the exact art style, palette, paper-collage
   treatment, and border framing of the reference. New scene: {beat.visual}"
   If the available image tool has no reference/edit mode, repeat the full style
   suffix + `style_seed` + `accent_color` verbatim on every prompt and review harder
   for drift.

This locks palette, texture, and framing across the film the way a human art director
would.

Every prompt should end with the style suffix (see style guide), which encodes the Vox
look: paper cutouts with white borders, halftone dots, tape strips, bold flat geometric
accents, generous margins, single accent color.

Hard rules for generated images:

- **Unique generated image per beat,** each used exactly once, never reuse an image in
  the same video.
- **No text or logos inside generated images.** Titles, values, labels, and
  kinetic-typography moments are built in code at assembly, inside the safe zones —
  generated text warps, misspells, and drifts. (This supersedes the original skill's
  in-image caption text.)
- **Persona beats:** varied pose/expression/setting/crop from the reference photo,
  identity preserved, never the same photo twice, discard identity drift.
- **Data beats:** numbers come from code-built animated data scenes, not generated
  images. Numbers never contradict the narration at any frame (static final values,
  or count-ups that finish before the number is spoken).

## Stage 4 — Animation / motion

Animate each keyframe into a clip. Two routes, same target: clip duration = that
beat's VO duration + 0.5s of breathing room.

**Route A — image-to-video (if available).** Submit each keyframe with a motion
prompt; round duration up to the tool's supported increments. Poll each generation
task to completion and download to `clips/clip_NN.mp4`. Generations fail or drift
sometimes — review each clip; regenerate any where style breaks or elements morph.
Budget for ~15% regeneration. Submit all tasks concurrently, then poll — don't
serialize (see `references/production/vox/provider-pipeline.md`).

**Route B — local ffmpeg motion (always available, no paid API).** Build motion from
the still keyframe: slow push-in/pull-out (zoompan), pan, parallax-style layered
drift where layers exist, count-ups and draw-ons for data scenes. This is the default
when no image-to-video tool is available, and the fallback for any beat where Route A
keeps drifting.

Motion prompts and movement should be SUBTLE — this is the most common failure mode.
The Vox look is "motion graphics," not "footage." Good motion vocabulary:

- slow push-in / pull-out (2D camera, not 3D dolly)
- parallax drift between cutout layers
- clouds/smoke/water as the one moving element
- paper elements sliding in from frame edge and settling
- halftone dots or texture shimmering gently
- a single element animating (flag waving, water rippling) while everything else holds

Explicitly forbid in every animation prompt: "no camera shake, no 3D rotation, no
morphing of faces or text, no style drift, elements remain flat paper cutouts."

## Stage 5 — Music (instrumental)

One instrumental bed for the whole film. Always instrumental — vocals fight the
narration. Generate it with whatever music capability is available, or use a
licensed/local track.

Prompt formula: `{mood} {genre-adjacent texture}, {tempo}, {instrumentation}, {arc}`.
Example for a history piece: "contemplative cinematic underscore, felt piano and soft
strings with light percussion pulse, 90bpm, builds gradually from sparse to full,
documentary style". Match instrumentation to subject (guzheng/dizi textures for the
Tang piece; analog synth pulse for a tech topic).

Generated tracks often come in fixed lengths; if the track is shorter than the film,
loop it at assembly with a crossfade; if longer, trim with fade-out. Never let the
music arc fight the film arc — a mid-track drop landing on a quiet beat is jarring, so
audition the result against the film's shape. Music is ducked under the voice at
assembly.

## Stage 6 — Assembly (ffmpeg, local)

Read `references/production/vox/ffmpeg-assembly.md` for full recipes. The sequence:

1. **Conform each clip** to its beat's VO duration (trim or hold last frame),
   normalize to the chosen format's WxH and fps (from `script.json` `format`).
2. **Concat** clips in order.
3. **Build the VO track** by concatenating beat audio with 0.5s gaps matching the
   video timing.
4. **Generate `subs/captions.ass`** from the script — Vox-style burned-in subtitles:
   bold sans, white with heavy black outline, key numbers highlighted, max 2 lines,
   split narration at clause boundaries and time each chunk within its beat's window.
   Caption placement respects the safe zones: inside the middle safe area on vertical,
   inside safe margins on other formats.
5. **Mix audio:** VO at full level, music ducked under narration (sidechain
   compression or a simple volume automation — recipes in the reference). Check
   loudness.
6. **Burn subtitles** (plus code-built titles/values/kinetic type inside the safe
   zones) and encode: H.264, CRF 18, AAC 192k, `-movflags +faststart`.
7. **Thumbnail** from real frames/persona, matching title and content.

## QA loop (mandatory, final gate)

Maker is never the QA. The original skill's maker self-QC is superseded by this loop;
its checklist items live inside it. After rendering:

Public-audience items — scroll test, story/feeling, simplify/cut, music mood, format/crop, clean background, numbers (spoken = on screen = caption) — are judged per `references/qa-publico.md`, the single source for all modes, including its verdict lines `música: mood OK/FAIL`, `formato/corte: OK/FAIL` and `fundo: limpo OK/FAIL`. The loop below adds the vox-specific technical checks; do not duplicate the public items here.

1. A blind QA reviewer (separate agent/person, no maker context) extracts frames every
   ~2 s (short) or ~2–5 s (long) plus contact sheets, and actually views them. QA also
   watches/listens at 1x where possible.
2. QA checks:
   - safe zones (nothing informative in the top/bottom 20–25% on vertical; safe
     margins on other formats), every value visible and unclipped, no
     line/label/caption overlaps;
   - captions synced and readable, appearing while their words are spoken, max 2 lines;
   - no repeated images; unique image per beat; no text/logos baked into generated
     images; numbers never contradict the narration;
   - persona variety + identity preserved, never parked, never the same photo twice;
   - mystery hook / late reveal, why-it-moved cause chain present, adult-beginner
     explanations only for the non-obvious, no mechanics narration, no disclaimer in
     the video (finance);
   - music audible in gaps, never masking narration; no black frames at clip joins;
     no clip whose motion loops visibly; no style drift between frames;
   - duration matches VO total ±0.2s; thumbnail/title/content promise match.
3. Verdict is **PASS** or **FAIL** with timestamped defects. FAIL -> fix at the stage
   where the problem originated (not with assembly hacks), re-render, re-QA. Max 5
   rounds; if still failing, report the exact defect instead of delivering.
4. Only a QA PASS video is delivered or scheduled.

## Orchestration notes

- Run stages strictly in order the first time; after that, any stage can be re-run in
  isolation because all state lives in the project files.
- API generation is slow (video clips especially). Submit all animation tasks
  concurrently, then poll — don't serialize.
- Keep every prompt you send in a `prompts.log` file, with the raw response —
  reproducibility matters and users will want to tweak-and-regenerate single beats.
  Download outputs immediately; result URLs can expire.
- Cost scales linearly with beats. If stages are paid, quote the user a rough cost
  before Stage 3 (the first paid-heavy stage):
  `beats × (image cost + animation cost per clip) + voice + music`, using the current
  provider's actual prices — see `references/production/vox/provider-pipeline.md`. Offer the
  cheap-tier tradeoff explicitly for drafts: full draft on a budget tier or local
  ffmpeg motion, then regenerate hero beats on a premium tier.

## References

- `references/production/vox/vox-style-guide.md` — read before Stage 1 and Stage 3. The visual
  grammar, writing voice, beat budgeting, and prompt templates.
- `references/production/vox/provider-pipeline.md` — read before any paid/API stage. Capability
  checklist per stage, the async submit-then-poll pattern, concurrency/retries, and
  budgeting without locking to one provider.
- `references/production/vox/ffmpeg-assembly.md` — read before Stage 6. Conform, concat, subtitle,
  ducking, and encode recipes, parameterized by format.
