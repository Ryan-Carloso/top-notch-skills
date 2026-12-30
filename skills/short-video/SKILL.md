---
name: short-video
description: "Produz Shorts/vídeos verticais 1080×1920 (30 fps, ~30–55 s) em padrão de excelência para qualquer nicho, canal ou tema: um único caso real com data, gancho de história com anomalia, B que mostra a assimetria sem entregar a causa, twist T que nomeia a causa e o mecanismo, regra no F, CTA no G, animação Remotion data-driven, voz Cartesia, trilha/SFX próprios, legendas ≤2 linhas e QA de 25 checks com factSheet. Inclui bibliotecas de componentes Remotion (Remocn, RemotionUI, snapcn, Onda, Remotion Elements, Remotion Bits) e passe de storytelling. Use para criar, roteirizar, animar, revisar ou testar qualquer short/vídeo curto vertical, em PT-BR ou no idioma do brief."
---

# Short Video — padrão de excelência

Skill genérica: funciona para qualquer canal, nicho ou tipo de conteúdo (história, negócios,
ciência, tech, comportamento, esporte, curiosidades etc.). **Idioma, nicho, tom, apresentador,
CTA e termos proibidos vêm do brief do usuário** (padrão: PT-BR). Onde este arquivo diz
“caso” e “fonte”, vale para qualquer tema.

## Resultado

Vídeo vertical 1080×1920, 30 fps, **30–55 s** (alvo definido em `qaSpec.durationRangeS`),
no idioma do brief, sobre **um único caso real** (pessoa nomeada/anônima declarada ou
empresa/entidade com decisão/evento datado), com **paradoxo falado e mostrado em ≤ `hookLimitS`**
(padrão 4,0 s; alvo prático 2,5–3,8 s para caber sujeito + ação + erro + consequência), **B que apresenta a assimetria/prova sem revelar a causa**, **T (twist) que
nomeia a causa literalmente e conclui a frase causal até 45% da duração**, regra no F e CTA
no G — com ou sem bloco de aprofundamento depois de T (≤5 s).

O que se replica é o **jeito de contar e editar**: um caso com data, **gancho de história**
(gente + ação + erro + surpresa) e não número seco, B que só mostra a assimetria (sem afirmar
o óbvio), T que entrega o inesperado, contabilidade simétrica e causal, números que fecham na
tela, fonte legível, regra memorável no F e fonte rastreável em `factSheet`. Cada vídeo usa
uma história nova.

**Gancho (regra de ouro):** o primeiro frame do A **não é uma tela de título** (nada de data,
localização ou título institucional no topo); a primeira coisa que o espectador ouve é o
gancho de história, e a primeira frase precisa ter **quem fez o quê, por engano (ou decisão
inesperada), e o que ninguém espera**. Ex.: “Uma gigante da música pagou US$ 347 mil a mais.
Sem querer. O fundo não devolveu. Guardou tudo.” Proibido: número seco (“Mills Music Trust:
US$ 2,47 virou US$ 0,99”) e afirmação óbvia (“os outros não eram royalties” / “parte era X, o
resto não era X”).

**Passe v13 (componentes + storytelling):**
- **Storytelling:** antes de fechar o roteiro, passar gancho e estrutura pelas **6 alavancas +
  5 gates** (Stop/Stay/Feel/Finish/Send) de `references/storytelling.md`. É diagnóstico de
  estrutura/gancho: **nunca altera fatos, números, atribuição ou a régua B≠T**; em conflito,
  vale este SKILL.md.
- **Remotion:** antes de codar cena ou efeito na mão, consultar `references/remotion-bibliotecas.md`
  e reutilizar um componente de **Remocn, RemotionUI, snapcn, Onda, Remotion Elements ou Remotion
  Bits**; ou use o kit do `template/remotion` (já data-driven e compatível com o QA). Componente
  externo entra como código copiado no repo, data-driven pelo `story.json`, e passa pelas mesmas
  regras de audit/QA do kit próprio (seção 5.0).

## Régua 10/10 (não entregar abaixo disso)

1. **Roteiro/storytelling:** **um único caso real** com decisão/evento datado; nunca juntar
   protagonistas/épocas. Usar o verbo da fonte (“informou”, “alegou”, “pretende”, “intends”).
   O **A** é uma história chocante em uma frase (sujeito + ação + erro + consequência
   inesperada), nunca um número seco nem uma constatação óbvia. O **B** mostra a **assimetria**
   em números (ou a prova que cria o mistério) sem afirmar o óbvio e sem entregar a causa; o
   **T** revela o inesperado **depois** da linha do distribuído/resultado; o **F** fecha a regra.
