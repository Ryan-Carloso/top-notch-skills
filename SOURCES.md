# Origens (SOURCES)

Este repositório é uma **junção curada**. Cada skill abaixo pertence ao seu autor original; o
link do upstream está aqui e no README. O `roast`, o `create-content-pt-br`, o `short-video` e o `vox-explainer-video`
são as versões adaptadas.

| Pasta em `skills/` | Upstream | Caminho no upstream | Snapshot | Licença | Alterada aqui? |
|---|---|---|---|---|---|
| `roast` | https://github.com/eduardoweberai-cloud/claude-skills | `skills/roast/` | `b0b6bd38` (2026-09-18) | MIT | **Sim** (v2.1.0, arquivos em inglês) |
| `i-have-adhd` | https://github.com/ayghri/i-have-adhd | `skills/i-have-adhd/` | `658a9d0f` (2026-12-10) | MIT | Não |
| `caveman` | https://github.com/JuliusBrussee/caveman | `skills/caveman/` | `c5fea1e0` (2026-12-08) | Apache-2.0 | **2 ajustes** (ver abaixo) |
| `caveman-review` | https://github.com/JuliusBrussee/caveman | `skills/caveman-review/` | `c5fea1e0` (2026-12-08) | Apache-2.0 | Não |
| `caveman-commit` | https://github.com/JuliusBrussee/caveman | `skills/caveman-commit/` | `c5fea1e0` (2026-12-08) | Apache-2.0 | Não |
| `create-content-pt-br` | https://post.yaps.ai/pt-br/ferramentas/500-ganchos-virais-cada-um-gratis/ | https://github.com/richawo/awesome-ai-startup-stack/blob/cc29a23e90eaafeeeb62865aba53dd35415b3b97/resources/marketing-video-hooks.md | `cc29a23e` (coleta 2026-04-20) | CC0-1.0 | **Sim** (PT-BR + guia "quando usar") |
| `create-content-en` | https://post.yaps.ai/tools/viral-hook-library/ | https://github.com/richawo/awesome-ai-startup-stack/blob/cc29a23e90eaafeeeb62865aba53dd35415b3b97/resources/marketing-video-hooks.md | `cc29a23e` (coleta 2026-04-20) | CC0-1.0 | Não (original em inglês) |
| `short-video` | (interno — derivado da skill Projeto Europa Short, sem canal/nicho fixo) | — | v13 (2026-12-23) | MIT | **Sim** (genérica) |
| `vox-explainer-video` | https://github.com/CK42BB/vox-explainer-skill (inspiração; nenhum arquivo copiado) | — | v1 (2026-12-24) | MIT | **Sim** (adaptação original) |

Página da skill `roast` original: https://skillmd.com/skills/eduardoweberai-cloud/roast

## Ganchos (`create-content-pt-br` / `create-content-en`)

A biblioteca de 500 ganchos e 1.500 exemplos vem do `marketing-video-hooks.md` do
[awesome-ai-startup-stack](https://github.com/richawo/awesome-ai-startup-stack), publicado sob
**CC0 1.0** (domínio público, sem exigência de atribuição). O README da coleção credita a
ClipsPal Hook Library como origem dos modelos. O JSON original em inglês está em
https://post.yaps.ai/tools/assets/viral-hooks.json (coleta em 2026-04-20) e preserva o texto
original; a página em PT-BR é uma tradução. Aqui o `create-content-en` mantém os modelos em
inglês e o `create-content-pt-br` usa a versão em português com o guia de uso e as regras da
skill. Nenhum gancho foi inventado ou reescrito; só organização e camada de instrução.

## Short-video (`short-video`)

Skill genérica de short vertical derivada de uma skill interna (Projeto Europa Short),
reescrita para qualquer canal, nicho ou tema: remove regras de canal/região/tema fixo e
mantém o padrão de excelência (caso único datado, hook de história, B≠T, causal≠prova, regra,
CTA, QA de 25 checks). Inclui:

- `scripts/` — Cartesia TTS/clone, tighten, caption_times, align_cuts, timeline, make_music,
  make_sfx e qa_short (25 checks) já generalizados (qualquer idioma/tema/duração via qaSpec).
- `template/remotion/` — projeto Remotion de exemplo, data-driven e com modo `audit` (kit
  próprio; fontes DejaVu em `public/fonts`, licença Bitstream Vera/DejaVu livre).
- `references/remotion-bibliotecas.md` — guia das bibliotecas Remocn, RemotionUI, snapcn
  (grátis MIT; Pro pago), Onda, Remotion Elements (licença Remotion) e Remotion Bits (MIT).
- `references/storytelling.md` — levers/gates e indicação das skills MIT
  `yaxeen/storytelling-skills` e `kobingogo/addictive-storytelling-skill` (nenhum arquivo
  delas foi copiado; só documentação/recomendação).

## Ajustes no `caveman`

Cópia fiel, com 2 ajustes para funcionar sozinho neste repo (as skills irmãs extra não estão aqui):

1. Removida a linha que apontava `/caveman ultra` e `/caveman wenyan` para as skills
   `ultracave` e `megacave`.
2. Removida a menção a `/caveman-compress` (skill não incluída).

## O que ficou de fora

Das 22 skills da suíte Caveman, 19 ficam no upstream:
https://github.com/JuliusBrussee/caveman/tree/main/skills

`cavecrew`, `caveman-compress`, `caveman-discover`, `caveman-evidence-review`,
`caveman-explore`, `caveman-help`, `caveman-learn`, `caveman-manage`, `caveman-optimize`,
`caveman-setup`, `caveman-stats`, `investigate-first`, `lean-build`, `megacave`,
`migration`, `safe-refactor`, `surgical-patch`, `ultracave`, `verify-and-stop`.

## Arquivos de licença

- `LICENSES/caveman-APACHE-2.0.txt` — JuliusBrussee/caveman (Apache-2.0)
- `LICENSES/i-have-adhd-MIT.txt` — ayghri/i-have-adhd (MIT)
- `LICENSES/claude-skills-MIT.txt` — eduardoweberai-cloud/claude-skills (MIT, original do roast)

## Como atualizar uma cópia fiel

```bash
git clone --depth 1 https://github.com/JuliusBrussee/caveman.git /tmp/caveman
rsync -a --delete /tmp/caveman/skills/caveman/ skills/caveman/
rsync -a --delete /tmp/caveman/skills/caveman-review/ skills/caveman-review/
rsync -a --delete /tmp/caveman/skills/caveman-commit/ skills/caveman-commit/
```

Depois reaplique os 2 ajustes no `caveman` e atualize o hash do snapshot nesta tabela.

## Vox-explainer-video (`vox-explainer-video`)

Adaptação original inspirada na gramática visual Vox de [CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill); nenhum arquivo dela foi copiado nem executado. Pipeline local (beats -> voz -> keyframes -> ffmpeg), storytelling com gancho de mistério e revelação tardia, explicação causal verificada, imagem única por beat, persona variada a partir de foto de referência (setup pergunta foto ou edição sem foto), safe zones sem informação nos 20–25% do topo/fundo e loop de QA cego obrigatório (maker ≠ QA, PASS/FAIL, máx. 5 rondas) antes de entregar/agendar.
