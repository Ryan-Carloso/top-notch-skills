# Bibliotecas de componentes Remotion — guia v13

Objetivo: entregar cenas com acabamento melhor **e** mais rápido, reutilizando componentes
prontos (copy-in) em vez de reescrever animação à mão — sem quebrar o audit/QA de 25 checks
nem a identidade visual do short.

Fontes verificadas em **2026-12-23** (preços, nomes e comandos mudam; reconferir antes de instalar).

## Decisão rápida

| Precisa de… | Use | Evite quando |
|---|---|---|
| Tipografia/entrada de título, transição, câmera, shader, cartão/UI de produto, efeito físico | **Remocn** | Componente pesado (cloth, WebGL) em bloco de número/tabela |
| Algo genérico (cenas, primitivos, captions, gráficos, transições, 3D, mapas) e busca por CLI | **RemotionUI** | Não precisa de mais uma camada: se o kit próprio já resolve, fique nele |
| Vídeo de software: chat de IA, terminal, celular/laptop, cursor, text reveal, cena de produto | **snapcn** | Caso de finanças sem tela de software; qualquer item **Pro** (pago) sem autorização |
| Motion design consistente/premium, data-driven: StatCard, CountUp, BarChart, LineChart, Timeline, TitleCard, EndCard, captions, transições | **Onda** | Bloco que precisa de efeito físico/exagerado (confete, colapso 3D) |
| Elementos oficiais do Remotion: Number Counter, charts, captions, lower thirds, backgrounds, storytelling elements (Polaroid, On-Screen Messages, News Article Highlight, Speed Lines) | **Remotion Elements** | Projeto com Remotion < 4.0.542 (atualizar antes) |
| Texto animado, partículas, cenas 3D, gradient transitions, typing/code block | **Remotion Bits** | Partículas/3D em cena com fonte pequena ou render de auditoria pesado |

Regra de ouro: **um componente por função**. Não empilhar Onda + RemotionUI + snapcn fazendo a
mesma entrada/saída no mesmo bloco (vira visual "colcha de retalhos" e soma movimento de fundo).

## Fluxo de adoção (6 passos)

1. **Buscar no índice/CLI** (nunca carregar o catálogo inteiro no contexto):
   `grep` no `llms-components.txt`/`index.md` ou `search --json` / `find --json`.
2. **Escolher o mais simples** que resolve o bloco; anotar nome, lib e licença.
3. **Instalar só ele** (copy-in para `components/…` ou `.element.tsx`; `--dry-run` antes quando existir).
4. **Adaptar ao `story.json`** — zero texto fixo de exemplo; números/textos vêm de `data`/`factSheet`.
5. **Audit (`audit:true`)**: componente de fundo/sweep/overlay desliga; o movimento forte do bloco
   continua vindo do conteúdo (`movement_content_*` ≥70% visual / ≥20% forte por bloco principal).
6. **Registrar** no fim deste arquivo (tabela "Componentes adotados") e rodar QA 25/25 + negativos.

## Remocn

- **O que é:** animações, transições, câmera, shaders, "graphic looks" e blocos de UI para Remotion; 200+ componentes instaláveis via shadcn registry. Cada componente documenta `length` em frames a 30 fps e `Vibe` (premium/tech/playful/paper/social).
- **Melhor para:** `impact-shake` (título/valor batendo na tela), `stage` (screenshot/plano 3D), `dolly-zoom`, `exploded-view`, `frosted-clear` (revelar número grande), `blueprint`, `x-ray-scan`, `long-shadow`, `led-ticker`, shaders (`shader-mesh-gradient`, `shader-grain-gradient`, `shader-warp-*`), UI blocks (`ai-prompt-flow`, `chat-flow`, `checkout-flow`), `simulated-cursor`, `keystroke`, `confetti` (só se o tom pedir).
- **Instalar:** `npx shadcn@latest add @remocn/<name>` → cai em `components/remocn/`; `registryDependencies` instala em cascata.
  Alternativa em uma composição só (cópia editável): `npx remotion elements use <docs-url> --composition Story` (Remotion ≥ 4.0.542; ver `--yes`, `--dry-run`).