2. **Explicação/mecanismo:** 3 passos concretos (quem paga / o que não bate / número que
   prova — ou o equivalente do tema), com contabilidade simétrica e causal. Nunca chamar
   resultado contingente de “lucro”; usar o termo exato da fonte e explicar em linguagem
   simples.
3. **Ritmo/retenção:** hook ≤ `qaSpec.hookLimitS` (padrão 4,0 s; alvo prático 2,5–3,8 s,
   medido no WAV; só use limite 2,0 s se o brief pedir take ultracurto, sem exigir sujeito +
   ação + erro + consequência completos; se precisar, take separado com `atempo` leve só no
   hook, ≤1,14×, documentado);
   tese ≤ `qaSpec.thesisLimitS` (padrão 14 s); **causal ≤45%** (a frase que nomeia a causa, e
   não uma frase de reserva); **proof > causal** (a prova completa vem depois, ≤30 s); twist
   começa ~25–35%; punchline antes de ~45%; duração dentro de `qaSpec.durationRangeS`.
4. **Originalidade:** registrar checagem datada no idioma do brief, incluindo **explicadores
   automáticos de IA** e syndication (não chamar tudo de “recap”). Se o caso tem 48–72 h,
   declarar que a vantagem é de janela, não fosso.
5. **Animação:** movimento visual ≥70% e forte ≥20% no vídeo principal **e, no render de
   auditoria com fundo congelado/sem legendas ou overlays, ≥70% visual e ≥20% forte em cada
   bloco principal** (todos menos `cta`). O movimento forte deve vir de **conteúdo** (shimmer/
   varredura em cartões e linhas, barras, recibos, contadores, ícones), não de fundo/legenda.
   Fontes de fonte em **32 px**, **≤2 linhas** no frame renderizado; conteúdo entre y≈150–1260;
   evitar colisões pílula/selo×título; ≤3 números-herói por bloco.
6. **Vídeo/áudio/legendas:** 1080×1920, 30 fps, H.264 + AAC, tamanho em
   `qaSpec.sizeRangeMB` (padrão 3–25 MB); voz Cartesia (id padrão ou clone do apresentador);
   música/SFX próprios; **−14 ±0,6 LUFS e TP ≤ −1 dBTP**; legendas ≤2 linhas e ≤56 caracteres
   medidas no frame; `captionTimes` reproduzíveis; `cutSec` validado em pausa/fronteira.
7. **Skill/replicabilidade:** kit Remotion data-driven; mesmo hash de `src/kit/` entre
   episódios/template; `qa_short.py` com **25 checks**, `factSheet` rastreável, needles por
   fronteira de token, `proof` posterior a `causal`, auditoria de fonte renderizada
   (`sourceBox`), auditoria de movimento só de conteúdo (`--motion-video`) e negativos
   obrigatórios.

## Regras que não se negociam

1. **Um caso só, história real.** Sem misturar pessoas/empresas/épocas; sem cartaz, fala ou
   detalhe inventado; verbos de atribuição (“informou/pretende/alegou”) mantidos na fala e na
   tela.
2. **Lente do brief.** O brief define o ângulo (ex.: “quem paga por isso?”, “o que mudou?”,
   “quem lucrou?”). Se não houver lente explícita, escolha uma pergunta clara de consequência
   e mantenha do A ao F.
3. **B ≠ T.** O B pode mostrar o total e a parte que parece não fechar; **não pode** conter as
   palavras que entregam a causa/consequência (no caso-exemplo: “erro”, “desconto”, “offset”,
   “reserva”, “clerical”). Defina no início do roteiro a lista de palavras proibidas do B e
   verifique: `grep -iE "erro|descont|offset|reserva|clerical"` no bloco B (fala, legenda,
   tela, fonte) = 0 (troque a lista conforme o caso).
4. **Causal ≠ prova.** O `--causal` aponta o chunk que nomeia a causa (T inicial); `--proof`
   aponta o chunk que fecha a conta/valor final, obrigatoriamente **posterior** ao causal no
   mesmo bloco twist. `proof == causal` é reprovado.
5. **Sem “pergunta”/“resposta”** na fala, legenda, tela ou em qualquer texto do `story.json`
   (o `qa_short.py` reprova as duas palavras no JSON); terminar com afirmações.
