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

## QA de público (vídeos e fotos, aprovado 2026-12-29)

Antes de publicar ou agendar qualquer peça, um **QA independente — nunca quem fez** — julga o resultado final **como público, não como técnico**. FAIL → refaz → re-QA até PASS, sem limite de tentativas. A resposta do QA é exatamente: PASS/FAIL + o item que falhou + o frame/segundo exato. Defeito visível é FAIL; não existe exceção "cosmética".

1. **Teste do scroll** — sem contexto, a primeira linha cria uma pergunta ou um conflito em 1 segundo? Se não, FAIL, por mais bonito que esteja.
2. **História** — nome famoso ou dinheiro gigante + conflito + stakes para quem vê. Número solto, sem história, é FAIL.
3. **Visual, item a item** — texto cortado ou fora do cartão, letra tapada, texto sobre texto ou sobre o rosto, contraste fraco, imagem esticada, violação das safe zones.
4. **Números** — falado = gráfico = legenda, exatamente; número sem fonte é FAIL.
5. **Texto** — ortografia conferida letra a letra, zero referências a quando o conteúdo foi produzido, zero ícones/UI falsos em posts de foto.
6. **Só vídeo** — uma única voz fixa, lip-sync medido ≥ 0,45, imagens estáticas ≤ 2 s cada, abertura falada de 5 segundos. Exceção: com o limite de geração de vídeo esgotado, a abertura é imagens da persona a mudar a cada 2 s com o hook dobrado na voz fixa (lip-sync N/A) — nunca bloquear a peça à espera do reset do limite; erros 503 transitórios continuam com retry.
7. **Sentimento** — a peça tem de disparar pelo menos um: ganância, medo/FOMO, curiosidade/segredo, indignação/raiva, surpresa/choque, inveja/comparação, esperança, prazer na desgraça alheia, orgulho de saber/partilhar, legal, engraçado. Conteúdo neutro, sem sentimento nenhum, é FAIL → refaz melhor.
8. **Simplificar/cortar** — tudo o que não agrega nada sai. Regra: se o detalhe não traz sentimento nem ajuda a entender/agir, corta; se falta algo que agregaria, adiciona. Exemplos: FINANÇAS — nunca falar ticker/código da ação na narração (nome da empresa basta, diz só "comprou/vendeu"). FORA DE FINANÇAS — especificações técnicas/jargão que o público não usa (nº de modelo, versão, parâmetros internos), nomes de ferramentas/processos internos, datas de bastidores, passos intermédios sem consequência, repetir em palavras o que a imagem já mostra. Teste: "o público sente ou entende mais com isto?" Não = corta.
9. **Mood da música** (vídeo) — o QA ouve a música de fundo e julga o mood: tem de combinar com o tom do vídeo. Música triste/melancólica num vídeo positivo é FAIL → troca a faixa e re-QA. Usar a faixa standard da rotina; faixa diferente só se a standard estiver indisponível, nunca com mood contrário ao conteúdo. Linha no veredicto: `música: mood OK/FAIL`.
10. **Formato/corte** — o QA vê os frames em tamanho real e julga o enquadramento para o formato. Curto 9:16: imagens enchem o frame de ponta a ponta, cara inteira dentro com margem (testa, queixo e ombros nunca cortados), zero letterbox/bandas de vídeo longo horizontal, zero imagem esticada. Fonte horizontal que não enche 9:16 sem cortar a cara usa fundo desfocado da mesma imagem + imagem nítida centrada — nunca corte duro pela cara. Corte mau = FAIL. Linha no veredicto: `formato/corte: OK/FAIL`.
11. **Fundo limpo** — proibido fundo com riscas diagonais animadas ou padrão/textura em movimento atrás do conteúdo; fundo = cor sólida limpa ou gradiente subtil estático, o movimento vem dos cards/números/imagens. Fundo com padrão animado = FAIL. Linha no veredicto: `fundo: limpo OK/FAIL`.
