# Origens (SOURCES)

Este repositório é uma **junção curada**. Cada skill abaixo pertence ao seu autor original; o
link do upstream está aqui e no README, **por arquivo** (a licença segue o arquivo, não a pasta). Nossas versões
adaptadas: `roast`, `muse-create-content` e o núcleo do `write-human`.

| Arquivo em `skills/` | Upstream | Caminho no upstream | Snapshot | Licença | Alterada aqui? |
|---|---|---|---|---|---|
| `roast` | https://github.com/eduardoweberai-cloud/claude-skills | `skills/roast/` | `b0b6bd38` (2026-09-18) | MIT | **Sim** (v2.2.0, arquivos em inglês; estilo via `write-human`) |
| `muse-create-content/SKILL.md` | (interno nosso — roteador dos modos) | — | v1.0.0 (2026-12-30) | MIT | **Sim** (nova entrada; substitui os 2 `create-content-*`) |
| `muse-create-content/references/hooks/pt-br.md` | https://post.yaps.ai/pt-br/ferramentas/500-ganchos-virais-cada-um-gratis/ | https://github.com/richawo/awesome-ai-startup-stack/blob/cc29a23e90eaafeeeb62865aba53dd35415b3b97/resources/marketing-video-hooks.md | `cc29a23e` (coleta 2026-04-20) | CC0-1.0 | Dados intactos (guia/regras no roteador) |
| `muse-create-content/references/hooks/en.md` | https://post.yaps.ai/tools/viral-hook-library/ | https://github.com/richawo/awesome-ai-startup-stack/blob/cc29a23e90eaafeeeb62865aba53dd35415b3b97/resources/marketing-video-hooks.md | `cc29a23e` (coleta 2026-04-20) | CC0-1.0 | Não (dados intactos) |
| `muse-create-content/references/modes/short-video.md` + `production/short/**` | (interno — derivado da skill Projeto Europa Short, sem canal/nicho fixo) | — | v13 (2026-12-23) | MIT | **Sim** (genérica; caminhos relativos à raiz da skill) |
| `muse-create-content/references/qa-publico.md` | (interno nosso) | extraído do ex-`create-content-pt-br` §QA de público | aprovado 2026-12-29 | MIT | **Sim** (fonte única; antes copiado em 4 skills) |
| `muse-create-content/references/storytelling.md` | (interno nosso; skills MIT externas só documentadas) | fusão de `short-video/references/storytelling.md` + regras vox | 2026-12-23/30 | MIT | **Sim** (fonte única short + vox §Vox) |
| `muse-create-content/references/storytelling.md` (§Vox copy gates) | https://github.com/coreyhaines31/marketingskills | `skills/copywriting/SKILL.md` + `references/ai-tells.md` | v2.4.1 (2026-12-30) | MIT | **Sim** (gates destilados: 3 perguntas, claims com unlock, CTA formula, self-check anti-tells; skill completa não vendored) |
| `muse-create-content/references/modes/vox.md` + `production/vox/**` | https://github.com/CK42BB/vox-explainer-skill | `SKILL.md` + `references/` | `7003225` (2026-12-24) | MIT | **Sim** (derivada completa; storytelling/QA de público extraídos para as fontes únicas) |
| `write-human/SKILL.md` | (interno nosso — núcleo comum + roteador) | destilado de caveman + i-have-adhd | v1.0.0 (2026-12-30) | MIT | **Sim** (novo) |
| `write-human/references/modes/terse.md` | https://github.com/JuliusBrussee/caveman | `skills/caveman/` | `c5fea1e0` (2026-12-08) | Apache-2.0 | **2 ajustes** (ver abaixo) |
| `write-human/references/modes/review.md` | https://github.com/JuliusBrussee/caveman | `skills/caveman-review/` | `c5fea1e0` (2026-12-08) | Apache-2.0 | Não* |
| `write-human/references/modes/commit.md` | https://github.com/JuliusBrussee/caveman | `skills/caveman-commit/` | `c5fea1e0` (2026-12-08) | Apache-2.0 | Não* |
| `write-human/references/modes/adhd.md` + `agents/` | https://github.com/ayghri/i-have-adhd | `skills/i-have-adhd/` | `658a9d0f` (2026-12-10) | MIT | Não* |

\* Corpos fiéis; só frontmatter removido, heading trocado e nota de origem/roteamento no topo (e, em `agents/`, o nome `i-have-adhd` → `write-human` modo adhd).

Página da skill `roast` original: https://skillmd.com/skills/eduardoweberai-cloud/roast

## Ganchos (`muse-create-content/references/hooks/`)