6. **Contabilidade simétrica e causal:** cada linha da soma fecha; o que é reserva não é
   despesa paga; o que é adiamento/offset futuro não é dinheiro distribuído.
7. **Números e fontes:** no máximo 3 números-herói por bloco; fale arredondado só quando a
   legenda refletir o arredondamento e a tela mostrar o exato; fontes em **32 px**, ≤2 linhas,
   ≤24 palavras, ≤4,5 palavras/s, com `sourceAt` e `sourceBox` explícitos; termo técnico
   explicado em linguagem simples.
8. **Brief/escopo:** idioma, região e termos proibidos vêm do brief; nunca cite nomes,
   regiões, marcas ou concorrentes que o brief proíba. Sem brief, não invente restrições
   geográficas.
9. **Voz e apresentador:** Cartesia (`cartesia_tts.py`); `cartesia_clone_voice.py` é opcional
   para clonar a voz do apresentador a partir de um clipe; produção pode usar clipe real do
   apresentador no A e clone no B–G; modo teste sem clipe usa TTS em A–G. Se o hook for
   acelerado com `atempo`, documentar (≤1,14×) e manter os demais blocos na velocidade
   original.
10. **Animação e som:** Remotion; trilha/SFX próprios; fundo vivo + conteúdo com shimmer/
    varredura próprios; `LightSweep` discreto (≤0,06); sem cartão-parágrafo; wipe + whoosh
    entre blocos.
11. **Gate de aprovação:** **MP4 final → QA 25/25 → teste cego → aprovação explícita
    registrada → agendar/publicar**. Sem aprovação, não agendar. Agendamento antigo sem
    aprovação registrada: sinalizar, não apagar sozinho.
12. **Sem autodeclaração:** “candidato em QA” até QA + teste cego + veredito do loop; teste
    com LLM é “simulado”; humano (N≥10) e retenção são pendências declaradas.
13. **Bibliotecas e storytelling:** bibliotecas só das fontes listadas em
    `references/remotion-bibliotecas.md`, código copiado (copy-in) e licença registrada —
    `snapcn` Pro pago não usar sem autorização; o passe de storytelling
    (`references/storytelling.md`) não muda fatos, números nem a régua B≠T.

## Estrutura de blocos (alvo padrão ~40–45 s; ajuste em `qaSpec`)

| Bloco | Tempo típico | Máquina | Função |
|---|---|---|---|
| A | 3,5–5 s (hook ≤ `hookLimitS`, padrão 4 s) | `hook` | **Gancho de história chocante:** sujeito + ação + erro/decisão + consequência inesperada. Sem data/local/título no 1º frame. |
| B | 5–8 s | `mechanism` | **Assimetria, não obviedade:** números/cartões que criam o mistério sem entregar a causa (palavras proibidas do B = 0). Fonte 32 px. |
| T | 14–18 s | `twist` | **Revelação inesperada:** causa + mecanismo literal + consequência; causal no 1º chunk; prova em chunk posterior; punchline opcional. Fonte 32 px. |
| F | 7–10 s | `rule` | Regra em 3 cartões + chip com o dado-chave + fonte 32 px. |
| G | 4,5–6,5 s | `cta` | CTA único, casado ao objetivo do brief. |

Timeline: `voiceDur = ceil(wav_dur × fps) + 2`; no `template/remotion` o `timeline.py` calcula
`start/dur/voiceStart/captionTimes` a partir dos WAVs (voiceStart absoluto = início do bloco).

## Fluxo

### 1. Pesquisa e dossiê

- Fonte primária (documento oficial, órgão público, jornal sério, arquivo histórico). Salvar
  URL, data e trecho literal **no `factSheet` do `story.json`**.
- Checar concorrência no idioma do brief incluindo explainers automáticos de IA (Fazen,
  BriefTape, syndication, recaps) e registrar data/URL; declarar a janela real.
- **Conferir o próprio documento inteiro:** texto de abertura pode contradizer o quadro. Se
  houver contradição, não usar o número disputado; usar o quadro/fonte primária e registrar no
  dossiê.
- `qa_short.py` exige `factSheet` com `date` (data da fonte, `YYYY-MM-DD`, 2024-01-01..2026-12-31),
  `literal` ≥20 chars contendo o `value`, `url` https real e `needles` com ≥1 número; os
  needles precisam aparecer literalmente (fronteira de token, casefold) no chunk indicado.
  Use fontes recentes (2024–2026) para citar fatos históricos.

### 2. Roteiro (story-first)

