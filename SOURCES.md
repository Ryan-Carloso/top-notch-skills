# Origens (SOURCES)

Este repositório é uma **junção**. Cada skill abaixo pertence ao seu autor original; o link
do upstream está aqui e no README. O `roast` é a única versão adaptada.

| Pasta em `skills/` | Upstream | Caminho no upstream | Snapshot | Licença | Alterada aqui? |
|---|---|---|---|---|---|
| `roast` | https://github.com/eduardoweberai-cloud/claude-skills | `skills/roast/` | `b0b6bd38` (2026-09-18) | MIT | **Sim** (v2.0.0) |
| `i-have-adhd` | https://github.com/ayghri/i-have-adhd | `skills/i-have-adhd/` | `658a9d0f` (2026-12-10) | MIT | Não |
| `cavecrew` … `verify-and-stop` (22 skills) | https://github.com/JuliusBrussee/caveman | `skills/<nome>/` | `c5fea1e0` (2026-12-08) | Apache-2.0 | Não |

Página da skill `roast` original: https://skillmd.com/skills/eduardoweberai-cloud/roast

## Skills da família caveman incluídas

`cavecrew`, `caveman`, `caveman-commit`, `caveman-compress`, `caveman-discover`,
`caveman-evidence-review`, `caveman-explore`, `caveman-help`, `caveman-learn`,
`caveman-manage`, `caveman-optimize`, `caveman-review`, `caveman-setup`, `caveman-stats`,
`investigate-first`, `lean-build`, `megacave`, `migration`, `safe-refactor`,
`surgical-patch`, `ultracave`, `verify-and-stop`.

## Arquivos de licença

- `LICENSES/caveman-APACHE-2.0.txt` — JuliusBrussee/caveman (Apache-2.0)
- `LICENSES/i-have-adhd-MIT.txt` — ayghri/i-have-adhd (MIT)
- `LICENSES/claude-skills-MIT.txt` — eduardoweberai-cloud/claude-skills (MIT, original do roast)

## Como atualizar uma cópia fiel

```bash
# exemplo: atualizar a família caveman
git clone --depth 1 https://github.com/JuliusBrussee/caveman.git /tmp/caveman
for d in /tmp/caveman/skills/*/; do
  [ -f "$d/SKILL.md" ] || continue
  rsync -a --delete "$d" "skills/$(basename "$d")/"
done
```

Depois atualize o hash do snapshot nesta tabela.
