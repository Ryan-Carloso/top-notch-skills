# Top Notch Skills

Junção curada de 3 skills de agente, cada uma com modos internos. Só entra o que funciona sozinho. Cada modo mantém
crédito, licença e link da origem por arquivo. Nossos, derivados e melhorados: o `roast`, o `muse-create-content`
(e o núcleo do `write-human`).

## As 3 skills

| Skill | Modos | Origens mantidas por arquivo |
|---|---|---|
| [`muse-create-content`](skills/muse-create-content/SKILL.md) | **hooks** bilíngue (bibliotecas PT-BR e EN, 500 ganchos / 1.500 exemplos cada, guia de categorias por objetivo), **short** (roteiro story-first, produção Remotion/Cartesia, QA de 25 checks), **vox** (pipeline completo estilo Vox em qualquer formato: beats → voz → keyframes → animação → música → assembly) e **post** (gancho desdobrado em carrossel/post/foto, sem pipeline de vídeo). QA de público e passe de storytelling são fonte única para todos os modos. | Hooks CC0 (Post Yaps / awesome-ai-startup-stack); short MIT interno (Projeto Europa Short genérico); vox derivado de CK42BB/vox-explainer-skill (MIT) |
| [`write-human`](skills/write-human/SKILL.md) | **terse** (ex-caveman: resposta primeiro, gordura cortada, fato técnico intacto), **adhd** (ex-i-have-adhd: ação primeiro, passos numerados, ≤5 itens, estado reiterado, estimativas concretas), **review** (ex-caveman-review: 1 linha por achado) e **commit** (ex-caveman-commit: Conventional Commits curto). Núcleo comum uma vez só no `SKILL.md`. Nome sem marca: vale para qualquer agente, modelo ou host. | `terse`/`review`/`commit`: JuliusBrussee/caveman (Apache-2.0); `adhd`: ayghri/i-have-adhd (MIT) |
| [`roast`](skills/roast/SKILL.md) | Conselho adversarial de 5 personas + juiz, com veredito APPROVED/REWORKED/DEAD e um Teste de 48h falsificável. Resposta curta na língua do usuário e resumo falado em áudio. | [eduardoweberai-cloud/claude-skills · roast](https://github.com/eduardoweberai-cloud/claude-skills/tree/main/skills/roast) · [skillmd.com](https://skillmd.com/skills/eduardoweberai-cloud/roast) |

### Migração 9 → 3 (nomes antigos viram modos/gatilhos)

| Antes | Agora |
|---|---|
| `create-content-pt-br` + `create-content-en` | `muse-create-content` modo `hooks` (`references/hooks/pt-br.md` / `en.md`, dados intactos) |
| `short-video` | `muse-create-content` modo `short` (+ `production/short/`) |
| `vox-explainer-video` | `muse-create-content` modo `vox` (+ `production/vox/`) |
| `caveman` | `write-human` modo `terse` |
| `i-have-adhd` | `write-human` modo `adhd` |
| `caveman-review` | `write-human` modo `review` |
| `caveman-commit` | `write-human` modo `commit` |
| `roast` | `roast` (v2.2.0; estilo de entrega via `write-human`, sem cópia inline) |

> **Isto é uma junção.** Não somos autores dos modos `terse`/`review`/`commit` (JuliusBrussee/caveman,
> Apache-2.0), do modo `adhd` (ayghri/i-have-adhd, MIT), da biblioteca de ganchos (CC0, Post Yaps /
> awesome-ai-startup-stack) nem do pipeline vox original (CK42BB, MIT). Os créditos são dos autores
> originais, por arquivo. Links, snapshots e licenças estão em [SOURCES.md](SOURCES.md) e [LICENSES/](LICENSES/).

## E as skills da família Caveman?

A suíte original tem 22 skills. A maioria depende do CLI/proxy/Caveman Cloud, ou é variação
de nicho. Ficaram as 3 que funcionam sozinhas em qualquer host — hoje os modos `terse`, `review` e
`commit` da skill `write-human` (o modo `adhd` da mesma skill vem do i-have-adhd).

O que ficou de fora, em 1 linha cada (tudo no [upstream](https://github.com/JuliusBrussee/caveman/tree/main/skills)):

- `caveman-compress` — comprime `CLAUDE.md`/memória para formato caveman, com backup.
- `caveman-help` / `caveman-stats` — cartão de ajuda e estatísticas de tokens (dependem do CLI/hooks).
- `ultracave` / `megacave` — modos extremos: fragmentos / chinês clássico (文言文).
- `cavecrew` — 3 subagentes prontos (investigar, editar, revisar) respondendo em caveman.
- `caveman-setup`, `-discover`, `-evidence-review`, `-explore`, `-learn`, `-manage`, `-optimize` — operação do proxy/Caveman Cloud.
- `investigate-first`, `lean-build`, `migration`, `safe-refactor`, `surgical-patch`, `verify-and-stop` — padrões de trabalho de código; não são voz.

## O que mudou no `roast` (v2.2.0)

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
- **Estilo via `write-human` (v2.2.0).** Ação primeiro, ≤20 palavras por frase, ≤5 itens por
  grupo, sem preâmbulo nem encerramento. As regras vivem na skill `write-human` (modos `terse` +
  `adhd`), sem cópia inline no `roast`; se ela não estiver instalada, vale o fallback destilado
  no fim da skill.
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

Depois é só invocar: `/muse-create-content`, `/write-human`, `/roast`. O modo vem do pedido: gancho/hook/abertura →
`hooks`; criar/roteirizar/renderizar short ou vídeo curto vertical → `short` (o template Remotion precisa de
`npm install` e da chave Cartesia para a voz); explainer estilo Vox/documentário → `vox`. Os nomes antigos seguem
como gatilho nas `description`s (`/caveman`, `/i-have-adhd`, `/caveman-review`, `/caveman-commit`,
`/create-content-pt-br`, `/create-content-en`, `/short-video`, `/vox-explainer-video`). O `roast` precisa de
ferramenta de subagentes para rodar as 5 personas + juiz em paralelo; sem ela, roda em
sequência e avisa. O áudio é opcional: sem ferramenta de voz, o roteiro vem no texto.

## Estrutura

```
skills/
  muse-create-content/   nossa versão (SKILL.md roteador + references/hooks/{pt-br,en}.md + modes/{short-video,vox}.md
                         + references/{qa-publico,storytelling}.md + production/{short,vox}/)
  write-human/           núcleo/roteador nosso (SKILL.md) + modes/{terse,adhd,review,commit}.md (upstream por modo) + agents/
  roast/                 nossa versão (v2.2.0) (SKILL.md + references/council.md), em inglês
LICENSES/                 textos completos das licenças de origem
SOURCES.md                origem, snapshot e licença por arquivo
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

Nossas modificações no `roast`, no `muse-create-content` e no núcleo/roteador do `write-human` seguem MIT (veja [LICENSE](LICENSE)); os modos copiados fiéis mantêm a licença de cada arquivo (SOURCES.md).