0. **Preencher a espinha da história só com fatos** (`references/storytelling.md`): escolher
   UM framework pelo tipo de caso (Pixar/Story Spine para empresa/entidade; Jornada do Herói
   em 4 estágios para pessoa/decisão; Freytag para a tensão do T; Pirâmide Invertida para
   B/fonte). Preencher com fatos, marcar buracos, nunca inventar.
0b. **Passe de storytelling** (`references/storytelling.md`): conferir as 6 alavancas
   (curiosity gap, emotional mirror, conflict engine, relatability, pattern+surprise,
   three-act), as 3 camadas do gancho (frame visual + fala + overlay) e os 5 gates
   Stop/Stay/Feel/Finish/Send. Escolher 1 arco emocional (Man in a Hole / Icarus / Oedipus) e
   registrar o bookend (o F repete a frase/número do A). Se `addictive-storytelling`
   estiver instalada, rodar `lint_story.py --mode short-video --max-seconds <dur> --strict`
   antes de fechar; corrigir P0 e justificar P1. O passe só reordena/encurta/afia o que é fato
   — proibido inventar detalhe, pergunta retórica ou promessa que o T não pague.
1. Três frases: protagonista/decisão datada → paradoxo → twist causal.
2. **B termina com pergunta implícita, T responde.** B nunca contém as palavras que entregam a
   causa (lista no item 3 das regras).
3. A: ≤ hookLimit, primeira frase com protagonista e números uma vez; pode usar dois takes de
   voz (hook + complemento) e `atempo` ≤1,14 no hook se o TTS variar.
4. T: chunk 0 = frase causal (nomeia a causa e a atribuição da fonte); chunk seguinte =
   mecanismo; depois consequência/valores; punchline falada opcional. Marcar `proof` = chunk
   que fecha a prova, `causal` = chunk 0.
5. F: 3 cartões + chip com o dado-chave + fonte 32 px.
6. Medir tempos e rodar `qa_short.py` cedo; não gravar/animar antes de a régua fechar.

### 3. Voz (Cartesia)

- Chave em `CARTESIA_API_KEY` ou arquivo fora do repo (`--key-file`); **nunca imprimir nem
  commitar a chave**.
- **Meça palavras/s antes de fechar o roteiro:** a voz padrão PT-BR do Cartesia em `--speed 1.10`
  rende ~2,4–2,8 palavras/s (169 palavras ≈ 59 s). O teto prático da API é **~1.5** de speed;
  com 1.40–1.50 fica ~3,4–3,9 palavras/s. Para 30–40 s, planeje **~110–140 palavras** (ou
  menos) e confira a duração real do WAV. Se passar do alvo, **corte palavras** — não conte
  só com speed/`atempo`.
- Por bloco, um texto em `segments.json` (`{"a": "...", "b": "...", ...}`):
  ```bash
  python3 scripts/cartesia_tts.py --out build/voice --segments segments.json \
    --speed 1.45 --language pt --key-file /caminho/da/chave [--voice-id ID]
  for id in a b t f g; do
    python3 scripts/tighten_voice.py --in build/voice/$id.mp3 \
      --out template/remotion/public/story/voice-$id.wav
  done
  ```
  `cartesia_clone_voice.py --media host.mp4 --out voice-clone.json --name "Host" --language pt`
  clona a voz do apresentador (opcional) e devolve `--voice-id`.
- `caption_times.py`/`timeline.py`: `captionTimes` reproduzíveis a partir do WAV;
  `afterSeg` para pausas; `cutSec` para cortes em frase; QA valida `cutSec` e reproduz
  `captionTimes` (≤1 frame).
- **Fallback de alinhamento (`align_cuts.py`):** depois do `tighten_voice.py`, o TTS costuma
  deixar pausas de frase <0,11 s que `speech_segments()` funde; com menos pausas que fronteiras
  de chunk, o `caption_times` interpola por sílabas e dá durações irreais (ex.: 0,2 s/0,97 s nos
  últimos chunks). Nesse caso rode antes do `timeline.py`:
  ```bash
  python3 scripts/align_cuts.py --story projeto-video/src/story/story.json \
    --wav-dir projeto-video/public/story --write
  ```
  Ele escolhe `cutSec` por bloco no vale de energia RMS mais próximo do alvo silábico
  (`at_dip <= 0.35 × mediana`, ou pausa/fronteira), arredonda no frame e regrava `cutSec`; depois
  o `timeline.py` recalcula `captionTimes` e o `qa_short.py` valida `cutsec_valid`.