- **Catálogo/índice:** https://remocn.dev/docs/components · índice texto: https://remocn.dev/llms-components.txt · docs de um componente: `https://remocn.dev/docs/<secao>/<nome>.md`
- **Licença:** MIT (`https://github.com/Remocn/remocn`).
- **Atenção:** componentes com `Vibe: playful/paper` (confetti, clay, papel) brigam com o tom financeiro sóbrio — usar só em punchline/CTA aprovado. `cloth-reveal` e shaders full-frame são caros no render.

## RemotionUI

- **O que é:** 206 componentes copy-paste em trilhas: 53 cenas, 51 primitivos, 38 data & media, 21 composições, 18 transições, 11 paths/shapes, 8 maps/device, 5 shaders, 1 3D. Cada componente é verificado por render (determinismo, frames reais).
- **Melhor para:** composições prontas (ex.: `social-clip` 9:16 com hook, audiogram, captions, end card), text reveals (`split-text-chars`), charts/data, transitions, device mockups, mapas. CLI de busca é rápido para achar pelo objetivo visual.
- **Instalar:**
  ```bash
  npx remotion-ui@latest init --existing --agent-skill   # no projeto Remotion existente; instala CLI config + skill do agente
  npx remotion-ui@latest search -q "caption" --json
  npx remotion-ui@latest add social-clip
  # ou via shadcn:
  npx shadcn@latest add @remotionui/social-clip
  ```
  `doctor` diagnostica config/aliases. Telemetria anônima: desligar com `REMOTION_UI_TELEMETRY=0` ou `DO_NOT_TRACK=1` (CI já desliga).
- **Índices:** https://remotionui.com/ai/components.json · https://remotionui.com/llms.txt · docs https://remotionui.com/docs/components/browse
- **Licença:** MIT (`https://github.com/riaz37/remotion-ui`).
- **Atenção:** `init --existing` mexe em config/aliases do projeto — fazer em branch e conferir `git diff`; componente de shader/3D/shader full-frame pesa no render.

## snapcn

- **O que é:** registry shadcn de 73 componentes Remotion **grátis (MIT)** + 95 **Pro (pagos)** focados em vídeo de produto/software. Código copiado para `components/snap-cn/`; sem Tailwind obrigatório (estilos inline via `theme`); sem runtime dependency.
- **Melhor para:** demonstrar produto/software: `text-reveal`, `type-morph`, `punch-lines`, `word-flip`, `hello-zoom`, `tracking` de texto; `word-captions`/`karaoke-captions`; `terminal-simulator`; `laptop-frame`/`phone-frame`/`phone-stack`; `cursor-track`/`click-type`/`button-press`; `answer-stream`/`prompt-send`/`agent-steps` (chat de IA); transição `dot-bloom`; cenas (`hero-launch`, `announce-title`, `count-grid`, `card-rail`).
- **Instalar:** projeto Remotion precisa de `components.json` (init do shadcn) e então:
  ```bash
  npx shadcn@latest add @snapcn/text-reveal
  # skill de agente da própria lib:
  npx skills add snapcndev/snapcn
  # componentes grátis também via Remotion Elements:
  npx remotion elements use <docs-url> --composition Story --yes
  ```
- **Índice:** https://snapcn.dev/llms-components.txt · catálogo https://snapcn.dev/docs/components · docs por componente `https://snapcn.dev/docs/<secao>/<nome>.md`
- **Licença:** MIT nos 73 grátis (`https://github.com/shadcn-labs/snapcn`); **Pro é pago** — não usar sem autorização explícita. Conferir a lista grátis no índice antes de escolher.
- **Atenção:** metade das cenas boas é Pro; checar badge. Componentes de "launch" (logos de marca, followers) fogem do tom do short — só se o caso for de empresa de tecnologia.

