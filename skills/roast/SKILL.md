---
name: roast
description: "Adversarial council of 5 parallel personas + a judge with an APPROVED/REWORKED/DEAD verdict and a falsifiable 48h test, to stress-test an idea, plan, decision, offer, or work. Short reply in the user's language: verdict, up to 3 reasons, the test, and a spoken summary. Use when the user wants honest pushback instead of agreement: /roast, 'critique this for real', 'give me a roast', 'stop agreeing with me', 'destroy this idea', 'does this have a hole?', 'devil's advocate', 'stress test this', or when about to commit to a plan and asking whether it holds up."
metadata:
  version: 2.2.0
  language: en
  reply_language: mirror-the-user
  source: https://skillmd.com/skills/eduardoweberai-cloud/roast
  original: https://github.com/eduardoweberai-cloud/claude-skills/tree/main/skills/roast
  adapted: "Our version: reply language mirrors the user's, short delivery via write-human (adhd + terse modes), council as backstage, and a spoken summary via audio."
---

# Roast

## Purpose

Force a hard, multi-angle critique of an idea, plan, decision, offer, or piece of work —
instead of agreeing. Five adversarial personas attack in parallel from different angles; a
blind judge decides. The user gets only what they need to act: verdict, up to 3 reasons, a
falsifiable 48h test, and a spoken summary.

The council is backstage. The 5 personas and the judge still run in full; the user does not
read the full report.

## Non-negotiable rules

1. **Reply in the user's language.** Detect the language of the user's message (the subject
   request). All outputs use that one language: personas, judge, final reply, audio script,
   and every label or heading. This skill is written in English; never let English leak
   into the reply. Keep code, commands, paths, numbers, error messages, proper names and
   quoted text verbatim. Translate the templates below into the reply language (e.g. pt-BR:
   `VEREDITO: APROVADO | REMODELADO | MORTO`, `Por quê`, `Teste de 48h`, `Próximo passo`;
   en: `VERDICT: APPROVED | REWORKED | DEAD`, `Why`, `48h Test`, `Next step`). If the user's
   message mixes languages, use its dominant language. Never switch language because of
   quoted text or because the subject is in another language.