A biblioteca de 500 ganchos e 1.500 exemplos vem do `marketing-video-hooks.md` do
[awesome-ai-startup-stack](https://github.com/richawo/awesome-ai-startup-stack), publicado sob
**CC0 1.0** (domínio público, sem exigência de atribuição). O README da coleção credita a
ClipsPal Hook Library como origem dos modelos. O JSON original em inglês está em
https://post.yaps.ai/tools/assets/viral-hooks.json (coleta em 2026-04-20) e preserva o texto
original; a página em PT-BR é uma tradução. Aqui os dois arquivos mantêm os modelos intactos (en e pt-br, dados sem edição); fluxo, guia de
categorias e regras vivem uma vez só no roteador `muse-create-content`. Nenhum gancho foi inventado ou reescrito; só organização e camada de instrução.

## Short (`muse-create-content`, modo `short`)

Skill genérica de short vertical derivada de uma skill interna (Projeto Europa Short),
reescrita para qualquer canal, nicho ou tema: remove regras de canal/região/tema fixo e
mantém o padrão de excelência (caso único datado, hook de história, B≠T, causal≠prova, regra,
CTA, QA de 25 checks). Inclui:

- `references/production/short/scripts/` — Cartesia TTS/clone, tighten, caption_times, align_cuts, timeline, make_music,
  make_sfx e qa_short (25 checks) já generalizados (qualquer idioma/tema/duração via qaSpec).
- `references/production/short/template/remotion/` — projeto Remotion de exemplo, data-driven e com modo `audit` (kit
  próprio; fontes DejaVu em `public/fonts`, licença Bitstream Vera/DejaVu livre).
- `references/production/short/references/remotion-bibliotecas.md` — guia das bibliotecas Remocn, RemotionUI, snapcn
  (grátis MIT; Pro pago), Onda, Remotion Elements (licença Remotion) e Remotion Bits (MIT).
- `references/storytelling.md` — passe único (short + vox): levers/gates e indicação das skills MIT
  `yaxeen/storytelling-skills` e `kobingogo/addictive-storytelling-skill` (nenhum arquivo
  delas foi copiado; só documentação/recomendação). Os caminhos dentro do modo `short` são relativos à raiz
da skill `muse-create-content/`.

## Ajustes no modo `terse` (ex-`caveman`)

Cópia fiel (corpo), com 2 ajustes para funcionar sozinho neste repo (as skills irmãs extra não estão aqui). Os `README.md`
upstream das três skills Caveman foram removidos: regras e exemplos já vivem nos modos; o que era só deles — status sem hook
e a startup policy do Claude Code — foi destilado no `SKILL.md` do `write-human` (Host notes):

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
- `LICENSES/vox-explainer-MIT.txt` — CK42BB/vox-explainer-skill (MIT, Kingsley)

## Como atualizar uma cópia fiel

```bash
git clone --depth 1 https://github.com/JuliusBrussee/caveman.git /tmp/caveman
rsync -a /tmp/caveman/skills/caveman/SKILL.md skills/write-human/references/modes/terse.md
rsync -a /tmp/caveman/skills/caveman-review/SKILL.md skills/write-human/references/modes/review.md
rsync -a /tmp/caveman/skills/caveman-commit/SKILL.md skills/write-human/references/modes/commit.md
git clone --depth 1 https://github.com/ayghri/i-have-adhd.git /tmp/adhd
rsync -a /tmp/adhd/skills/i-have-adhd/SKILL.md skills/write-human/references/modes/adhd.md
```

Depois reaplique os 2 ajustes no `terse`, retire o frontmatter de cada modo e recoloque heading + nota de origem no topo. Atualize os hashes dos snapshots na tabela acima.

## Vox (`muse-create-content`, modo `vox`)

Derivada completa de [CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill)
(MIT, Copyright (c) 2026 Kingsley; texto em `LICENSES/vox-explainer-MIT.txt`). Mantém o
pipeline inteiro do original: script em beats, voz primeiro (VO manda no timing),
keyframes com style anchor, animação/motion, música instrumental, assembly ffmpeg,
estrutura de projeto, `script.json`, `prompts.log`, concorrência, orçamento de
regeneração (~15%) e notas de orquestração, mais o style guide e as receitas ffmpeg
em `references/production/vox/`.

O que removemos, e porquê: **os modelos exatos e o provider único**. Modelos,
endpoints e preços exatos prendem a skill a um provider pago e apodrecem quando eles
mudam. No lugar: `references/production/vox/provider-pipeline.md` descreve capacidades genéricas
(imagem com referência/edição, image-to-video ou motion local ffmpeg, TTS, música
instrumental), o padrão async submit-then-poll, concorrência/retries e orçamento por
fórmula sem preços fixos. O agente usa as ferramentas que realmente tem; motion local
ffmpeg funciona sempre, sem API paga.

O que adicionámos por cima:

- **Formato livre:** curto vertical 9:16, longo horizontal 16:9, quadrado ou outro —
  formato e duração seguem o pedido do usuário, beats escalam com o comprimento.
  Nunca assumir vídeo curto.
- **Setup persona:** sem foto salva, pergunta foto de persona ou edição sem foto;
  escolha salva; visuais variados com identidade preservada, nunca a mesma foto duas
  vezes (~30% em 5–6 momentos no curto, momentos recorrentes no longo).
- **Safe zones:** vertical sem informação nos 20–25% do topo/fundo (info em
  y 25%..75%); outros formatos com margens seguras; todo valor inteiro no frame.
- **Storytelling:** gancho de mistério, revelação tardia, cadeia causal verificada do
  porquê do movimento, adulto iniciante (explicar só o não-óbvio), sem narração de
  mecânica de filing, exemplo concreto em dinheiro, CTA; disclaimer financeiro só na
  descrição, nunca no vídeo.
- **Imagem única por beat**, nunca reutilizada; sem texto/logos dentro de imagens
  geradas (títulos/valores/kinetic type em código — substitui o texto em imagem do
  original); data scenes animadas em código, números nunca contradizem a narração;
  thumbnail/título/conteúdo prometem o mesmo.
- **QA cego obrigatório:** maker ≠ QA, frames a cada ~2s (curto) / ~2–5s (longo) +
  contact sheets, PASS/FAIL com defeitos timestamped, máx. 5 rondas, entregar/agendar
  só após PASS (substitui o QC final pelo próprio maker; os itens dele vivem no QA). Os itens de público duplicados dele (mood, formato/corte, fundo limpo) foram para a fonte única
`references/qa-publico.md`; o loop do modo mantém os checks técnicos do vox.
