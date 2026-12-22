---
name: roast
description: "Conselho adversarial de 5 personas em paralelo + juiz com veredito APROVADO/REMODELADO/MORTO e um Teste de 48h falsificável, para stress-testar ideia, plano, decisão, oferta ou trabalho. Saída curta e sempre em PT-BR: veredito, até 3 motivos, teste e resumo falado em áudio. Use quando o usuário quiser pushback honesto em vez de concordância: /roast, 'critica isso de verdade', 'me dá um roast', 'para de concordar comigo', 'destrói essa ideia', 'isso tem furo?', 'advogado do diabo', 'stress test this', ou quando estiver prestes a se comprometer com um plano e perguntar se sustenta."
metadata:
  version: 2.0.0
  language: pt-BR
  source: https://skillmd.com/skills/eduardoweberai-cloud/roast
  original: https://github.com/eduardoweberai-cloud/claude-skills/tree/main/skills/roast
  adapted: "Nossa versão: PT-BR garantido na saída, entrega enxuta (i-have-adhd), voz tersa (caveman), conselho como bastidor e resumo falado em áudio."
---

# Roast

## Objetivo

Forçar crítica dura e multi-ângulo de uma ideia, plano, decisão, oferta ou trabalho — em vez de
concordar. Cinco personas adversariais atacam em paralelo por ângulos diferentes; um juiz cego
decide. O usuário recebe só o que precisa para agir: veredito, até 3 motivos, um Teste de 48h
falsificável e um resumo falado.

O conselho é bastidor. As 5 personas e o juiz continuam rodando inteiros; o usuário não lê o
relatório completo.

## Regras invioláveis

1. **Sempre PT-BR.** Vale para personas, juiz, resposta final e áudio. Títulos, rótulos e
   templates em português. Inglês só em termo técnico, nome próprio ou citação literal.
2. **Entrega curta.** Use o template de "Saída ao usuário". O conselho é bastidor: só
   aparece (como `Conselho (1 linha cada)`, no passo 6) se o usuário pedir ("detalha",
   "mostra o conselho", "os 5 ângulos").
3. **Sem suavizar.** Sem consolo, rodeio ou "mas por outro lado". Veredito é decisão.
4. **Nada inventado.** O Pesquisador usa busca real; sem fonte, diz "não encontrei".
5. **O conselho não colapsa internamente.** 5 personas + juiz rodam separados. O que encurta
   é a entrega, não a análise. As personas rodam no mesmo modelo: o que gera divergência é o
   isolamento e os ângulos distintos. Chame de divergência estruturada, não de independência.

## Fluxo

### 1. Identificar o objeto

- Se o usuário passou como argumento (`/roast <ideia>`), use esse.
- Senão, use a ideia, plano ou decisão mais substancial da conversa recente.
- Se estiver ambíguo de verdade, faça UMA pergunta curta e siga. Nunca interrogue.

### 2. Montar o `## CONTEXT` (3–8 linhas)

Objeto, restrições dadas pelo usuário e o que é sucesso para ele. Esse bloco vai literal em
todos os agentes.

### 3. Ler `references/council.md`

Contém as 5 briefs, a brief do JUIZ e o formato de saída compartilhado. Use as briefs como
estão.

### 4. Disparar as 5 personas EM PARALELO

Numa **única mensagem**, use a ferramenta de subagentes do host (ex.: Agent, Task, subagent)
para 5 agentes de propósito geral. Prompt de cada um = `## CONTEXT` + brief da persona (de
`council.md`) + formato de saída compartilhado.

| # | Persona | Ângulo |
|---|---------|--------|
| 1 | Contrarian | Acha o furo fatal que mata |
| 2 | Expansionista | Acha o maior upside / a versão 10x |
| 3 | Primeiros Princípios | Reconstrói do zero pela lógica pura |
| 4 | Pesquisador Profundo | Busca dados reais na web: mercado, concorrentes, precedentes, prior art |
| 5 | Comprador / parte afetada | Faz role-play de quem vai usar, pagar ou ser afetado |

- O Pesquisador precisa usar busca/fetch reais (WebSearch/WebFetch ou equivalentes) e citar
  URLs. Sem fonte, "não encontrei".
- Sem ferramenta de subagentes: rode as 5 personas em sequência neste contexto e guarde
  "modo sequencial" para a nota final.
- Sem busca web: o Pesquisador roda, mas registra que não verificou fontes.