## Onda

- **O que é:** 70 componentes + 18 transições com uma linguagem de movimento única (spring calmo, sem overshoot, stagger canônico de 4 frames, tokens `COLOR/FONT/SPACING`, `seededRandom` determinístico, primitivas `Surface`/`Glow`/`GridField`). Copy-in, Zod-typed, foundation vem junto.
- **Melhor para:** todo o visual "de dados premium":
  - Dados: `stat-card`, `count-up`, `bar-chart`, `line-chart`, `pie-reveal`, `progress-bar`, `timeline`, `captions`.
  - Cenas: `title-card`, `quote-card`, `chapter-card`, `end-card`, `lower-third`, `logo-sting`.
  - Entradas: `blur-reveal`, `word-stagger`, `tracking-in`, `typewriter`, `mask-reveal`, `matrix-decode`, `slot-machine-roll`, `stagger-group`.
  - Ênfase/gráficos: `highlight`, `underline`, `shimmer-sweep`, `draw-on`, `callout`, `icon-pop`, `node-graph`, `bounding-box`, `spotlight-card`.
  - Interface: `code-block`, `code-diff`, `terminal`, `browser-frame`, `device-frame`, `cursor`, `progress-steps`, `pulsing-indicator`, `kanban-board`, `pricing-card`, `bento-grid`, `split-screen`, `input-field`, `button`.
  - Atmosfera/câmera/mídia: `mesh-gradient`, `dynamic-grid`, `grain-overlay`, `vignette`, `ken-burns`, `parallax`, `camera-shake`, `spotlight`, `marquee`, `video-clip`, `image-reveal`, `audio-clip`, `audio-visualizer`.
  - Transições (`<TransitionSeries>`): `crossFade`, `morph`, `dipToColor`, `blur`, `wipe`, `clockWipe`, `iris`, `flip`, `expandMorph`, `slide`, `push`, `depthPush`, `devicePullback`, `zoom`, `chromaticAberration`, `gridPixelate`, `glassWipe`, `typeMask`.
- **Instalar:** `npx ondajs add <name>` (fonte copiada para o projeto; foundation puxado automaticamente).
- **Catálogo:** https://remotion.onda.video/docs/catalog · componentes interativos https://remotion.onda.video/components · helpers de agente (`compositionJsonSchema`, `CANVAS_PRESETS`, `summarizeRegistryAsMarkdown`): https://remotion.onda.video/docs/composing-agent-helpers
- **Licença:** MIT (`https://github.com/degueba/onda`).
- **Atenção:** visual autoral (restraint, um acento); não misturar com componentes de outra lib no mesmo bloco. Para fontes/cores do short, sobrescrever tokens (`--onda-*`) em vez de editar cada componente.

## Remotion Elements (oficial)

- **O que é:** biblioteca oficial de Elements editáveis para Remotion Studio; cada docs page tem o comando de instalação e o código-fonte. Instalar com `npx remotion elements use <url> --composition <id> --yes` (Remotion **≥ 4.0.542**; `--dry-run` e `--package-manager` em ≥ 4.0.543). O comando baixa o payload, lista arquivos/pacotes/assets, cria `.element.tsx` ao lado da composição, salva assets em `public/` e insere no frame 0.
- **Flags úteis:** `--composition <id>`, `--element <slug>`, `--yes`/`-y`, `--dry-run`, `--overwrite`, `--package-manager npm|pnpm|yarn|bun`, `--public-dir`.
- **Melhor para:** `Number Counter`, `Horizontal/Vertical Bar Chart`, `Line Chart`, `Pie Chart`; captions (`Basic`, `Rounded`, `Moving Pill`, `Popping Word`, `Word Highlight`); backgrounds (`Liquid Contours`, `Moving Waves`, `Notebook Paper`, `Paper Texture`); overlays (`Name Lower Third`, `Location Lower Third`, `Social Safe Zones`); storytelling (`News Article Highlight`, `On-Screen Messages`, `Polaroid Pictures`, `Speed Lines`); text effects (`Circle Marker`, `Crossed Off`, `Strike Through`, `Text Marker`); `Shine`, `Peel`, `Tear apart`; YouTube elems.
- **Índice:** https://www.remotion.dev/elements/index.md · libs https://www.remotion.dev/elements/libraries
- **Licença:** licença do Remotion (não MIT; remotion.dev/license) — conferir uso comercial da empresa; Elements em si são gratuitos no Studio.
- **Atenção:** Elements oficiais são genéricos e "limpos"; ótimos para número/counter/legenda/lower third, mas o kit do `template/remotion` já é mais específico — usar como fallback ou peça isolada (ex.: `Number Counter` no B, `News Article Highlight` no T). Sempre conferir `--dry-run` antes.

