# Top Notch Skills

Junção curada de 9 skills de agente. Só entra o que funciona sozinho. Cada skill mantém
crédito, licença e link da origem. Só o `roast`, o `create-content-pt-br`, o `short-video` e o `vox-explainer-video`
são nossos, derivados e melhorados.

## As 9 skills

| Skill | O que é, em 1 linha | Origem | Status aqui |
|---|---|---|---|
| [`roast`](skills/roast/SKILL.md) | Conselho adversarial de 5 personas + juiz, com veredito APPROVED/REWORKED/DEAD e um Teste de 48h falsificável. Resposta curta na língua do usuário e resumo falado em áudio. | [eduardoweberai-cloud/claude-skills · roast](https://github.com/eduardoweberai-cloud/claude-skills/tree/main/skills/roast) · [skillmd.com](https://skillmd.com/skills/eduardoweberai-cloud/roast) | **Nossa versão** (adaptada, v2.1.0) |
| [`i-have-adhd`](skills/i-have-adhd/SKILL.md) | Saída amigável a TDAH: ação primeiro, passos numerados, até 5 itens, sem preâmbulo. | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | Cópia fiel |
| [`caveman`](skills/caveman/SKILL.md) | Voz tersa: resposta primeiro, gordura cortada, todo fato técnico intacto. Ativa com `/caveman`, desliga com "stop caveman". | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/main/skills/caveman) | Cópia fiel (2 ajustes) |
| [`caveman-review`](skills/caveman-review/SKILL.md) | Revisão de código comprimida: 1 linha por achado (local, problema, correção). | [JuliusBrussee/caveman · caveman-review](https://github.com/JuliusBrussee/caveman/tree/main/skills/caveman-review) | Cópia fiel |
| [`caveman-commit`](skills/caveman-commit/SKILL.md) | Mensagem de commit Conventional Commits, curta e direta. | [JuliusBrussee/caveman · caveman-commit](https://github.com/JuliusBrussee/caveman/tree/main/skills/caveman-commit) | Cópia fiel |
| [`create-content-pt-br`](skills/create-content-pt-br/SKILL.md) | 500 ganchos virais em PT-BR (1.500 exemplos) para abrir Reels, TikTok, Shorts, carrosséis e posts, com guia de quando usar cada categoria. | [Post Yaps · 500 ganchos](https://post.yaps.ai/pt-br/ferramentas/500-ganchos-virais-cada-um-gratis/) · [awesome-ai-startup-stack](https://github.com/richawo/awesome-ai-startup-stack/blob/cc29a23e90eaafeeeb62865aba53dd35415b3b97/resources/marketing-video-hooks.md) | **Nossa versão** (PT-BR + guia) |
| [`create-content-en`](skills/create-content-en/SKILL.md) | 500 viral hooks in English (1,500 examples) to open Reels, TikTok, Shorts, carousels, and posts, with a when-to-use guide. | [Post Yaps hook library](https://post.yaps.ai/tools/viral-hook-library/) · [awesome-ai-startup-stack](https://github.com/richawo/awesome-ai-startup-stack/blob/cc29a23e90eaafeeeb62865aba53dd35415b3b97/resources/marketing-video-hooks.md) | Cópia fiel (EN) |
| [`short-video`](skills/short-video/SKILL.md) | Produz Shorts/vídeos verticais 1080×1920 para qualquer nicho: roteiro story-first, B assimétrico, twist causal, regra, CTA, Remotion data-driven, voz Cartesia, trilha/SFX, legendas e QA de 25 checks. Inclui bibliotecas Remotion e passe de storytelling. | Skill genérica (derivada do Projeto Europa Short) + [bibliotecas Remotion](skills/short-video/references/remotion-bibliotecas.md) + [storytelling](skills/short-video/references/storytelling.md) | **Nossa versão** (genérica, v13) |
| [`vox-explainer-video`](skills/vox-explainer-video/SKILL.md) | Vídeos explicativos estilo Vox em qualquer formato que o usuário pedir (curto vertical 9:16, longo horizontal 16:9, quadrado): pipeline completo beats → voz → keyframes com style anchor → animação ou motion local ffmpeg → música → assembly, colagem editorial, gancho de mistério, revelação tardia, cadeia causal verificada, imagem única por beat, persona variada, safe zones e QA cego obrigatório (maker ≠ QA) antes de entregar. Setup pergunta foto de persona ou edição sem foto. Sem modelos exatos: capacidades genéricas, qualquer provider. | Derivada de [CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill) (Kingsley, MIT) | **Nossa versão** (pipeline completo + persona/safe zones/QA, provider-agnostic) |

> **Isto é uma junção.** Não somos autores do `i-have-adhd` nem do `caveman` e derivados, nem
> da biblioteca de ganchos (CC0, Post Yaps / awesome-ai-startup-stack). O `short-video` é nosso
> (genérico) e recomenda bibliotecas MIT de terceiros sem copiá-las. Os créditos são dos
> autores originais. O `roast` é derivado do trabalho de Eduardo Weber
> (`eduardoweberai-cloud/claude-skills`, MIT). Links, commits de origem e licenças estão em
> [SOURCES.md](SOURCES.md) e [LICENSES/](LICENSES/).

## Por que só 3 skills da família Caveman?

A suíte original tem 22 skills. A maioria depende do CLI/proxy/Caveman Cloud, ou é variação
de nicho. Ficaram as 3 que funcionam sozinhas em qualquer host: a voz (`caveman`), a revisão
(`caveman-review`) e o commit (`caveman-commit`).

O que ficou de fora, em 1 linha cada (tudo no [upstream](https://github.com/JuliusBrussee/caveman/tree/main/skills)):

- `caveman-compress` — comprime `CLAUDE.md`/memória para formato caveman, com backup.
- `caveman-help` / `caveman-stats` — cartão de ajuda e estatísticas de tokens (dependem do CLI/hooks).
- `ultracave` / `megacave` — modos extremos: fragmentos / chinês clássico (文言文).
- `cavecrew` — 3 subagentes prontos (investigar, editar, revisar) respondendo em caveman.
- `caveman-setup`, `-discover`, `-evidence-review`, `-explore`, `-learn`, `-manage`, `-optimize` — operação do proxy/Caveman Cloud.
- `investigate-first`, `lean-build`, `migration`, `safe-refactor`, `surgical-patch`, `verify-and-stop` — padrões de trabalho de código; não são voz.

## O que mudou no `roast` (v2.1.0)

- **Arquivos da skill sempre em inglês.** `SKILL.md` e `references/council.md` são escritos
  em inglês; o agente nunca deixa isso vazar na resposta.
- **Resposta na língua do usuário.** Detecta a língua da mensagem e usa a mesma em tudo:
  personas, juiz, resposta final, áudio, rótulos e títulos. Templates traduzidos para a
  língua da resposta. Termos técnicos, código, caminhos e números ficam intactos.
- **Checagem mecânica de idioma.** Antes do juiz e antes de enviar: relatório fora do
  template, em outra língua ou longo demais é re-disparado/reescrito.
- **Sempre PT-BR na v2.0.0 virou "espelha o usuário".** Português continua sendo o caso
  comum para usuário brasileiro, mas quem pergunta em inglês recebe inglês.
- **Conselho vira bastidor.** O usuário recebe veredito, até 3 porquês, Teste de 48h com
  critério passa/falha e um próximo passo. Os 5 ângulos só aparecem se ele pedir.
- **Estilo `i-have-adhd` + `caveman` inline.** Ação primeiro, ≤20 palavras por frase, ≤5
  itens por grupo, sem preâmbulo nem encerramento. Não depende de instalar as outras skills.
- **Juiz menos viesado.** Relatórios das personas são checados, anonimizados e embaralhados
  antes de ir para o juiz.
- **Áudio.** Resumo falado de 30–60 s no fim (veredito + motivo + Teste de 48h) via TTS do
  host (`speak` no OpenCode). Sem TTS, avisa em 1 linha e mostra o roteiro.
- **Divergência estruturada.** As personas rodam no mesmo modelo; o que gera divergência é
  o isolamento e os ângulos distintos — a skill não promete "independência" que não existe.

## Instalar

Copie as skills para o diretório do seu agente.

**OpenCode** (`~/.config/opencode/skills/`):

```bash
git clone https://github.com/Ryan-Carloso/top-notch-skills.git
cp -R top-notch-skills/skills/* ~/.config/opencode/skills/
```

**Claude Code** (`~/.claude/skills/`):

```bash
cp -R top-notch-skills/skills/* ~/.claude/skills/
```

Depois é só invocar: `/roast`, `/i-have-adhd`, `/caveman`, `/caveman-review`,
`/caveman-commit`, `/create-content-pt-br`, `/create-content-en`, `/short-video`. As duas de
conteúdo também disparam sozinhas quando o pedido é gancho/hook/abertura para vídeo ou post; a
`short-video` dispara quando o pedido é criar/roteirizar/renderizar um short ou vídeo curto
vertical (o template Remotion precisa de `npm install` e da chave Cartesia para a voz). O `roast` precisa de
ferramenta de subagentes para rodar as 5 personas + juiz em paralelo; sem ela, roda em
sequência e avisa. O áudio é opcional: sem ferramenta de voz, o roteiro vem no texto.

## Estrutura

```
skills/
  roast/                  nossa versão (SKILL.md + references/council.md), em inglês
  i-have-adhd/            cópia fiel do upstream
  caveman/                cópia fiel do upstream, com 2 ajustes
  caveman-review/         cópia fiel do upstream
  caveman-commit/         cópia fiel do upstream
  create-content-pt-br/   nossa versão em PT-BR (SKILL.md + references/hooks-pt-br.md)
  create-content-en/      original em inglês (SKILL.md + references/hooks-en.md)
  short-video/            nossa versão genérica (SKILL.md + references/ + scripts/ + template/remotion/)
  vox-explainer-video/    nossa versão (SKILL.md + references/), explicativo estilo Vox qualquer formato + QA
LICENSES/                 textos completos das licenças de origem
SOURCES.md                origem, commit e licença de cada skill
```

## Créditos e licenças

| Origem | Autor | Licença |
|---|---|---|
| [eduardoweberai-cloud/claude-skills](https://github.com/eduardoweberai-cloud/claude-skills) | Eduardo Weber | MIT |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | Ayoub Ghriss | MIT |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Julius Brussee | Apache-2.0 |
| [awesome-ai-startup-stack · marketing-video-hooks](https://github.com/richawo/awesome-ai-startup-stack) / [Post Yaps](https://post.yaps.ai/tools/viral-hook-library/) | richawo / Post Yaps (via ClipsPal Hook Library) | CC0-1.0 |

| [yaxeen/storytelling-skills](https://github.com/yaxeen/storytelling-skills) / [kobingogo/addictive-storytelling-skill](https://github.com/kobingogo/addictive-storytelling-skill) | Muhammad Yasin / kobingogo | MIT (referência no `short-video`) |
| [CK42BB/vox-explainer-skill](https://github.com/CK42BB/vox-explainer-skill) | Kingsley (CK42BB) | MIT |

Nossas modificações no `roast`, `create-content-pt-br`, `short-video` e `vox-explainer-video` seguem MIT (veja [LICENSE](LICENSE)).