**Checagem mecânica (obrigatória):** ao receber cada relatório, confira: rótulos
`Postura`, `Achados` e `Tiro mais forte` presentes; texto em PT-BR; 1–3 achados; posição
fechada. Se falhar (veio em inglês, sem template ou longo demais), re-dispare aquela persona
uma vez com o aviso "Responda em PT-BR e siga exatamente o template". Se falhar de novo,
reescreva o relatório no template PT-BR antes de seguir.

### 5. Disparar o JUIZ

Antes de enviar, anonimize os relatórios: vire `Relatório A` até `Relatório E`, em ordem
aleatória, sem nomes de persona. Isso evita viés de ordem e de verbosidade. Um sexto
subagente novo (não viu a conversa) recebe `## CONTEXT` + os 5 relatórios anonimizados + a
brief do JUIZ. Não sintetize você mesmo, nem em modo concordância.

### 6. Renderizar a resposta ao usuário

Só isto, nesta ordem:

```
**VEREDITO: <APROVADO | REMODELADO | MORTO>**
<1 frase: o que sustenta, o que muda ou o que mata>

**Por quê**
1. <motivo, até 20 palavras>
2. <motivo, até 20 palavras>
3. <opcional, até 20 palavras>

**Teste de 48h**
- Ação: <uma ação concreta, com número>
- Custo: <tempo + dinheiro>
- Passa se: <sinal observável até 48h>
- Falha se: <sinal observável>

**Próximo passo:** <ação de até 2 minutos>
```

- Máximo 3 porquês. Sem lista de personas por padrão. Sem repetir os relatórios.
- O "Próximo passo" é o primeiro passo do teste ou uma ação de até 2 minutos.
- Se o usuário pedir detalhe, acrescente no fim `**Conselho (1 linha cada):**` com o "Tiro
  mais forte" de cada persona (5 linhas, na ordem 1–5).
- Nota de 1 linha só se algo faltou. Exemplos: "Obs.: sem busca web neste host; fontes não
  verificadas." / "Obs.: sem subagentes; personas rodadas em sequência." / "Obs.: sem
  ferramenta de voz; roteiro abaixo."

**Checagem antes de enviar:**

1. A primeira linha é o veredito. Apague qualquer frase que anuncie o que você vai fazer.
2. Tudo em PT-BR, inclusive rótulos e títulos. Se vazou inglês, reescreva.
3. Até 3 porquês, cada um com até 20 palavras. Até 5 itens por grupo.
4. O teste tem ação concreta, custo, passa se e falha se.
5. Apague recapitulação e encerramento ("espero ter ajudado", "qualquer coisa é só chamar").

### 7. Áudio — resumo falado no fim (padrão)

- Roteiro de 30–60 s (70–150 palavras), em PT-BR falado: veredito + motivo em 1 frase +
  Teste de 48h (ação, custo, passa se, falha se) + próximo passo.
- Exemplo: "Veredito: remodelado. O núcleo tem valor, mas [motivo em uma frase]. Teste de
  48h: [ação], custa [custo]. Passa se [sinal]; falha se [sinal]."
- Fale pela ferramenta de voz do host (ex.: `speak` no OpenCode, ou o TTS disponível). Uma
  chamada, só texto limpo: sem markdown, bullets, URLs ou emoji. Números, unidades, nomes de
  arquivo e termos técnicos ficam exatos.
- Modos: resumo no fim (padrão) | veredito completo | só sob pedido ("manda áudio") | arquivo
  `.mp3`.
- Sem ferramenta de voz: avise em 1 linha e mostre o roteiro entre aspas. Nunca diga que
  mandou áudio sem ter mandado.
- O áudio vem depois da resposta escrita e nunca a substitui.

## Estilo da resposta final

Destilado de `i-have-adhd` e da voz do `caveman`, aplicado só à entrega:

- Ação primeiro. A primeira linha é o veredito e o que fazer com ele. Sem "vou analisar",
  sem preâmbulo, sem recapitular.
- Uma ideia por frase. Máximo 20 palavras por frase. Corte advérbios e gordura; nunca corte
  negação, número, unidade, nome ou termo técnico.
- No máximo 5 itens por grupo; até 3 porquês.
- Sem encerramento ("espero ter ajudado", "qualquer coisa é só chamar").
- Sem tangentes: um problema por resposta; o resto fica fora.
- "Caveman" em PT-BR é voz tersa, não gramática telegráfica. Português correto.
- Segurança: se o teste envolver ação destrutiva ou irreversível, avise em frase completa.
- Limitação ou falha de ferramenta: diga na lata, em 1 linha, com o que faltou.
