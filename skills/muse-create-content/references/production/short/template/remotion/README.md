# Template Remotion — short vertical data-driven

Projeto Remotion mínimo e funcional (1080×1920, 30 fps) com kit `AuditContext` + `Backdrop` +
`ContentSweep` + `SourceText` + `Captions` + máquinas `hook`, `mechanism`, `twist`, `rule`, `cta`.
Tudo é dirigido por `src/story/story.json` (sem texto fixo no código).

## Comandos

```bash
# 1) copiar o template para a pasta do vídeo (node_modules já instalado no template; fora dele rode npm install)
cp -R <skill>/template/remotion projeto-video
cd projeto-video

# 2) voz (um texto por bloco em segments.json) e WAVs tightened em public/story/voice-<id>.wav
python3 <skill>/scripts/cartesia_tts.py --out build/voice --segments segments.json \
  --speed 1.45 --language pt --key-file /caminho/da/chave
for id in a b t f g; do
  python3 <skill>/scripts/tighten_voice.py --in build/voice/$id.mp3 \
    --out public/story/voice-$id.wav
done

# 3) música e SFX próprios
python3 <skill>/scripts/make_music.py --duration 48 --out public/story/music.wav
python3 <skill>/scripts/make_sfx.py --out public/story/sfx

# 4) preencher src/story/story.json (chunks/spoken/data/qaSpec/factSheet). Se o TTS tiver pausas
#    fundidas e captionTimes ficar irreal, rode antes: python3 <skill>/scripts/align_cuts.py --story src/story/story.json --wav-dir public/story --write
#    e calcule os tempos:
python3 <skill>/scripts/timeline.py --story src/story/story.json --wav-dir public/story --write

# 5) render principal + auditoria (fundo congelado, sem legendas/overlays)
npx remotion render src/index.ts Story out/story.mp4 --codec=h264 --crf=20 --concurrency=1
npx remotion render src/index.ts Story out/story-audit.mp4 --codec=h264 --crf=28 --scale=0.5 \
  --concurrency=1 --props='{"audit":true}'

# 6) master -14 LUFS / TP <= -1 / H.264 CRF 24-26 / AAC 160k -> out/final.mp4
ffmpeg -hide_banner -i out/story.mp4 -af "loudnorm=I=-14:TP=-2:LRA=11:print_format=json" -f null - 2> lufs.json
# extraia measured_I, measured_TP, measured_LRA, measured_thresh, target_offset de lufs.json:
ffmpeg -y -i out/story.mp4 \
  -af "loudnorm=I=-14:TP=-2:LRA=11:measured_I=<mI>:measured_TP=<mTP>:measured_LRA=<mLRA>:measured_thresh=<mT>:offset=<off>:linear=true" \
  -c:v libx264 -preset slow -crf 24 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 44100 -movflags +faststart \
  out/final.mp4

# 7) QA 25 checks (refs/fatos vêm do qaSpec; --kit mede o hash)
python3 <skill>/scripts/qa_short.py --story src/story/story.json --video out/final.mp4 \
  --motion-video out/story-audit.mp4 --wav-dir public/story --kit src/kit \
  --ffmpeg ffmpeg --ffprobe ffprobe --json qa.json
```

## Schema do `story.json`

```jsonc
{
  "fps": 30, "width": 1080, "height": 1920,
  "blocks": [
    {
      "id": "a", "machine": "hook",          // hook | mechanism | twist | rule | cta
      "chunks": ["Legenda 1 (<=56 chars)", "..."],   // texto da legenda por chunk
      "spoken": ["Texto falado no TTS 1", "..."],     // mesmo nº/tamanho de chunks
      "afterSeg": [0, null],                  // opcional: ainda chunk i após segmento de fala i
      "cutSec": [1.25],                       // opcional: corte forçado (s) entre chunks
      // start, dur, voiceStart, audio e captionTimes são preenchidos por timeline.py
      "data": { }
    }
  ],
  "qaSpec": {
    "hook": "a:0", "thesis": "b:0", "twist": "t", "causal": "t:0", "proof": "t:3",
    "hookFacts": ["fato_hook"], "thesisFacts": ["fato_a", "fato_b"],
    "causalFacts": ["fato_causa"], "proofFacts": ["fato_causa", "fato_prova"],
    "hookLimitS": 4.0, "thesisLimitS": 14.0,
    "durationRangeS": [30.0, 55.0], "sizeRangeMB": [3.0, 25.0]
  },
  "factSheet": [
    {"id": "fato_hook", "value": "50", "literal": "trecho literal >=20 chars com o numero 50",
     "url": "https://fonte.real/...", "date": "2025-01-15", "needles": ["50"]}
  ]
}
```

