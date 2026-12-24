# Provider Pipeline — Capabilities, Not Models

This skill deliberately names **capabilities**, not exact models or providers. Exact
models tie a skill to one paid provider and rot as models, endpoints, and prices
change. Use whatever image, video, TTS, and music tools you actually have access to;
local ffmpeg motion always works with no paid animation API at all.

> **Verify before running.** Before the first paid/API call of a session, check the
> current provider's own docs: endpoint paths, parameter names, supported aspect
> ratios/durations, and prices. Media APIs evolve quickly. Trust the provider's live
> docs and live request examples over this file if they conflict. Never hardcode a
> model ID, endpoint, or price from memory into a project.

## Capability checklist per stage

| Stage | Capability needed | Nice to have | Fallback if missing |
|---|---|---|---|
| 2. Voiceover | Text-to-speech, one consistent voice, per-beat files | Voice choice/audition, pace/emotion control, many languages | Recorded human voice, split per beat |
| 3. Keyframes | Text-to-image at the format's aspect ratio, high resolution (2K+) | Reference/edit mode (anchor + previous frame + persona photo as refs), identity preservation | Repeat full style suffix + style seed verbatim every prompt; review harder for drift |
| 4. Animation | Image-to-video from a keyframe, duration ≥ beat VO length, negative constraints honored | Multiple reference images, fixed-duration increments you can round up from | Local ffmpeg motion (zoompan push-in/pan, parallax, count-ups) — always available |
| 5. Music | Instrumental generation from a mood/tempo/instrumentation prompt | Length control, loopable output | Licensed/local music bed, looped/trimmed in ffmpeg |

Notes per capability:

- **Image generation with reference/edit support** is what powers the style-anchor
  consistency pattern and persona identity. Prefer a tool that accepts reference
  images and preserves style/palette/identity across them. Request the chosen
  format's aspect ratio (9:16, 16:9, square, ...) — never generate one aspect and
  crop to another if the tool can generate the right one.
- **Image-to-video**: state motion restrictions explicitly in every prompt ("no camera
  shake, no 3D rotation, no morphing of faces or text, no style drift, elements remain
  flat paper cutouts"). Reference images are typically passed as URLs or base64;
  keyframes from Stage 3 can be re-uploaded or passed by their hosted output URL if
  still valid. Typical payload fields: prompt, image (or reference images), duration,
  resolution/aspect ratio — confirm exact field names in the provider's docs.
  Request duration ≥ beat VO duration; you will trim at assembly. If the tool only
  supports fixed durations (e.g. 5s/10s), pick the smallest ≥ the VO length, or plan a
  hold-last-frame extension in ffmpeg for long beats.
- **TTS**: pick ONE voice for the whole film (measured, warm, slightly wry). Audition
  2–3 voices on beat 1 before committing when possible. Write numbers the way they
  should be spoken.
- **Music**: always instrumental under narration — vocals fight the voiceover. If the
  tool accepts lyrics, leave them empty / set instrumental mode. Prompt formula:
  `{mood} {genre-adjacent texture}, {tempo}, {instrumentation}, {arc}`.

## The async task pattern

Most media generation APIs (image, video, audio, music) follow submit-then-poll.
Adapt this skeleton to the provider's actual endpoints and field names — the shape is
the point, not the URLs:

```python
import requests, time, os

BASE = os.environ["MEDIA_API_BASE"]          # from the provider's current docs
HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {os.environ['MEDIA_API_KEY']}",
}

def submit(endpoint: str, payload: dict) -> dict:
    r = requests.post(f"{BASE}/{endpoint}", headers=HEADERS, json=payload, timeout=60)
    r.raise_for_status()
    return r.json()  # contains a task/request id

def poll(task_id: str, interval=5, timeout=600) -> dict:
    deadline = time.time() + timeout
    while time.time() < deadline:
        r = requests.get(f"{BASE}/tasks/{task_id}", headers=HEADERS, timeout=30)
        r.raise_for_status()
        data = r.json()
        status = str(data.get("status", "")).lower()
        if status in ("succeeded", "completed", "success"):
            return data  # contains output URL(s)
        if status in ("failed", "error", "cancelled"):
            raise RuntimeError(f"Task {task_id} failed: {data}")
        time.sleep(interval)
    raise TimeoutError(task_id)
```

Rules that hold regardless of provider:

- **Download outputs immediately** — result URLs can expire.
- **Log everything**: write every prompt and the raw API response to `prompts.log`.
  Reproducibility matters; single beats get tweak-and-regenerated.
- **Credentials come from the environment / secret store**, never hardcoded, never
  committed to the project.

## Concurrency and retries

- Submit all Stage 4 (animation) tasks in one burst, collect task IDs, then poll
  round-robin. Serial generation turns a 10-minute job into an hour. Same for
  keyframes once the style anchor is approved.
- Retry transient failures (HTTP 5xx, task status `failed` with infra-sounding
  errors) once with the same payload. Content failures (moderation, malformed prompt)
  need a prompt fix, not a retry.
- Rate limits exist per provider/model; on 429, back off (30s+) and continue the poll
  loop. Do not hammer through a rate limit.
- Budget for ~15% regeneration on animation: clips fail or drift sometimes. Review
  each clip; regenerate any where style breaks, text warps, or elements morph. Any
  beat that keeps drifting falls back to local ffmpeg motion.

## Budgeting (no exact prices — they rot)

Cost scales linearly with beats, and animation is almost always the dominant cost
when it is paid. Estimate with the **current** provider's actual prices, looked up at
quote time:

```
total ≈ beats × (image cost per keyframe + animation cost per clip)
      + voiceover (usually per character; small next to video)
      + music (usually per generation)
      + ~15% regeneration allowance on animation
```

- **Quote the user before Stage 3**, the first paid-heavy stage. State the per-stage
  estimate and the total, in the provider's currency, with the price source/date.
- Offer the cheap-tier tradeoff explicitly for drafts: generate a full draft on a
  budget tier — or with free local ffmpeg motion — then regenerate hero beats on a
  premium tier. Shorter clips or a cheaper video tier cut the dominant cost
  substantially.
- Local ffmpeg motion + local/licensed music + a TTS you already have can bring the
  marginal cost of a film close to zero. Say so when it is true; do not sell paid
  stages the user does not need.
- Never quote a remembered price. If current pricing cannot be verified, say the cost
  is unverified and get the user's go-ahead before any paid call.
