# Storytelling — passe único (short + vox)

Passe compartilhado por todos os modos de roteiro do `muse-create-content`. Modo `short`: levers + gates abaixo. Modo `vox`: §Vox no fim deste arquivo. Modo `post`: o passe short (alavancas/gates) sem o pipeline de vídeo. Base short: pesquisa em 2026-12-23; reforça gancho, retenção e payoff sem enfraquecer nenhuma regra (um caso real, B≠T, causal≠prova, `factSheet` no short; cadeia causal verificada no vox). **Nenhuma sugestão de storytelling muda fatos, números nem fontes.**

---

## As 6 alavancas (storytelling-hooks)

| # | Alavanca | Função em 1 linha |
|---|---|---|
| 1 | **Curiosity gap** | Abre um loop e não fecha: “isso”, “o único detalhe”, “…e foi aí que tudo mudou”. |
| 2 | **Emotional mirror** | Nomeia o sentimento por trás do fato, não o fato seco. |
| 3 | **Conflict engine** | Quer algo + obstáculo = tensão (erro, armadilha, força invisível). |
| 4 | **Relatability** | Situação compartilhada *dentro do público-alvo* + palavra qualificadora (“quem…”, “se você…”). |
| 5 | **Pattern + surprise** | Cria expectativa e quebra (“tudo certo… mas…”). |
| 6 | **Three-act structure** | Setup → problema → resolução. |

- Gancho forte empilha 2–3 alavancas numa frase e tem **1 lacuna só**.
- **3 camadas do gancho:** frame visual (intriga sem som), linha falada (alavancas) e overlay
  (complementa a fala, nunca repete). No 1º frame: sem data/local/título; abertura já em ação.
- **Bookend:** repetir no F uma frase/número-chave do A fecha o loop; CTA do G casa com o
  objetivo (seguir, salvar, comentar), sem pergunta.
- **Filtro de audiência:** “pare de rolar” atrai todo mundo e retenção cai; uma palavra
  qualificadora (“quem tem…”, “se você…”) custa alcance e ganha retenção + seguidor certo.

## Os 5 gates (addictive-storytelling)

1. **STOP — segure o polegar (<1 s / 1º frame + 1ª frase):** shell familiar + quebra de padrão;
   open loop, não resposta; sem nome de marca/produto/feature nos 2 primeiros segundos.
2. **STAY — ganhe a retenção (2 s):** lacuna de curiosidade + tabela de orientação em 4
   perguntas (onde estamos? quem é? qual a vibe? o que esperar?).
3. **FEEL — entre na história:** cada frase-chave precisa virar imagem concreta (teste dos
   olhos fechados); trocar jargão por substantivo/ação física; subir a cadeia meios-fins até o
   que muda na vida do espectador (L1 o que é → L2 o que faz → L3 o que significa).
4. **FINISH — pague cada promessa:** Chekhov — todo detalhe/frase do A/B é pago em T/F;
   cadeia **BUT/THEREFORE** (nada de “e depois…”); ledger setup→payoff; arco emocional.
5. **SEND — moeda social:** 1 frase de retell ≤18 palavras (“o que o amigo ouviria”); emoção de
   alta ativação (surpresa, admiração, humor, indignação com propósito); sinal “por que
   compartilhar” em 1 linha.

**Arcos (Reagan et al.):** **Man in a Hole** (queda→virada, bom p/ caso/erro de empresa),
**Icarus** (alta→queda, bom p/ alerta/colapso), **Oedipus** (queda→virada→queda, bom p/ crítica).

## Como o passe entra no roteiro (sem mudar fatos)

1. Preencher a espinha só com fatos (protagonista/decisão datada → paradoxo → twist causal).
2. Aplicar as 6 alavancas no A (2–3 alavancas, 1 lacuna) e confirmar as 3 camadas do gancho.
3. Escolher o arco emocional e manter até o F.
4. Setup→payoff: cada número/frase do A/B é pago em T/F; B termina em pergunta implícita e T
   responde. Cortar setup sem payoff.
5. Checar os 5 gates Stop/Stay/Feel/Finish/Send (4 perguntas, imagem concreta, BUT/THEREFORE,
   ledger, retell ≤18 palavras, sinal de compartilhamento).
6. Bookend no F (repete frase/número-chave do A) e 1 CTA no G.
7. Se `addictive-storytelling` estiver instalada, rodar o linter determinístico:
   ```bash
   python3 ~/.claude/skills/addictive-storytelling/scripts/lint_story.py <draft.txt> \
     --mode short-video --max-seconds <duração> --strict
   ```
   Corrigir todo `ERROR` (P0) e justificar `WARN` (P1). O linter é apoio; os gates de verdade
   continuam `qa_short.py` 25/25 + negativos + aprovação explícita.
8. **Teto de fatos:** nenhuma sugestão de storytelling pode inventar número, citação, estudo,
   pessoa ou detalhe; texto final só usa o que está no `factSheet`. Verbos da fonte
   (“informou”, “alegou”, “pretende”) preservados.

## Hormozi no short/post (adaptação — não é o passe vox)

A estrutura Hormozi de 5 passos (§Vox) foi escrita para filme de produto/oferta, onde a solução
pode aparecer cedo. No short/post ela entra adaptada, sem quebrar a régua B≠T nem o payoff tardio:

1. **Hook = dor específica com número** (igual ao passo 1 do vox): a coisa irritante contada.
2. **Custo da dor em número/tempo** (passo 2) — quando o tema é oferta/produto. Em caso real
   narrado, o custo é a consequência concreta já presente na espinha factual, nunca inventada.