### Campos de `data` por máquina

- **hook** (`machine: "hook"`): `lines` (2–4 linhas curtas, ≤26 chars cada para ficar grande),
  `accentLine` (índice da linha com tarja laranja). Sem fonte, sem data/local/título.
- **mechanism** (`machine: "mechanism"`): `kicker` (opcional, caixa alta), `headline` (≤44 chars),
  `rows` (2–3 itens `{label, value, pct, emphasis?}`; `pct` 0–100 é o tamanho da barra),
  `bridge` (frase-selo que aparece em ~56% do bloco), `source`, `sourceAt` (frame local),
  `sourceBox` `[x, y, w, h]` (use `[60, 1130, 960, 120]`).
- **twist** (`machine: "twist"`): `kicker`, `headline` (opcional), `items` (3–5 itens
  `{label, value?, emphasis?}`; `value` curto à direita), `punchline` (opcional, frase grande
  em cartão laranja), `source`, `sourceAt`, `sourceBox`.
- **rule** (`machine: "rule"`): `kicker`, `headline` (opcional), `cards` (3 itens
  `{icon?, title, text?}` — `icon` vira o círculo; sem icon usa 1/2/3), `chip` (dado-chave em
  pílula), `source`, `sourceAt`, `sourceBox`.
- **cta** (`machine: "cta"`): `headline`, `sub`, `button` (sem fonte).

Regras que o `qa_short.py` mede no frame:
- conteúdo em y≈150–1260; legendas em y≈1400–1650 (a máquina de QA recorta `crop=1080:360:0:1380`);
- `sourceBox` deve conter só o texto da fonte: 1–2 faixas claras, altura ≥14 px, e fonte com
  `fontSize 32`, ≤24 palavras, ≤2 linhas (`source` com até ~100 caracteres);
- cada `chunks[i]` ≤56 caracteres (na prática ≤48 para caber em ≤2 linhas com folga); `captionTimes`/`cutSec` vêm do `timeline.py`;
- nenhuma palavra "pergunta" ou "resposta" em lugar nenhum do `story.json`;
- movimento: `ContentSweep` e animações de conteúdo rodam também em `audit`; `Backdrop`,
  `LightSweep`, `ProgressBar`, `Captions`, `SourceText`? (fonte é estática, pode ficar) —
  o fundo congela e legendas/overlay somem no audit, então não dependa deles para movimento.

## Master/QA dicas que evitam falha

- `durationRangeS` e `sizeRangeMB` do `qaSpec` controlam os checks de duração e tamanho.
- Duração total = soma dos `dur` dos blocos (cada `dur = ceil(wav_dur*30)+tail`; `tail` padrão 8).
- Ajuste `crf` do master (24–26) e, se o MP4 passar de 15 MB, suba o CRF ou reduza a duração.
- O `qa_short.py` valida `--hook-facts` no chunk do hook, `--thesis-facts` até a tese,
  `--causal-facts` no chunk causal e `--proof-facts` no twist até a prova (fronteira de token,
  casefold). Use needles numéricos que apareçam no texto exato do chunk (ex.: "50" em "US$ 50
  milhões"), nunca needles fracos ("US$", "mil", "milhões", "%").
- `factSheet[].date` é a data da fonte, entre 2024-01-01 e 2026-12-31.
- Negativos: rodar `qa_short.py` com args trocados (ex.: `--proof t:0 --causal t:0`,
  `--causal t:2`, `--facts` com URL `.invalid`, needle `US$`, legenda adulterada trocando um needle numérico por “bônus”) deve sair com exit 1.
- No `story.json`, `durationInFrames` é recalculado por `timeline.py` com `--write`.
