# Storytelling — passe v13 (levers + gates + skills externas)

Pesquisa em **2026-12-23**. Objetivo: reforçar gancho, retenção e payoff do roteiro sem
enfraquecer nenhuma regra da skill (um caso real, B≠T, causal≠prova, sem pergunta, `factSheet`).
Funciona para qualquer nicho, canal ou tipo de conteúdo.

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
- [ ] `lint_story.py` (se instalado): 0 P0; P1 justificado.
- [ ] `qa_short.py` 25/25 + negativos depois da animação/voz.