3. **Solução NÃO entra no A/B.** O passo 3 do vox (“solução em uma linha”) aqui vira o payoff:
   mecanismo/causa só no T, prova depois (`causal < proof` no `qa_short.py`). Entregar a solução
   no hook mata a lacuna e quebra os checks semânticos.
4. **Value stack = T/F pagos como resultado**, um por cláusula — cada item precisa estar no
   `factSheet`.
5. **CTA de baixo atrito** (passo 5): fórmula `[verbo de ação] + [o que ganha] + [qualificador]`;
   proibido CTA fraco (“clique aqui”, “saiba mais”, “comece agora” sem dizer o que se ganha).
   Fechar reapresentando a dor morta (o bookend do F já faz isso — mesma frase).

Os 3 copy gates e os AI tells de §Vox valem para toda linha do short/post (fonte única lá;
não copiar para cá).

## Skills externas recomendadas (MIT)

- **`storytelling-hooks`** — https://github.com/yaxeen/storytelling-skills (MIT, 9 skills;
  `storytelling-hooks` é o núcleo, com `patterns.md`; o mesmo repo tem `retention-audit` e
  `channel-formula`). Instalar copiando a pasta para `~/.claude/skills/` ou descompactando
  `dist/storytelling-hooks.skill`.
- **`addictive-storytelling`** — https://github.com/kobingogo/addictive-storytelling-skill
  (MIT; 5 gates + `format-steal-library.md` + `psychology-rubric.md` + `lint_story.py`).
  Instalar copiando a pasta inteira para `~/.claude/skills/` ou `~/.agents/skills/`.
- Alternativas: `chadixearth/graphyloop` (`skills/story-engineering/SKILL.md`, MIT);
  `parker-brown-family/agent-skills` (`storytelling`, sem licença declarada — não copiar).

Se copiar arquivos de qualquer uma para um repo, manter `LICENSE` e crédito dos autores.

## Checklist do passe (copiar para o dossiê)

- [ ] Um caso só, com data; frases da fonte preservadas (“informou”, “alegou”, “pretende”).
- [ ] A: sujeito + ação + erro/decisão + consequência inesperada; 2–3 alavancas; 1 lacuna.
- [ ] 3 camadas do A especificadas; 1º frame sem data/local/título; overlay complementa a fala.
- [ ] B termina em pergunta implícita; zero palavras que entregam a causa no B.
- [ ] T paga exatamente o que A/B prometeram; causa no 1º chunk; prova em chunk posterior.
- [ ] Arco emocional escolhido; sem “and then”; jargão traduzido.
- [ ] F faz bookend com A e fecha a regra em 3 cartões; G com 1 CTA.
- [ ] Sem “pergunta/resposta” na fala, legenda, tela ou `story.json`.
- [ ] 1 frase de retell ≤18 palavras; sinal de compartilhamento em 1 linha.
- [ ] Hook/CTA falados: 2–3 candidatos gerados e travados; CTA = ação + ganho (+ qualificador), sem CTA fraco (“clique aqui”, “saiba mais”).
- [ ] Copy gates §Vox nas linhas-chave (imagem concreta / falseável / swap test) + self-check sem AI tells (sem em-dash em hook/CTA, sem trailing pile-on, ≤1 fragmento e ≤1 lista de 3 por peça).
- [ ] `lint_story.py` (se instalado): 0 P0; P1 justificado.
- [ ] `qa_short.py` 25/25 + negativos depois da animação/voz.

---

## Vox: mistério, revelação tardia, Hormozi

### Storytelling rules (non-negotiable)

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
  `references/production/vox/vox-style-guide.md`.

### Script style: Hormozi structure + copywriting gates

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

CTA formula: [action verb] + [what they get] + [qualifier if needed]. Weak CTAs banned:
Submit, Sign Up, Learn More, Click Here, Get Started (without the payoff named).

Declined claims name their unlock. When a claim can't be supported, don't write it and don't
silently drop it: name it, offer the closest supportable alternative, and state exactly what
evidence would unlock it (a review export, a written guarantee policy, a citable study or
dataset). Four leak patterns keep declined claims alive — all banned: a fact's condition
dropped (“up to 40% off” without “on annual plans”), an implication stated as fact (“syncs
hourly” does not supply “always up to date”; absolutes like “every/always/zero” need a source
stating them), a softer rewording of the declined claim (“trusted by many”), and a credential
nobody supplied (“certified/expert” — describe what it does, leave out who does it).

Decompose and lock: for the hook line, the pain-cost line and the CTA, draft 2–3 candidates,
keep the best, fix its worst flaw, lock it. Ration the punch: most lines plain, specific and
declarative; one or two punchy moments per piece (usually the hook and the CTA).

Self-check before locking: search for “not / isn't / no / without / ? / : / —” in hook, CTA
and short copy and check each hit; read every sentence over 20 words (3+ commas = trailing
pile-on suspect); count fragments and lists of three (max one of each per piece); read it
aloud; swap-test the hook and the CTA. Banned extras: trailing pile-ons (a complete claim
followed by “, no X, no Y” — end the sentence at the claim), em dashes in short copy (hook,
CTA, captions, subheads), buzzwords standing in for facts (“seamless”, “powerful”, “unlock”,
“streamline” → replace with the fact they stand in for). If a fix needs a fact you don't have,
flag `[NEED: ...]` instead of inventing around it.

If the input already has a real voice (the user's own script or angle), restore it instead of
replacing it: keep their vocabulary and emphasis, fix only the buried lead, vague lines and
tells. A point edit (“tighten this hook”) changes only what was asked.