## Remotion Bits

- **O que é:** kit open-source de componentes/bits para Remotion: 46 bits no catálogo (texto animado, partículas, 3D, gradientes, contadores, gráficos, code block) + primitivas (`AnimatedText`, `StaggeredMotion`, `GradientTransition`, `ParticleSystem`, `Scene3D`, `AnimatedCounter`, `TypeWriter`, `CodeBlock`, `MatrixRain`).
- **Melhor para:** `AnimatedText` (char/word/line), `AnimatedCounter`, `TypeWriter`, `CodeBlock`; partículas (fireflies, snow, fountain) e cenas 3D (`Scene3D`, carousel 3D, terminal 3D) quando o caso pedir; `GradientTransition` para fundo.
- **Instalar (copy-in):**
  ```bash
  npx jsrepo init https://unpkg.com/remotion-bits/registry.json
  npx jsrepo add animated-text
  # ou pacote npm: npm i remotion-bits
  ```
  Busca/CLI/MCP:
  ```bash
  npx remotion-bits find "3d cards" --json
  npx remotion-bits fetch bit-fade-in --json
  npx remotion-bits mcp
  ```
- **Catálogo:** https://remotion-bits.dev/docs/bits-catalog · getting started https://remotion-bits.dev/docs/getting-started
- **Licença:** MIT (npm `remotion-bits` 0.2.1; repo `https://github.com/av/remotion-bits` sem arquivo LICENSE na raiz, mas package.json declara MIT).
- **Atenção:** bits de partículas/3D são os mais pesados no render e contam movimento de fundo (não de conteúdo) — no audit precisam desligar. Preferir 2D/texto para o núcleo financeiro; 3D só em abertura/CTA se valer o custo.

## Mapa por bloco (sugestão)

| Bloco | 1ª escolha | 2ª opção | Evitar |
|---|---|---|---|
| A — gancho | Clipe do apresentador (opcional) + overlay `impact-shake` (Remocn) ou `punch-lines` (snapcn), ou kit `hook` | `TitleCard`/`WordStagger` (Onda), `split-text-chars` (RemotionUI) | texto de exemplo, data/local/título no 1º frame |
| B — assimetria | `StatCard` + `CountUp` + `BarChart` (Onda) | `Number Counter`/`Horizontal Bar Chart` (Elements), `frosted-clear` (Remocn) | `confetti`, `playful/paper` |
| T — twist | `Timeline`/`CodeBlock`/`StatCard` (Onda), `stage`/`exploded-view` (Remocn) | `terminal-simulator` (snapcn) se software; `Line Chart` (Elements) | empilhar 3 libs no mesmo beat |
| F — regra | `StaggerGroup`/`ProgressSteps`/`ChapterCard` (Onda) | `long-shadow`/`led-ticker` (Remocn), `Name Lower Third` (Elements) | animação de fundo competindo com os 3 cartões |
| G — CTA | `EndCard`/`Button` (Onda) | `button-press` (snapcn), `simulated-cursor` (Remocn) | CTA novo por episódio |
| Transições | Onda `TransitionSeries` (`wipe`, `blur`, `push`, `glassWipe`) | RemotionUI transitions, `dot-bloom` (snapcn) | transição diferente a cada corte |
| Fundo | Onda `MeshGradient`/`DynamicGrid`/`GrainOverlay` | Remocn shader leve; Remotion Bits gradient | shader full-frame pesado no audit |
| Legendas | `Captions` própria | `word-captions` (snapcn) / Elements captions — **só** se passar no `qa_short.py` (≤2 linhas, ≤56 chars, `captionTimes`) | legenda que muda layout/`sourceBox` |

