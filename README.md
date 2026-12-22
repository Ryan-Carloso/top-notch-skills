# Top Notch Skills

Junção das skills de agente que a gente usa. Cada família mantém crédito, licença e link da
origem. Só o `roast` é nosso, derivado e melhorado; o resto é cópia fiel do upstream.

## O que tem aqui

| Skill | O que faz | Origem | Status aqui |
|---|---|---|---|
| [`roast`](skills/roast/SKILL.md) | Conselho adversarial de 5 personas + juiz, com veredito APROVADO/REMODELADO/MORTO e um Teste de 48h falsificável. Saída curta em PT-BR e resumo falado em áudio. | [eduardoweberai-cloud/claude-skills · roast](https://github.com/eduardoweberai-cloud/claude-skills/tree/main/skills/roast) · [skillmd.com](https://skillmd.com/skills/eduardoweberai-cloud/roast) | **Nossa versão** (adaptada, v2.0.0) |
| [`i-have-adhd`](skills/i-have-adhd/SKILL.md) | Saída amigável a TDAH: ação primeiro, passos numerados, até 5 itens, sem preâmbulo. | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | Cópia fiel |
| Família `caveman` (22 skills) | Voz tersa ("answer first, fluff gone") e a suíte do Caveman: commit, review, compress, help, stats, explore, learn, setup, etc. | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/main/skills) | Cópia fiel |

> **Isto é uma junção.** Não somos autores do `i-have-adhd` nem da família `caveman`. Os
> créditos são dos autores originais. O `roast` é derivado do trabalho de Eduardo Weber
> (`eduardoweberai-cloud/claude-skills`, MIT). Links, commits de origem e licenças estão em
> [SOURCES.md](SOURCES.md) e [LICENSES/](LICENSES/).

## O que mudou no `roast` (v2.0.0)

- **Sempre PT-BR.** Vale para personas, juiz, resposta final e áudio. Templates e rótulos em
  português; checagem mecânica de idioma antes do juiz e antes de enviar.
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

Depois é só invocar: `/roast`, `/i-have-adhd`, `/caveman`. O `roast` precisa de ferramenta
de subagentes para rodar as 5 personas + juiz em paralelo; sem ela, roda em sequência e
avisa. O áudio é opcional: sem ferramenta de voz, o roteiro vem no texto.

## Estrutura

```
skills/        as 24 skills prontas para copiar
LICENSES/      textos completos das licenças de origem
SOURCES.md     origem, commit e licença de cada família
```

## Créditos e licenças

| Origem | Autor | Licença |
|---|---|---|
| [eduardoweberai-cloud/claude-skills](https://github.com/eduardoweberai-cloud/claude-skills) | Eduardo Weber | MIT |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | Ayoub Ghriss | MIT |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Julius Brussee | Apache-2.0 |

Nossas modificações no `roast` seguem MIT (veja [LICENSE](LICENSE)).
