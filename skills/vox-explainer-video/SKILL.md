---
name: vox-explainer-video
description: "End-to-end pipeline for Vox-style explainer videos in any format the user asks for — short vertical (9:16), long horizontal (16:9), square, or other: editorial mixed-media collage, mystery hook, late reveal, verified cause chain, script beats, voiceover-first, keyframes with a style anchor, animation or local ffmpeg motion, instrumental music, burned captions, unique generated image per beat, optional persona from a reference photo, strict safe zones, and a mandatory blind QA loop (maker != QA, PASS/FAIL, max 5 rounds) before delivery. Provider-agnostic: use whatever image, video, TTS, and music tools are actually available. Use whenever the user asks for an explainer video, a Vox-style video, a documentary short, an educational video essay, a one-prompt-to-video pipeline, or wants a topic/article/report turned into a narrated video with subtitles and music."
---

# Vox Explainer Video Pipeline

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
  `references/vox-style-guide.md`). Speaking rate ≈ 150 wpm at documentary pace.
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

- **Mystery hook:** open with the paradox, withhold the best reveal (name, answer,
  twist) until mid/end. Example shape: "X nearly doubled its stake in one of America's
  biggest homebuilders. Then the stock fell hard. Here's the story."
- **Explain WHY it moved:** every price/event move gets a verified cause chain
  (rates up -> buyers away -> orders down -> profit down -> stock fell), never just
  "it fell". Research live sources; every number sourced in a project brief; claims
  scoped exactly; never claim motive/insider intent from records alone.
- **Adult beginner:** audience is an adult who does not know the subject, not a child
  and not a specialist. Explain only non-obvious names/terms, in one short clause
  integrated into the story ("Berkshire Hathaway, Warren Buffett's investment
  firm, ..."). Never explain obvious basics, never a separate definition beat/card.
  Every second counts.
- **No mechanics narration (finance topics):** never narrate filing/report mechanics
  ("not a live report", "bought on X, reported on Y", "47 days later"). That kills the
  story. Source at most in one short clause; dates/lag belong in the description if
  needed.
- **Disclaimer (finance topics):** "not financial advice" (or equivalent) goes in the
  video description ONLY — never spoken, never on screen.
- One concrete money example per big percent move ("$100 became about $78").
- Arc: cold-open paradox -> context -> escalating explanation -> complication/twist ->
  resolution/reframe -> CTA. Full arc and sentence rules in
  `references/vox-style-guide.md`.

## Script style: Hormozi structure + copywriting gates

For product/offer films (and any script selling an outcome), write in the Hormozi
shape — approved 2026-12-30 on a test film ("a historia ficou bom"):

1. **Hook = specific pain with a number.** Name the exact annoying thing, counted.
   Example: "You post one video. Then you open ten apps to post it again."
2. **Pain cost in numbers/time.** What the pain costs, quantified: "That's an hour
   of your day. Every day. For the same video."
3. **Solution in one line.** The product/mechanism does the painful thing in one
   move: "Post Engineer does it in one upload."
4. **Value stack.** Concrete features stated as outcomes, one per clause: "Your
   first comment posts itself. Every view and like lands in one panel."
5. **Low-friction CTA.** Free/cheap entry, one action: "It's free in beta. A
   hundred posts a month. Link in bio." Close by restating the pain killed:
   "Stop posting the same video ten times."

Copywriting gates (from the coreyhaines31/marketingskills copywriting skill) — run
every line through all three before locking the script:

- **Can the viewer picture it?** A specific scene/object beats an abstraction.
- **Can it be proven true or false?** A falsifiable claim is a claim; vague
  superlatives are decoration. Claims must be supportable — never invented stats,
  customers, or results.
- **Swap test:** could a competitor say this exact sentence unchanged? If yes,
  rewrite it from the facts.

No AI tells: no "it's not X, it's Y" contrast reveals, no negation lists ("no X,
no Y, no Z" — say what does happen), no colon reveals or self-answered questions
("The result? 3x faster."), no stock openers ("In today's fast-paced world",
"Here's the thing", "Say goodbye to", "Unlock the power of"). Clarity over
cleverness, benefits over features, specific over vague, customer language over
company language.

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
  (see budgeting in `references/provider-pipeline.md`), and verify current provider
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

Read `references/vox-style-guide.md` (Writing section) before drafting. Core rules:

1. **Structure as beats.** A beat = one narration paragraph (1–3 sentences) + one
   visual. Beat length follows the format: ~3–4 s visual changes inside short-form
   beats; 8–14 s beats in long-form. A 60-second film is 6–8 beats; 3 minutes is
   16–22 beats; scale beyond that with target length.
2. **Vox narrative arc:** cold-open hook (a surprising concrete fact or question) →
   context ("to understand X, you have to go back to...") → escalating explanation
   with one clear throughline → complication or twist → resolution that reframes the
   hook → CTA. Withhold the best reveal until mid/end (mystery hook, above).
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

Use whatever TTS capability is available (see `references/provider-pipeline.md` for the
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
   frame). Build the prompt from the style block in `references/vox-style-guide.md`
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
serialize (see `references/provider-pipeline.md`).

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

Read `references/ffmpeg-assembly.md` for full recipes. The sequence:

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
   - **music mood matches the video's mood** — QA listens to the bed and judges it:
     an upbeat/productive video gets energetic music; sad/melancholic music on a
     video that is not sad is a FAIL (swap the track, re-QA). Use the routine's
     standard track; a different track only when the standard is unavailable, never
     with a mood against the content. Verdict line: `música: mood OK/FAIL`;
   - **format/crop judged at full frame size** for the film's format — QA views
     frames full-size, not thumbnails. Short 9:16: images fill the frame/photo band
     edge to edge, the whole face inside with margin (forehead, chin, and shoulders
     never cut), zero long-video (horizontal) letterbox bands, zero stretched or
     squashed images. A horizontal source that cannot fill 9:16 without cutting the
     face uses a blurred fill of the same image + the sharp image centered — never
     a hard crop through the face. Bad crop = FAIL, redo the crop, re-QA. Verdict
     line: `formato/corte: OK/FAIL`;
   - **clean background** — no animated diagonal stripes or moving
     patterns/textures behind the content; solid color or subtle static gradient
     only. Animated-pattern background = FAIL. Verdict line: `fundo: limpo OK/FAIL`;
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
  provider's actual prices — see `references/provider-pipeline.md`. Offer the
  cheap-tier tradeoff explicitly for drafts: full draft on a budget tier or local
  ffmpeg motion, then regenerate hero beats on a premium tier.

## References

- `references/vox-style-guide.md` — read before Stage 1 and Stage 3. The visual
  grammar, writing voice, beat budgeting, and prompt templates.
- `references/provider-pipeline.md` — read before any paid/API stage. Capability
  checklist per stage, the async submit-then-poll pattern, concurrency/retries, and
  budgeting without locking to one provider.
- `references/ffmpeg-assembly.md` — read before Stage 6. Conform, concat, subtitle,
  ducking, and encode recipes, parameterized by format.