- TTS varia entre gerações; se o hook passar do limite, gerar take separado/encurtar; `atempo`
  leve só no hook se inevitável.

### 4. Trilha e SFX

```bash
python3 scripts/make_music.py --duration <segundos+3> --out template/remotion/public/story/music.wav
python3 scripts/make_sfx.py --out template/remotion/public/story/sfx
```
Música 104 BPM, volume 0.085; SFX ancorados nos beats, sem mascarar voz.

### 5. Remotion: kit data-driven + template

Copie `template/remotion/` para o projeto do vídeo (ex.: `cp -R template/remotion projeto-video`)
e preencha `src/story/story.json`. Formato completo no `template/remotion/README.md`.

```
src/kit/AuditContext.tsx    contexto do render de auditoria (fundo congelado, sem legendas/overlays)
src/kit/primitives.tsx      Backdrop, LightSweep, ContentSweep, SourceText, Captions, ProgressBar
src/kit/machines.tsx        Hook, Mechanism, Twist, Rule, Cta (data-driven)
src/kit/StoryRenderer.tsx   toca voz/SFX/música e renderiza cenas
src/story/story.json        roteiro + tempos + captionTimes + qaSpec + factSheet
src/Root.tsx                Composition Story (props audit)
scripts/timeline.py         calcula start/dur/voiceStart/captionTimes a partir dos WAVs
```

```bash
cd projeto-video
python3 ../../scripts/timeline.py --story src/story/story.json --wav-dir public/story --write
npx remotion render src/index.ts Story out/story.mp4 --codec=h264 --crf=20 --concurrency=1
npx remotion render src/index.ts Story out/story-audit.mp4 --codec=h264 --crf=28 --scale=0.5 \
  --concurrency=1 --props='{"audit":true}'
```

#### 5.0 Bibliotecas de componentes (usar antes de codar)

Ordem: **buscar no índice → instalar só o componente → adaptar dados do `story.json` → render
audit (`audit:true`) → QA 25/25**. Guia completo, catálogo e comandos em
`references/remotion-bibliotecas.md`.

| Precisa de… | Biblioteca | Instalar / buscar |
|---|---|---|
| Tipografia, transições, câmera, shaders, cartões e UI de produto | **Remocn** (MIT) | `npx shadcn@latest add @remocn/<name>` · índice `https://remocn.dev/llms-components.txt` |
| Componente generalista: cenas, primitivos, captions, gráficos, transições, 3D | **RemotionUI** (MIT) | `npx remotion-ui@latest init --existing --agent-skill` → `npx remotion-ui@latest search -q <x> --json` → `npx remotion-ui@latest add <name>` |
| Vídeo de software/UI: AI chat, terminal, device, cursor, text reveal, cenas | **snapcn** (MIT grátis; 95 Pro pagos — não usar Pro sem ok) | `npx shadcn@latest add @snapcn/<name>` · índice `https://snapcn.dev/llms-components.txt` |
| Motion design consistente/premium: StatCard, CountUp, BarChart, TitleCard, EndCard, captions, transições | **Onda** (MIT) | `npx ondajs add <name>` · catálogo `https://remotion.onda.video/docs/catalog` |
| Elementos oficiais: Number Counter, charts, captions, lower thirds, backgrounds, storytelling elements | **Remotion Elements** (Remotion ≥4.0.542) | `npx remotion elements use <docs-url> --composition Story --yes` · índice `https://www.remotion.dev/elements/index.md` |
| Texto animado, partículas, cenas 3D, gradient transitions | **Remotion Bits** (MIT) | `npx jsrepo init https://unpkg.com/remotion-bits/registry.json` → `npx jsrepo add <bit>`; CLI `npx remotion-bits find "..." --json` |

