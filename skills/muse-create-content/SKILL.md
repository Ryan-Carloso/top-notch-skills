---
name: muse-create-content
description: "Create content in one skill, in the user's language (PT-BR or EN): viral hooks/openers/titles for Reels, TikTok, Shorts, carousels and posts; short vertical videos (story-first script, Remotion production, Cartesia voice, 25-check QA); Vox-style explainer films in any format (beats -> voice -> keyframes -> animation -> music -> ffmpeg assembly); and post/photo pieces. Use for hooks, opening lines, short-video scripts/production, Vox/documentary explainer videos, or turning a topic into a narrated, subtitled video. Legacy triggers route here: /create-content-pt-br, /create-content-en, /short-video, /vox-explainer-video."
license: MIT
metadata:
  version: 1.0.0
  category: "create-content"
---

# Muse Create Content

One entry point for content creation. This file (in English) routes to a mode;
the reply always mirrors the user's language. Never load a mode you do not need.
Paths in the mode files are relative to this skill's root (`muse-create-content/`).

Legacy names map to modes: `create-content-pt-br` / `create-content-en` →
`hooks`; `short-video` → `short`; `vox-explainer-video` → `vox`.

## Pick the mode from the request

| The user asks for… | Mode | Load |
|---|---|---|
| Hooks, openers, titles, first lines (just the hook) | `hooks` | this file only |
| Short vertical video (9:16, ~30–75 s): script and/or production | `short` | `references/modes/short-video.md` |
| Vox explainer / documentary / educational video, any format | `vox` | `references/modes/vox.md` |
| Carousel/post/photo piece, no video pipeline | `post` | this file only |

If the request does not say, use `hooks`. Never silently run a video pipeline
for a hooks-only request.

## Shared rules (all modes)

1. **Topic before templates.** Identify topic, audience, platform, goal
   (reach, sales, authority, engagement) and quantity. Assume secondary
   details; ask only when the topic cannot be inferred.
2. **Nothing invented.** Never fabricate statistics, studies, results or
   stories to fill a hook or script. Missing data = ask, or switch angle.
3. **Promise = payoff.** The opening's curiosity/promise must be paid by the
   rest of the piece. Hook → body → CTA, first 3 seconds strong.
4. **Filled > raw.** Deliver finished lines (no brackets, no "template"
   talk), 5–10 varied options over 30 similar ones, numbered, no preamble.
5. **Storytelling pass.** Before locking any script (short/vox/post), run
   `references/storytelling.md`: hook levers/gates + adapted Hormozi (short/post),
   or mystery hook, late reveal, full Hormozi structure (vox, §Vox). Copy gates
   (picture it / falsifiable / swap test + AI-tells self-check) apply to every
   mode. It never changes facts or numbers.
6. **Public QA gate.** Before publishing/scheduling anything, an independent
   reviewer (never the maker) judges it as audience: `references/qa-publico.md`.
   FAIL → redo → re-QA. No "cosmetic exception".

## Mode: hooks (default)

1. Pick 2–4 hook categories by goal (table below). For "just one hook", pick
   the best-fitting category.
2. Read **only that category** from the library in the user's language —
   never the whole file (~150 KB):
   `grep -n '^## ' references/hooks/pt-br.md` (or `en.md`), then read only
   that line range.
3. Take 1–3 models per category, replace every `[bracket]` with concrete
   details from the topic, check it sounds natural spoken aloud. If a
   specific datum (real number, deadline) is missing, say in one line what
   the user must fill in — never invent it.
4. Deliver the filled hooks, numbered and labelled by category, one line on
   when each group works best. If the user picks one, expand it per the
   mode table above (short script, carousel outline, or post draft).

### Hook categories by goal

Category names below are the English library's; the PT-BR library uses the
names in parentheses.

| Goal / situation | Category |
|---|---|
| Reach strangers with mystery/secret | Curiosity (Curiosidade) |
| Show authority, data, experience | Expertise (Especialidade) |
| Challenge a popular belief, spark debate | Contrarian (Contrário) |
| Behind-the-scenes, industry secrets | Insider |
| Call a specific audience by behavior/pain | Callout (Chamada) |
| Before/after, measurable result | Transformation (Transformação) |
| Warn about a mistake, trap or risk | Warning (Aviso) |
| Urgency with a real deadline/opportunity | FOMO |
| Prove with numbers, screenshots, case studies | Proof (Prova) |
| Comment on a trend, the niche's future | Prediction (Previsão) |
| Show a real test ("I did X for Y days") | Experiment (Experimento) |
| Stop the scroll with a surprising fact | Shock (Choque) |
| Humanize with vulnerability, uncomfortable truth | Confession (Confissão) |
| Spark interaction, challenge the audience | Challenge (Desafio) |
| Personal story with tension and a turn | Storytime (Hora da história) |

## Mode: short

Load `references/modes/short-video.md` and follow it end to end: single dated
real case, story hook, B (asymmetry) ≠ T (cause), causal ≠ proof, rule, CTA,
Remotion data-driven production (`references/production/short/`), Cartesia
voice, own music/SFX, captions ≤2 lines, QA 25 checks + public QA gate.

## Mode: vox

Load `references/modes/vox.md` and follow its 6 stages: script beats →
voiceover-first → keyframes with style anchor → animation or local ffmpeg
motion → instrumental music → assembly. Format/length follow the user
(9:16 short, 16:9 long, square). Production recipes live in
`references/production/vox/`. Blind QA (maker ≠ QA) before delivery.

## Mode: post

Hook (mode `hooks`) expanded into the piece: opening line, body in beats or
cards, CTA. Single image per card/beat, no text baked into generated images,
numbers in code never contradict the narration. Public QA gate applies.

## References map

| File | When |
|---|---|
| `references/hooks/pt-br.md` / `en.md` | hooks mode, user's language |
| `references/storytelling.md` | every script, before locking |
| `references/qa-publico.md` | before publish/schedule, all modes |
| `references/modes/short-video.md` | short mode only |
| `references/modes/vox.md` | vox mode only |
| `references/production/short/` | short production (`scripts/`, `template/remotion/`, `references/production/short/references/remotion-bibliotecas.md`) |
| `references/production/vox/` | vox production (`vox-style-guide.md`, `provider-pipeline.md`, `ffmpeg-assembly.md`) |

Hook libraries: CC0-1.0 (Post Yaps / awesome-ai-startup-stack).
Short/vox modes derived from MIT sources — see the repo's SOURCES.md.
