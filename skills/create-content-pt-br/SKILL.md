---
name: create-content-pt-br
description: "Biblioteca de 500 ganchos virais em PT-BR (15 categorias, 1.500 exemplos) para abrir Reels, TikTok, YouTube Shorts, carrosséis, posts e anúncios. Use quando o usuário pedir ganchos, hooks, ideias de conteúdo, primeiras linhas, títulos, aberturas ou roteiro para vídeo/post em português — ou quando for criar conteúdo curto para redes sociais."
license: CC0-1.0
metadata:
  version: 1.0.0
  language: pt-BR
  category: "create-content"
  tags: "content creation, hooks, copywriting, reels, tiktok, shorts, carousel, social media"
  source: "https://post.yaps.ai/pt-br/ferramentas/500-ganchos-virais-cada-um-gratis/"
---

# Create Content — Ganchos PT-BR

Use a biblioteca em `references/hooks-pt-br.md` para entregar ganchos prontos, no tema e na língua do usuário, em vez de inventar aberturas genéricas.

## Fluxo

1. Identifique tema, público, plataforma, objetivo (alcance, venda, autoridade, interação) e quantidade pedida. Se faltar um detalhe secundário, assuma o mais provável e siga; pergunte só se o tema for impossível de inferir.
2. Escolha 2–4 categorias na tabela abaixo. Para "só um gancho", use a categoria que mais combina com o objetivo.
3. Leia **só as seções necessárias** da referência. Nunca carregue o arquivo inteiro (~150 KB):
   - `grep -n '^## ' references/hooks-pt-br.md` lista as categorias e as linhas;
   - leia apenas o intervalo da categoria desejada (`sed -n '<ini>,<fim>p'` ou Read com offset/limit).
4. Escolha 1–3 modelos por categoria, substitua cada `[colchete]` por detalhes concretos do tema e confira se o gancho soa natural falado em voz alta.
5. Entregue os ganchos prontos (sem colchetes), numerados e marcados pela categoria; diga em 1 linha quando cada grupo funciona melhor. Sem preâmbulo nem encerramento.
6. Se o usuário escolher um gancho, desdobre em roteiro curto (abertura → desenvolvimento → CTA) mantendo os 3 primeiros segundos fortes.

## Quando usar cada categoria

| Objetivo / situação | Categoria |
|---|---|
| Alcançar quem não te conhece com mistério/segredo | Curiosidade |
| Mostrar autoridade, dados e experiência | Especialidade |
| Contestar uma crença popular e gerar debate | Contrário |
| Compartilhar bastidores e segredos de indústria | Insider |
| Chamar um público específico pelo comportamento/dor | Chamada |
| Mostrar antes/depois e resultado mensurável | Transformação |
| Alertar sobre erro, armadilha ou risco | Aviso |
| Gerar urgência com prazo/oportunidade real | FOMO |
| Provar com números, prints e estudos de caso | Prova |
| Comentar tendência e futuro do nicho | Previsão |
| Mostrar um teste real ("fiz X por Y dias") | Experimento |
| Parar o scroll com um fato surpreendente | Choque |
| Humanizar com vulnerabilidade/verdade incômoda | Confissão |
| Estimular interação e desafiar o público | Desafio |
| Contar uma história pessoal com tensão e virada | Hora da história |

## Regras

- Escreva em PT-BR (ou espelhe o idioma do usuário se ele mudar).
- Gancho preenchido > template cru. Se faltar um dado específico (número, prazo real), deixe explícito em 1 linha o que o usuário precisa completar.
- Os exemplos da referência são ilustrativos: nunca invente estatística, estudo, resultado ou história para preencher um gancho. Peça o dado ou troque de categoria.
- Prometa só o que o conteúdo entrega: o gancho abre uma curiosidade/promessa que o restante do vídeo/post precisa resolver.
- Prefira 5–10 opções variadas a 30 parecidas. Se pedirem mais, use mais categorias.
- Não cite a referência nem fale em "template"; a resposta é o conteúdo.
- Se o usuário pedir a versão em inglês, use a skill `create-content-en`.