**Mapa rápido por bloco:**
- **A (hook):** Remocn `impact-shake` / `stage` / `dolly-zoom`; snapcn `hello-zoom` / `punch-lines` / `type-morph`; Onda `TitleCard` / `WordStagger` / `BlurReveal`; RemotionUI `split-text-chars`. Se houver clipe do apresentador, bibliotecas entram em overlays/legendas/badges, não por cima do rosto.
- **B (assimetria/prova):** Onda `StatCard` / `CountUp` / `BarChart` / `ProgressBar`; Remotion Elements `Number Counter` / `Horizontal Bar Chart`; Remocn `frosted-clear` / `blueprint` / `x-ray-scan`; Remotion Bits `AnimatedCounter` / `Bar Chart`.
- **T (twist/mecanismo):** Remocn `stage` / `exploded-view` / `chat-to-preview-layout`; Onda `CodeBlock` / `Timeline` / `StatCard`; RemotionUI charts/timeline; snapcn `terminal-simulator` só se o caso for de software.
- **F (regra):** Onda `StaggerGroup` / `ProgressSteps` / `ChapterCard`; Remocn `long-shadow` / `led-ticker`; Remotion Elements `Name Lower Third`.
- **G (CTA):** Onda `EndCard` / `Button`; snapcn `button-press`; Remocn `simulated-cursor`.
- **Transições/fundo:** Onda `TransitionSeries` (wipe/blur/push/glassWipe… 18 cortes) + `MeshGradient`/`DynamicGrid`/`GrainOverlay`; RemotionUI transitions; Remocn shaders. Manter um padrão de wipe + whoosh entre blocos.
- **Legendas:** só trocar a `Captions` própria se o componente respeitar ≤2 linhas, ≤56 chars, `captionTimes` e o `qa_short.py`; senão manter a atual.

**Regras de ouro das bibliotecas (para não quebrar QA/audit):**
1. **Determinismo:** só entra componente que é função do frame (sem `Math.random()`, `Date`, `setTimeout` ou fetch em render). Aleatoriedade vira seed/`random(seed)`.
2. **Audit:** no render `audit:true` (fundo congelado, sem legendas/overlays), componente de terceiro que seja fundo/sweep/overlay desliga como o kit próprio; movimento forte precisa vir do conteúdo (`movement_content_*` ≥70% visual / ≥20% forte em cada bloco principal).
3. **Layout:** respeitar 1080×1920, fontes 32 px, ≤2 linhas, conteúdo y≈150–1260 e ≤3 números-herói por bloco. Componente que estoura o frame é descartado, não “espremido”.
4. **Dados:** zero texto fixo de exemplo do componente; números/textos vêm do `story.json`/`factSheet`. Não inventar métrica para preencher o componente.
5. **Cópia e licença:** instalar copia o código para o repo (copy-in, não vira dependência runtime). Registrar nome/versão/origem/licença em `references/remotion-bibliotecas.md`; snapcn Pro pago não usar sem autorização.
6. **Hash do kit:** componente que entrar em `src/kit/` mantém o hash idêntico entre episódios/template; adicionar por commit/reuso, não editar por episódio.
7. **Fontes/assets:** usar `staticFile()`/fontes locais; nada de buscar fonte/imagem em runtime (render lento ou `delayRender`).

**Velocidade (sem baixar a régua):**
- Consultar índice/CLI (`llms-components.txt`, `search --json`, `find --json`) em vez de carregar catálogo no contexto; instalar só o componente usado e reaproveitar o mesmo kit entre episódios.
- `--concurrency=1` quando a RAM estiver apertada; render de auditoria sempre `--scale=0.5 --crf=28`; `npm ci` cacheado; componente copy-in evita resolver versão a cada vídeo.
- Antes de instalar, rodar `--dry-run` (Remotion Elements) ou checar dependências transitivas no `shadcn`; evitar componente que puxa Three.js/WebGL/partículas pesadas se o bloco não precisa.

### 6. Render, auditoria de conteúdo e master

```bash
# principal
npx remotion render src/index.ts Story out/story.mp4 --codec=h264 --crf=20 --concurrency=1
# auditoria de movimento só de conteúdo (fundo congelado, sem legendas/overlays/progresso)
npx remotion render src/index.ts Story out/story-audit.mp4 --codec=h264 --crf=28 --scale=0.5 --concurrency=1 --props='{"audit":true}'
```
- Master `loudnorm` 2 passadas (medir → aplicar com `measured_*`; I=−14, TP −2,0 a −2,6) + x264 CRF 24–26 preset slow + AAC 160k; alvo dentro de `qaSpec.sizeRangeMB`.
- Rodar com `--concurrency=1` se a memória estiver apertada.

### 7. QA obrigatório (25 checks)

```bash
python3 scripts/qa_short.py \
  --story projeto-video/src/story/story.json \
  --video out/final.mp4 \
  --motion-video projeto-video/out/story-audit.mp4 \
  --wav-dir projeto-video/public/story \
  --kit projeto-video/src/kit \
  --ffmpeg ffmpeg --ffprobe ffprobe \
  --json qa.json
```
- Refs e fatos podem vir do `qaSpec` do `story.json` (`hook`, `thesis`, `proof`, `causal`,
  `twist`, `hookFacts`, `thesisFacts`, `causalFacts`, `proofFacts`, `hookLimitS`,
  `thesisLimitS`, `durationRangeS`, `sizeRangeMB`), ou das flags `--hook`, `--thesis`,
  `--proof`, `--causal`, `--twist`, `--hook-facts`, `--thesis-facts`, `--causal-facts`,
  `--proof-facts`, `--hook-limit`, `--thesis-limit`.
