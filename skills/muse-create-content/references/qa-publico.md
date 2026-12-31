# QA de público — fonte única (todos os modos)

Texto aprovado em 2026-12-29 (ex-`create-content-pt-br`, §QA de público). Vale para hooks expandidos, short, vox, post e foto. Os modos apontam para cá; edições do QA só acontecem neste arquivo.

## QA de público (vídeos e fotos, aprovado 2026-12-29; dois QA + notas, 2026-12-31)

Antes de publicar ou agendar qualquer peça, **dois QA independentes — nenhum é quem fez**:

- **QA1 cego** — recebe só a peça final, zero contexto/checklist/script, e julga como público: paravas o scroll? vias/lias até ao fim? partilhavas? o que está estranho? + nota geral 0–10.
- **QA2 checklist** — a lista abaixo, nota 0–10 por item + nota geral.

PASS só se **os dois** tiverem nota geral ≥ 8 e nenhum item < 6. FAIL em qualquer um → refaz → re-QA dos dois, sem limite. Defeitos sempre com frame/segundo exato; defeito visível é FAIL, sem exceção "cosmética" — mesmo fora da checklist. **O maker aprende:** defeito apanhado vira regra de criação (na cabeça/processo de quem faz), para o QA não gastar tokens a reapanhar o mesmo erro; esta skill guarda só o processo, não a lista de erros.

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
