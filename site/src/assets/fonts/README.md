# Fontes

- `yuji-boku-marcas.woff2`: subconjunto da **Yuji Boku** (Kinuta Font Factory, SIL Open Font License 1.1), obtida do pacote `@fontsource/yuji-boku` (arquivo `yuji-boku-japanese-400-normal.woff2`) e reduzida com `pyftsubset` aos kanji usados como marcas de seção: 合気道予定便り系譜記録.
  Para acrescentar um kanji, refaça o subconjunto com `pyftsubset <arquivo> --text="合気道予定便り系譜記録<novos>" --flavor=woff2`.
- Shippori Mincho B1 e Zen Kaku Gothic New vêm dos pacotes `@fontsource/*` (OFL 1.1), importados em `src/styles/global.css`.