- `factSheet` no `story.json` (ou `--facts fatos.json`): cada fato tem
  `id, value, literal (≥20 chars), url (https, host real), date (2024-01-01..2026-12-31), needles[]`;
  o `value` numérico precisa aparecer no `literal`; todo fato precisa de ≥1 needle numérico;
  needles genéricos (`US$`, `R$`, `%`, `mil`, `milhões`, `reais`…) são rejeitados; comparação
  por **fronteira de token** (`(?<!\w)needle(?!\w)`).
- `hook-facts`: fatos exigidos no chunk do hook; `thesis-facts`: legendas até a tese;
  `causal-facts`: no próprio chunk causal; `proof-facts`: no bloco twist até a prova. `proof`
  deve ser chunk posterior a `causal` no mesmo bloco twist.
- `sources_readable`: ≤24 palavras, ≤2 linhas (54 chars/linha), ≤4,5 palavras/s, `font_px ≥32`,
  `sourceBox` presente.
- `sources_rendered_le2_lines_ge32px`: recorta `sourceBox` no frame principal e mede faixas de
  texto claras: 1–2 faixas, maior faixa ≥14 px de altura.
- `movement_content_*`: calculado no `--motion-video`; exige visual ≥70% e forte ≥20% em
  **cada bloco principal** (machines ≠ cta).
- `qaSpec` do `story.json` fornece refs/fatos e limites padrão; checks `hook_le_limit_s` e
  `thesis_le_limit_s` usam `hookLimitS`/`thesisLimitS`; duração e tamanho usam
  `durationRangeS`/`sizeRangeMB`.
- **Negativos obrigatórios** (salvar em `qa-negative.txt`, todos exit 1): índices do hook
  (`--thesis a:0 --proof a:0 --causal a:0`), `proof=causal`, `--causal t:2` (frase de
  reserva), `--causal t:4`, needle fraco `"US$"` no factSheet, **legenda adulterada** (troque
  num chunk causal um needle numérico exigido pelo fato por palavra genérica, ex. “bônus”, ou
  edite o `caption`/`spoken` para quebrar `semantic_facts`) e `factSheet` fabricado
  (URL `.invalid`/data 1999/literal inventado). Use IDs de chunk compatíveis com o seu story
  (os exemplos valem quando tiver 3+ blocos e chunk causal/prova nesses índices).

**Tabela obrigatória em `qa.md`:** hook, tese, causal, prova, twist start, duração, LUFS, TP,
tamanho, silêncio, legenda (linhas/chars/reprodutível), movimento principal, movimento só de
conteúdo por bloco, fontes (palavras/linhas/palavras por segundo/faixas renderizadas),
semântica/fatos, negativos.

**Checklist:**
- [ ] Um caso real, datado; `factSheet` com trecho literal/URL/data; concorrência datada incluindo IA/syndication.
- [ ] B sem as palavras que entregam a causa em fala, legenda, tela e fonte; T com causa, mecanismo e consequência.
- [ ] A dentro de `hookLimitS`; tese dentro de `thesisLimitS`; causal ≤45%; prova ≤30 s e posterior ao causal; total dentro de `durationRangeS`.
- [ ] Fontes 32 px, ≤2 linhas no frame, ≤24 palavras, ≤4,5 palavras/s.
- [ ] Movimento só de conteúdo ≥20% forte em cada bloco principal; principal ≥70% visual e ≥20% forte.
- [ ] QA 25/25 true; negativos exit 1; hash do kit estável; mesmo kit entre episódios/template.
- [ ] Teste cego registrado (LLM = simulado); humano N≥10 e retenção pendentes; gate de aprovação explícita antes de agendar.

### 8. QA de público (prompt aprovado 2026-12-29 — vídeos e fotos)

Além dos 25 checks técnicos acima, toda peça (vídeo ou foto) passa por um **QA independente — nunca quem fez** — que julga **como público, não como técnico**. FAIL → refaz → re-QA até PASS, sem limite de tentativas. A resposta do QA é exatamente: PASS/FAIL + o item que falhou + o frame/segundo exato. Defeito visível é FAIL; não existe exceção "cosmética".