## Regras para não quebrar audit/QA

- **Determinismo:** função pura do frame (`useCurrentFrame`/`interpolate`/`spring`/`random(seed)`).
  Proibido `Math.random()`, `Date.now()`, `setTimeout`, `fetch` ou fonte/imagem remota em render.
- **Audit:** `audit:true` liga `staticBg` (fundo congelado, sem legendas/overlays). Todo componente
  de terceiro que seja fundo/sweep/overlay deve checar `AuditContext` e desligar; componente de
  conteúdo pode continuar animando (e conta positivamente para `movement_content_*`).
- **Layout:** 1080×1920, 30 fps; fontes 32 px; ≤2 linhas; conteúdo y≈150–1260; ≤3 números-herói
  por bloco; nada de colisão pílula/selo×título.
- **Dados:** `story.json` é a fonte; componentes recebem números/textos via props — nunca texto
  de exemplo da lib nem métrica inventada.
- **Hash do kit:** se o componente for parar em `src/kit/`, o hash precisa ser idêntico em
  `video3`, `video4` e `template` (regra 7 da régua). Adicionar em commit único de kit.
- **Dependência:** preferir copy-in (`shadcn`, `jsrepo`, `remotion elements use`) a import de
  pacote runtime; se usar npm (ex.: `remotion-bits`), fixar versão no `package.json`.
- **snapcn Pro:** pago; só usar com autorização. Validar no índice se o componente é grátis.

## Velocidade

- Índices grandes ficam fora do contexto: `grep`/`rg` no `llms-components.txt` (baixado para
  uma pasta local `_catalogs/` ao lado deste arquivo, se quiser offline — não versionada)
  ou `search --json` / `find --json`.
- Instalar só o componente do bloco; não instalar o catálogo inteiro.
- Reusar o mesmo kit e os mesmos componentes entre episódios (hash estável) — zero retrabalho.
- Fontes/assets por `staticFile()`; evitar `delayRender` por rede.
- Render: `--concurrency=1` se a RAM apertar; auditoria `--scale=0.5 --crf=28`; master CRF 24–26 preset slow (já no fluxo).
- Componente que exige Three.js/WebGL/partículas: só se o ganho visual justificar o tempo de render; medir um frame ou um trecho antes de renderizar o vídeo todo.

## Componentes adotados (preencher a cada vídeo)

| Data | Bloco | Componente | Lib + versão | Licença | Arquivo no repo | Passou audit/QA? |
|---|---|---|---|---|---|---|
| | | | | | | |

## Links

- Remocn: https://remocn.dev/docs/components · https://remocn.dev/llms-components.txt · https://github.com/Remocn/remocn
- RemotionUI: https://remotionui.com · https://remotionui.com/ai/components.json · https://remotionui.com/llms.txt · https://github.com/riaz37/remotion-ui
- snapcn: https://snapcn.dev · https://snapcn.dev/llms-components.txt · https://github.com/shadcn-labs/snapcn
- Onda: https://remotion.onda.video/docs/catalog · https://remotion.onda.video/docs/composing-agent-helpers · https://github.com/degueba/onda
- Remotion Elements: https://www.remotion.dev/elements/index.md · https://www.remotion.dev/elements/libraries · https://www.remotion.dev/docs/cli/elements/use
- Remotion Bits: https://remotion-bits.dev/docs/getting-started · https://remotion-bits.dev/docs/bits-catalog · https://github.com/av/remotion-bits