2. **Short delivery.** Use the "Reply to the user" template. The council is backstage: it
   only appears (as `Council (one line each)` in step 6) if the user asks ("details", "show
   the council", "the 5 angles").
3. **No softening.** No consolation, hedging, or "but on the other hand". A verdict is a
   decision.
4. **Nothing invented.** The Researcher uses real search; with no source, says "not found"
   (in the reply language).
5. **The council does not collapse internally.** 5 personas + judge run separately. Only
   the delivery shrinks, not the analysis. Personas run on the same model: the divergence
   comes from isolation and distinct angles. Call it structured divergence, not independence.

## Flow

### 1. Identify the subject

- If the user passed it as an argument (`/roast <idea>`), use that.
- Otherwise, use the most substantial idea, plan, or decision from the recent conversation.
- If it is genuinely ambiguous, ask ONE short question in the reply language, then proceed.
  Never interrogate.

### 2. Build the `## CONTEXT` block (3–8 lines)

Subject, constraints given by the user, what success means to them, and the reply language.
Example: `Reply language: pt-BR.` This block goes verbatim into every agent.

### 3. Read `references/council.md`

It contains the 5 briefs, the JUDGE brief, and the shared output format. Use the briefs as
they are.

### 4. Dispatch the 5 personas IN PARALLEL

In a **single message**, use the host's subagent tool (e.g. Agent, Task, subagent) for 5
general-purpose agents. Each prompt = `## CONTEXT` + that persona's brief from `council.md`
+ the shared output format.

| # | Persona | Angle |
|---|---------|-------|
| 1 | Contrarian | Finds the fatal flaw that kills it |
| 2 | Expansionist | Finds the biggest upside / the 10x version |
| 3 | First Principles | Rebuilds from pure logic, zero context |
| 4 | Deep Researcher | Pulls real web data: market, competitors, precedents, prior art |
| 5 | Buyer / affected party | Role-plays whoever will use, pay for, or be affected by it |

- The Researcher must use real search/fetch (WebSearch/WebFetch or equivalent) and cite
  URLs. With no source, "not found".
- No subagent tool: run the 5 personas sequentially in this context and keep "sequential
  mode" for the final note.
- No web search: the Researcher still runs, but records that sources were not verified.

**Mechanical check (mandatory):** when each report arrives, verify: labels `Stance`,
`Findings`, and `Strongest shot` present (translated to the reply language); text in the
reply language; 1–3 findings; committed stance. If it fails (wrong language, off-template,
or too long), re-dispatch that persona once with: "Reply in <reply language> and follow the
template exactly." If it fails again, rewrite the report into the reply-language template
before proceeding.

### 5. Dispatch the JUDGE

Before sending, anonymize the reports: rename them `Report A` through `Report E` in random
order, with no persona names. This avoids order and verbosity bias. A fresh sixth subagent
(that never saw the conversation) receives `## CONTEXT` + the 5 anonymized reports + the
JUDGE brief. Do not synthesize it yourself, not even in agreement mode.

### 6. Render the reply to the user

Only this, in this order (translated into the reply language):

```
**VERDICT: <APPROVED | REWORKED | DEAD>**
<one sentence: what sustains it, what changes, or what kills it>

**Why**
1. <reason, up to 20 words>
2. <reason, up to 20 words>
3. <optional, up to 20 words>

**48h Test**
- Action: <one concrete action, with a number>
- Cost: <time + money>
- Pass if: <observable signal within 48h>
- Fail if: <observable signal>

**Next step:** <action of up to 2 minutes>
```

- Max 3 reasons. No persona list by default. No repeating the reports.
- "Next step" is the first step of the test or an action of up to 2 minutes.
- If the user asks for details, append `**Council (one line each):**` with each persona's
  "Strongest shot" (5 lines, in order 1–5).
- A one-line note only if something was missing. Examples (in the reply language): "Note:
  no web search on this host; sources not verified." / "Note: no subagents; personas ran
  sequentially." / "Note: no voice tool; script below."

**Check before sending:**

1. The first line is the verdict. Delete any sentence announcing what you are about to do.
2. Everything is in the reply language, labels and headings included. If another language
   leaked, rewrite.
3. Up to 3 reasons, each up to 20 words. Up to 5 items per group.
4. The test has a concrete action, cost, pass if, and fail if.
5. Delete recaps and closers ("hope this helps", "let me know if you need anything").

### 7. Audio — spoken summary at the end (default)

- Script: 30–60 s (70–150 words), in the reply language, spoken style: verdict + reason in
  one sentence + 48h Test (action, cost, pass if, fail if) + next step.
- Example (translate to the reply language): "Verdict: reworked. The core has value, but
  [reason in one sentence]. 48h test: [action], cost [cost]. Pass if [signal]; fail if
  [signal]."
- Speak through the host's voice tool (e.g. `speak` in OpenCode, or the available TTS). One
  call, clean text only: no markdown, bullets, URLs, or emoji. Numbers, units, file names,
  and technical terms stay exact.
- Modes: summary at the end (default) | full verdict | only on request ("send audio") |
  `.mp3` file.
- No voice tool: say so in one line and show the script in quotes. Never claim audio was
  sent when it was not.
- Audio comes after the written reply and never replaces it.

## Final reply style

Apply the `write-human` skill to the delivery only — modes `terse` + `adhd` (action first, one idea per sentence, ≤20 words, ≤5 items per group, no preamble/recap/closer, pre-send check). Do not copy its rules here; `write-human/references/modes/terse.md` and `adhd.md` are the single source.

If `write-human` is not installed, distilled fallback:

- First line is the verdict and what to do about it. No preamble, no recap, no closer.
- One idea per sentence, max 20 words; never cut a negation, number, unit, name, or technical term.
- Max 5 items per group; up to 3 reasons. No tangents: one problem per reply.
- Safety: if the test involves a destructive or irreversible action, warn in a full sentence.
- Tool limitation or failure: state it plainly in one line, in the reply language.