1. **Teste do scroll** — sem contexto, a frase de abertura cria uma pergunta ou um conflito em 1 segundo? Se não, FAIL, por mais bonito que esteja.
2. **História** — nome famoso ou dinheiro gigante + conflito + stakes para quem vê. Número solto, sem história, é FAIL.
3. **Visual, item a item** — texto cortado ou fora do cartão, letra tapada, texto sobre texto ou sobre o rosto, contraste fraco, imagem esticada, violação das safe zones.
4. **Números** — falado = gráfico = legenda, exatamente; número sem fonte é FAIL.
5. **Texto** — ortografia conferida letra a letra, zero referências a quando o conteúdo foi produzido, zero ícones/UI falsos em posts de foto.
6. **Vídeo** — uma única voz fixa, lip-sync medido ≥ 0,45, imagens estáticas ≤ 2 s cada, abertura falada de 5 segundos. Exceção: com o limite de geração de vídeo esgotado, a abertura é imagens da persona a mudar a cada 2 s com o hook dobrado na voz fixa (lip-sync N/A) — nunca bloquear a peça à espera do reset do limite; erros 503 transitórios continuam com retry.
7. **Sentimento** — a peça tem de disparar pelo menos um: ganância, medo/FOMO, curiosidade/segredo, indignação/raiva, surpresa/choque, inveja/comparação, esperança, prazer na desgraça alheia, orgulho de saber/partilhar, legal, engraçado. Conteúdo neutro, sem sentimento nenhum, é FAIL → refaz melhor.
8. **Simplificar/cortar** — tudo o que não agrega nada sai. Regra: se o detalhe não traz sentimento nem ajuda a entender/agir, corta; se falta algo que agregaria, adiciona. Exemplos: FINANÇAS — nunca falar ticker/código da ação na narração (nome da empresa basta, diz só "comprou/vendeu"). FORA DE FINANÇAS — especificações técnicas/jargão que o público não usa (nº de modelo, versão, parâmetros internos), nomes de ferramentas/processos internos, datas de bastidores, passos intermédios sem consequência, repetir em palavras o que a imagem já mostra. Teste: "o público sente ou entende mais com isto?" Não = corta.
9. **Mood da música** (vídeo) — o QA ouve a música de fundo e julga o mood: tem de combinar com o tom do vídeo. Música triste/melancólica num vídeo positivo é FAIL → troca a faixa e re-QA. Usar a faixa standard da rotina; faixa diferente só se a standard estiver indisponível, nunca com mood contrário ao conteúdo. Linha no veredicto: `música: mood OK/FAIL`.
10. **Formato/corte** — o QA vê os frames em tamanho real e julga o enquadramento para o formato. Curto 9:16: imagens enchem o frame de ponta a ponta, cara inteira dentro com margem (testa, queixo e ombros nunca cortados), zero letterbox/bandas de vídeo longo horizontal, zero imagem esticada. Fonte horizontal que não enche 9:16 sem cortar a cara usa fundo desfocado da mesma imagem + imagem nítida centrada — nunca corte duro pela cara. Corte mau = FAIL. Linha no veredicto: `formato/corte: OK/FAIL`.
11. **Fundo limpo** — proibido fundo com riscas diagonais animadas ou padrão/textura em movimento atrás do conteúdo; fundo = cor sólida limpa ou gradiente subtil estático, o movimento vem dos cards/números/imagens. Fundo com padrão animado = FAIL. Linha no veredicto: `fundo: limpo OK/FAIL`.

## Arquivos de apoio

- `template/remotion/` — projeto Remotion de exemplo (kit `hook/mechanism/twist/rule/cta`, `audit`, `story.json`, `README.md` com o schema).
- `references/remotion-bibliotecas.md` — guia v13 das bibliotecas Remotion (Remocn, RemotionUI, snapcn, Onda, Remotion Elements, Remotion Bits): comandos, catálogos/índices, licenças, mapa por bloco e regras de audit/determinismo.
- `references/storytelling.md` — passe de storytelling: 6 alavancas, 3 camadas do gancho, 5 gates Stop/Stay/Feel/Finish/Send, arcos, skills externas recomendadas (MIT) e checklist.
- `scripts/cartesia_tts.py`, `cartesia_clone_voice.py`, `tighten_voice.py`, `caption_times.py`, `align_cuts.py`, `timeline.py`, `make_music.py`, `make_sfx.py`, `qa_short.py`.
