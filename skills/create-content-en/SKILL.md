---
name: create-content-en
description: "Library of 500 viral hook templates in English (15 categories, 1,500 examples) to open Reels, TikTok, YouTube Shorts, carousels, posts, and ads. Use when the user asks for hooks, hook ideas, opening lines, first sentences, titles, video/post openers, or short-form content scripts in English."
license: CC0-1.0
metadata:
  version: 1.0.0
  language: en
  category: "create-content"
  tags: "content creation, hooks, copywriting, reels, tiktok, shorts, carousel, social media"
  source: "https://post.yaps.ai/tools/viral-hook-library/"
---

# Create Content — Viral Hooks (English)

Use the library in `references/hooks-en.md` to deliver ready-to-use hooks for the user's topic instead of generic openings.

## Workflow

1. Identify topic, audience, platform, goal (reach, sales, authority, engagement), and how many hooks they want. If a secondary detail is missing, assume the most likely one and proceed; only ask when the topic cannot be inferred.
2. Pick 2–4 categories from the table below. For "just one hook", use the category that best fits the goal.
3. Read **only the needed sections** of the reference. Never load the whole file (~130 KB):
   - `grep -n '^## ' references/hooks-en.md` lists the categories and line numbers;
   - read only the range for the category you need (`sed -n '<start>,<end>p'` or Read with offset/limit).
4. Choose 1–3 templates per category, replace every `[bracket]` with concrete details from the topic, and check that the hook sounds natural out loud.
5. Return the finished hooks (no brackets), numbered and labeled by category; add one line on when each group works best. No preamble, no sign-off.
6. If the user picks a hook, expand it into a short script (hook → body → CTA) keeping the first 3 seconds strong.

## When to use each category

| Goal / situation | Category |
|---|---|
| Reach people who do not know you with mystery/secrets | Curiosity |
| Show authority, data, and experience | Expertise |
| Challenge a popular belief and spark debate | Contrarian |
| Share backstage info and industry secrets | Insider |
| Call out a specific audience by behavior/pain | Callout |
| Show before/after and a measurable result | Transformation |
| Warn about a mistake, trap, or risk | Warning |
| Create urgency with a real deadline/opportunity | FOMO |
| Prove with numbers, screenshots, and case studies | Proof |
| Comment on a trend and the future of the niche | Prediction |
| Show a real test ("I did X for Y days") | Experiment |
| Stop the scroll with a surprising fact | Shock |
| Humanize with vulnerability/an uncomfortable truth | Confession |
| Drive interaction and challenge the audience | Challenge |
| Tell a personal story with tension and a twist | Storytime |

## Rules

- Write in English (or mirror the user's language if they switch).
- Filled hook > raw template. If a specific detail is missing (a real number, deadline), state in one line what the user needs to supply.
- Examples in the reference are illustrative: never invent a statistic, study, result, or story to fill a hook. Ask for the data or switch category.
- Only promise what the content delivers: the hook opens a curiosity/promise the rest of the post or video must resolve.
- Prefer 5–10 varied options over 30 similar ones. If asked for more, pull from more categories.
- Do not mention the reference or the word "template"; the reply is the content.
- If the user asks for the Portuguese version, use the `create-content-pt-br` skill.

## Public QA gate (videos and photos, approved 2026-12-29)

Before anything is published or scheduled, an **independent QA reviewer — never the maker** — judges the finished piece **as the audience, not as a technician**. FAIL → redo → re-QA until PASS, with no retry limit. The QA reply is exactly: PASS/FAIL + the failed item + the exact frame/second. A visible defect is a FAIL; there is no "cosmetic" exception.

1. **Scroll test** — with no context, does the opening line create a question or a conflict within 1 second? If not, FAIL, however pretty it looks.
2. **Story** — a famous name or giant money + conflict + stakes for the viewer. A bare number with no story is a FAIL.
3. **Visual, item by item** — text cut off or spilling out of its card, a letter covered, text over text or over a face, weak contrast, a stretched image, safe-zone violations.
4. **Numbers** — spoken = chart = caption, exactly; a number with no source is a FAIL.
5. **Text** — spelling checked letter by letter, zero references to when the content was produced, zero fake icons/UI chrome in photo posts.
6. **Video only** — one single fixed voice, measured lip-sync ≥ 0.45, static images ≤ 2 s each, a 5-second spoken opening. Exception: when the video-generation budget is exhausted, the opening is persona images changing every 2 s with the hook dubbed in the fixed voice (lip-sync N/A) — never block the piece waiting for the budget reset; transient 503s keep the retry path instead.
7. **Feeling** — the piece must trigger at least one: greed, fear/FOMO, curiosity/secrets, outrage/anger, surprise/shock, envy/comparison, hope, schadenfreude, pride in knowing/sharing, cool, funny. Neutral, feeling-free content is a FAIL → redo it better.
8. **Simplify/cut** — everything that adds nothing gets cut. Rule: if a detail triggers no feeling and doesn't help the viewer understand or act, cut it; if something that would add value is missing, add it. Examples: FINANCE — never say the stock's ticker code in the narration (the company name is enough, just say "bought/sold"). BEYOND FINANCE — technical specs/jargon the audience doesn't use (model numbers, versions, internal parameters), names of internal tools/processes, behind-the-scenes dates, intermediate steps with no consequence, repeating in words what the image already shows. Test: "does the audience feel or understand more because of this?" No = cut.
9. **Music mood** (video) — QA listens to the background music and judges the mood: it must match the video's tone. Sad/melancholic music on an upbeat video is a FAIL → swap the track and re-QA. Use the routine's standard track; a different one only when the standard is unavailable, never with a mood against the content. Verdict line: `música: mood OK/FAIL`.
10. **Format/crop** — QA views frames at full size and judges the framing for the format. Short 9:16: images fill the frame edge to edge, the whole face inside with margin (forehead, chin, shoulders never cut), zero long-video (horizontal) letterbox bands, zero stretched images. A horizontal source that cannot fill 9:16 without cutting the face uses a blurred fill of the same image + the sharp image centered — never a hard crop through the face. Bad crop = FAIL. Verdict line: `formato/corte: OK/FAIL`.
11. **Clean background** — no animated diagonal stripes or moving patterns/textures behind the content; solid color or subtle static gradient only, motion comes from cards/numbers/images. Animated-pattern background = FAIL. Verdict line: `fundo: limpo OK/FAIL`.
