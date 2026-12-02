---
name: AikiHub
description: O aikido do mundo, em português — agenda, notícias e linhagens sobre o piso modular de um tatame.
colors:
  heri: "#1e2433"
  kin: "#7d5e10"
  kin-l: "#c9a13b"
  washi: "#f5f5f0"
  tatami: "#d3d0a4"
  tatami-l: "#ecead3"
  tatami-d: "#a9a56e"
  sumi: "#1b1d1a"
  sumi-2: "#4b4d45"
  meta: "#5c5e54"
  oliva: "#45452b"
typography:
  display:
    fontFamily: "Shippori Mincho B1, Hiragino Mincho ProN, Yu Mincho, Georgia, serif"
    fontSize: "clamp(2.25rem, 5.4vw, 4.25rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.02em"
  headline-page:
    fontFamily: "Shippori Mincho B1, Hiragino Mincho ProN, Yu Mincho, Georgia, serif"
    fontSize: "clamp(2.25rem, 6vw, 4rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Shippori Mincho B1, Hiragino Mincho ProN, Yu Mincho, Georgia, serif"
    fontSize: "clamp(1.75rem, 4vw, 2.75rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Shippori Mincho B1, Hiragino Mincho ProN, Yu Mincho, Georgia, serif"
    fontSize: "1.55rem"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.02em"
  numeral:
    fontFamily: "Shippori Mincho B1, Hiragino Mincho ProN, Yu Mincho, Georgia, serif"
    fontSize: "2.5rem"
    fontWeight: 800
    lineHeight: 1
    fontFeature: "\"tnum\""
  title-list:
    fontFamily: "Zen Kaku Gothic New, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 700
    lineHeight: 1.375
  body-lead:
    fontFamily: "Zen Kaku Gothic New, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.625
  body:
    fontFamily: "Zen Kaku Gothic New, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.5
  nav:
    fontFamily: "Zen Kaku Gothic New, ui-sans-serif, system-ui, sans-serif"
    fontSize: "0.95rem"
    fontWeight: 500
    lineHeight: 1.5
  label:
    fontFamily: "Zen Kaku Gothic New, ui-sans-serif, system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 700
    lineHeight: 1.25
  mark:
    fontFamily: "Yuji Boku Marcas, Shippori Mincho B1, serif"
    fontSize: "clamp(2.25rem, 5vw, 3.25rem)"
    fontWeight: 400
    lineHeight: 1
  mark-hero:
    fontFamily: "Yuji Boku Marcas, Shippori Mincho B1, serif"
    fontSize: "clamp(2.6rem, 6.5vw, 5.25rem)"
    fontWeight: 400
    lineHeight: 1
    letterSpacing: "0.04em"
  mono:
    fontFamily: "ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "0.75rem"
    fontWeight: 400
    lineHeight: 1.5
rounded:
  none: "0px"
  selo: "3px"
  sm: "4px"
spacing:
  gutter: "20px"
  gutter-md: "40px"
  grid-gap: "20px"
  card-pad-sm: "20px"
  card-pad: "24px"
  opener-gap: "32px"
  section: "64px"
  heri-band: "14px"
  heri-edge: "4px"
components:
  masthead:
    backgroundColor: "{colors.tatami}"
    textColor: "{colors.sumi}"
    padding: "14px 40px"
  heri-band:
    backgroundColor: "{colors.heri}"
    height: "{spacing.heri-band}"
  nav-link:
    textColor: "{colors.oliva}"
    typography: "{typography.nav}"
    padding: "8px 12px"
  nav-link-active:
    textColor: "{colors.sumi}"
    typography: "{typography.nav}"
  button-primary:
    backgroundColor: "{colors.heri}"
    textColor: "{colors.washi}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "10px 20px"
    height: "48px"
  button-primary-hover:
    backgroundColor: "#2c3447"
    textColor: "{colors.washi}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.heri}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "10px 20px"
    height: "48px"
  button-secondary-hover:
    backgroundColor: "{colors.washi}"
    textColor: "{colors.heri}"
  chip-filter:
    backgroundColor: "{colors.washi}"
    textColor: "{colors.sumi-2}"
    typography: "{typography.nav}"
    rounded: "{rounded.sm}"
    padding: "6px 14px"
    height: "44px"
  chip-filter-hover:
    backgroundColor: "{colors.washi}"
    textColor: "{colors.sumi}"
  chip-filter-active:
    backgroundColor: "{colors.heri}"
    textColor: "{colors.washi}"
  card-event:
    backgroundColor: "{colors.tatami-l}"
    textColor: "{colors.sumi}"
    rounded: "{rounded.none}"
    padding: "{spacing.card-pad}"
  card-event-hover:
    backgroundColor: "#f2f0dd"
    textColor: "{colors.sumi}"
  badge-lang:
    backgroundColor: "{colors.washi}"
    textColor: "{colors.oliva}"
    rounded: "{rounded.selo}"
    padding: "0 0.35em"
  badge-type:
    backgroundColor: "{colors.tatami-l}"
    textColor: "{colors.oliva}"
    rounded: "{rounded.sm}"
    padding: "4px 12px"
  link-kin:
    textColor: "{colors.sumi}"
  link-kin-hover:
    textColor: "{colors.kin}"
  footer:
    backgroundColor: "{colors.heri}"
    textColor: "{colors.washi}"
    padding: "48px 40px"
---

# Design System: AikiHub

## Overview

**Creative North Star: "O Tatame do Dojo"**

O AikiHub é desenhado como o piso de uma sala de prática: um chão modular onde cada coisa ocupa um lugar medido. A palha de igusa, em verde-palha com uma trama fina de fios, forma só a moldura (cabeçalho, aberturas de página e faixa de fechamento). O heri, a faixa de tecido índigo quase preto que borda o tatame, marca as bordas longas: a faixa entre moldura e conteúdo, as bordas superior e inferior de cada card e de cada foto. No meio fica a coluna de leitura em washi branco-quente, onde o praticante lê agenda e notícias sem textura nenhuma atrás do texto.

A tipografia é japonesa de ponta a ponta: mincho (Shippori Mincho B1, peso 800) nos títulos e nos números de data, gothic (Zen Kaku Gothic New) em tudo que se lê de verdade, e kanji pincelados (Yuji Boku, num subconjunto próprio) como marcas de seção: 合気道 na abertura, 予定 na agenda, 便り nas notícias, 系譜 nas linhagens. O único acento é o dourado do brocado do heri, escurecido para passar contraste, que aparece como fio: sublinhado de link, anel de foco, ponto do logotipo. A densidade é de agenda, não de vitrine: abertura compacta, cards logo na primeira tela, dados reais (data da coleta, contagens) em linha de texto e não em cartões de estatística.

O mundo substituiu um visual SaaS minimalista anterior (Geist, cinzas neutros, ponto dourado, cartões de estatística, selo "ao vivo" pulsante) e recusa também o "zen" decorativo: torii, jardim de pedras, partículas douradas.

**Key Characteristics:**
- Moldura em palha de tatame com trama; leitura sempre em washi liso.
- Heri índigo nas bordas longas: faixa de 14px com dois fios dourados, borda de 4px em cards e fotos.
- Mincho 800 nos títulos, gothic no texto, kanji pincelado como marca de seção, nunca como texto.
- Um acento só, o dourado kin, sempre em linha (sublinhado, foco), nunca como área.
- Plano: profundidade por tom e por faixa, sem sombras.
- Card de evento no módulo 2:1 do tatame a partir de 768px.

## Colors

Paleta de materiais de dojo: palha esverdeada em três tons, papel washi, tinta sumi, índigo do heri e um fio de ouro.

### Primary
- **Índigo do Heri** (#1e2433): a cor estrutural. Faixa heri entre moldura e conteúdo, bordas de 4px nos cards e molduras de foto, preenchimento do botão principal e da aba/filtro ativo, fundo do rodapé, linha de 2px sob o item ativo da navegação e régua de 2px que separa seções na home. Washi sobre heri dá 14,2:1.

### Secondary
- **Ouro Velho** (#7d5e10, `kin`): o acento de texto e de estado. Anel de foco de 2px, cor de hover de títulos e links, ponto de `aiki.hub` no cabeçalho. Contraste 5,5:1 sobre washi e 5,0:1 sobre tatami-l; só 3,8:1 sobre tatami.
- **Ouro do Brocado** (#c9a13b, `kin-l`): o dourado claro do tecido. Os dois fios de ourela dentro da faixa heri, o sublinhado de 2px dos links `link-kin`, a contagem da aba ativa e o ponto do logo no rodapé, sempre sobre heri (6,4:1) ou como linha, nunca como texto sobre fundo claro.

### Neutral
- **Washi** (#f5f5f0): fundo da página e da coluna de leitura; fundo de chips, abas e selo de idioma.
- **Palha de Tatame** (#d3d0a4, `tatami`): superfície da moldura (cabeçalho, aberturas, fechamento) com a trama de igusa por cima; também `theme-color` e cor de seleção de texto.
- **Tatame Claro** (#ecead3, `tatami-l`): interior do módulo (card de evento, estado vazio), fundo de badges de tipo, trilho da barra de rolagem.
- **Palha Escura** (#a9a56e, `tatami-d`): só linha. Bordas laterais de 1px dos cards, divisórias de lista, borda de chips e do selo de idioma. Não passa contraste de texto (2,3:1 sobre washi).
- **Sumi** (#1b1d1a): texto principal e títulos (15,5:1 sobre washi).
- **Sumi Suave** (#4b4d45, `sumi-2`): texto secundário longo (local do evento, corpo de estado vazio, chip inativo).
- **Cinza Meta** (#5c5e54, `meta`): metadados (datas de notícia, ano, título original, contagem em aba inativa); 6,0:1 sobre washi.
- **Oliva** (#45452b): texto sobre palha (lead das aberturas, subtítulo do logo, navegação inativa), rótulos de tipo e ícones de apoio; 6,2:1 sobre tatami.

### Named Rules
**The Fio de Ouro Rule.** O dourado é um fio, não uma área: sublinhado, anel de foco, ponto do logo, fios de ourela. Nenhum botão, fundo ou bloco é dourado.

**The Ouro Sobre Claro Rule.** `kin` como texto só sobre washi ou tatami-l. Sobre a palha (tatami) ele cai para 3,8:1, então ali o dourado fica no sublinhado e o texto continua sumi.

**The Palha Só na Moldura Rule.** A trama de igusa vive no cabeçalho, nas aberturas de página e na faixa de fechamento. Atrás de texto corrido o fundo é sempre washi ou tatami-l liso.

## Typography

**Display Font:** Shippori Mincho B1 (com Hiragino Mincho ProN, Yu Mincho, Georgia)
**Body Font:** Zen Kaku Gothic New (com ui-sans-serif, system-ui)
**Label/Mono Font:** Yuji Boku Marcas para os kanji de marca; ui-monospace só para identificadores técnicos na página de status

**Character:** Um mincho de traço pesado e serifas em cunha dá aos títulos o peso de uma placa de dojo; o gothic de formas abertas carrega o texto em português sem sotaque. O pincel aparece só nos kanji, como o carimbo de uma seção.

### Hierarchy
- **Display** (800, clamp(2.25rem, 5,4vw, 4,25rem), 1,05): o H1 da home, "O aikido do mundo, em português", limitado a 20ch.
- **Headline Page** (800, clamp(2.25rem, 6vw, 4rem), 1,05): o H1 das páginas internas (Agenda, Notícias, Diretório, Status), sempre ao lado da sua marca pincelada.
- **Headline** (800, clamp(1.75rem, 4vw, 2.75rem), 1,05): títulos de seção ("Próximos eventos", "Últimas notícias").
- **Title** (800, 1,3rem no celular, 1,55rem a partir de 640px, 1,05): título do card de evento; nomes de linhagem no diretório em 1,5–2,25rem.
- **Numeral** (800, 2rem no celular, 2,5rem a partir de 640px, algarismos tabulares): o dia no bloco de data do card; intervalos de 3+ caracteres caem para 1,45–1,7rem.
- **Title List** (700, 1,125rem, 1,375): título de notícia na lista, em gothic, até duas linhas.
- **Body Lead** (400, 1,05–1,125rem, 1,625): lead das aberturas em oliva, 56–62ch.
- **Body** (400, 1rem, 1,5): texto corrido, campos do card em 0,95rem; parágrafos com `text-wrap: pretty`, títulos com `balance`.
- **Nav** (500, 0,95rem): navegação, abas e chips de filtro.
- **Label** (700, 0,875rem): mês do bloco de data, tipo de evento, rótulos de grupo de filtro, botões. Sem caixa-alta, sem espaçamento largo.
- **Mark** (400, clamp(2.25rem, 5vw, 3.25rem), 1): kanji pincelado de seção, `aria-hidden` com a leitura no `title`.
- **Mark Hero** (400, clamp(2.6rem, 6,5vw, 5,25rem), escrita vertical): 合気道 na abertura da home, o único traçado animado.

### Named Rules
**The Pincel É Marca Rule.** O kanji pincelado é marca de seção, não texto: sempre `aria-hidden`, sempre ao lado de um título em português em mincho que diz a mesma coisa. Nunca escrever palavras latinas na fonte de pincel, nunca usar o pincel sem o título.

**The Dois Japões Rule.** Mincho para o que se reconhece de longe (títulos, números de data, logotipo); gothic para tudo que se lê. Corpo de texto nunca em mincho.

**The Título Sem Sobretítulo Rule.** A abertura de seção é kanji + título, alinhados pela base. Não existe rótulo pequeno acima do título; o kanji ocupa esse lugar.

## Layout

Coluna central de no máximo 72rem (1152px) com calhas de 20px no celular e 40px a partir de 768px. Cada página segue a mesma sequência de piso: moldura de palha (cabeçalho fixo) → faixa heri → abertura em palha (py 32–48px) → faixa heri → conteúdo em washi (seções de 64px entre si) → faixa heri → rodapé em índigo. A faixa heri das aberturas sangra até a borda da tela, atravessando as calhas.

A abertura da home é compacta (cerca de 40vh no desktop): grade de duas colunas com 合気道 vertical à esquerda e título, lead e uma linha de dados reais à direita (eventos, notícias, organizações, data da coleta como links). Os cards de evento começam logo abaixo, ainda na primeira tela do desktop.

Cards de evento em grade de 1 coluna no celular e 2 a partir de 768px, com 20px de intervalo; a partir de 768px cada card tem proporção 2:1, o módulo do tatame. Listas de notícias são linhas com divisórias de palha escura, data numa coluna de 8,5rem à esquerda a partir de 640px. Abertura de seção com 32px até o conteúdo. Texto corrido limitado a 52–68ch. Alvos de toque de 44px (chips, abas) e 48px (botões).

**The Módulo 2:1 Rule.** O card de evento a partir de 768px tem proporção 2:1, como a esteira de tatame. Conteúdo que não cabe no módulo é resumido (título limitado em linhas, truncamento no rodapé do card), não estica o card.

## Elevation & Depth

Sistema plano. Nenhuma sombra no mundo: a profundidade vem da troca de material (palha → tatame claro → washi), da faixa heri que separa moldura e conteúdo e das bordas de 4px em índigo nos módulos. Estados de hover mudam tom e cor de borda, nunca elevam. O foco é um contorno de 2px em `kin` com 3px de afastamento; em cards e linhas clicáveis o contorno vai no contêiner inteiro (`focus-within`) e o link interno perde o seu.

Fotos são documentais (prática, seiza, kumitachi, o retrato do Fundador de 1939), recortadas entre bordas de 4px em heri, em 85% de escala de cinza que volta à cor no hover em 0,5s.

**The Piso Plano Rule.** Nada flutua sobre o tatame. Sem `box-shadow`, sem `translateY` no hover; um estado se mostra por tom, borda ou cor do texto.

## Shapes

Formas retas de esteira. O módulo (card de evento, estado vazio) tem cantos vivos (0px), bordas superior e inferior de 4px em heri e laterais de 1px em palha escura: lido como uma esteira com a faixa de tecido nas bordas longas. Controles têm cantos de 4px (botões, abas, chips, badges de tipo); o selo de idioma, de 3px. O anel de foco arredonda 2px. Não há pílulas nem cantos grandes.

**The Borda Longa Rule.** Heri marca as bordas longas (superior e inferior); as laterais, quando existem, são fio de palha. Inverter isso desmonta o tatame.

## Components

### Buttons
Firmes e de tecido: o botão é um retângulo com borda de heri.
- **Shape:** cantos levemente arredondados (4px), altura mínima de 48px, borda de 2px em heri.
- **Primary:** fundo heri, texto washi em gothic 700, padding de 10px × 20px.
- **Hover / Focus:** o primário clareia levemente para #2c3447 em 0,2s; foco no anel `kin` global.
- **Secondary:** mesmo contorno em heri sobre transparente, texto heri; no hover ganha fundo washi (usado sobre a palha da faixa de fechamento).

### Chips
- **Style:** abas de região (home) e filtros (agenda): fundo washi, borda de 1px em palha escura, texto sumi-2 em 0,95rem/500, cantos de 4px, altura de 44px. A aba da home leva a contagem em `meta` 700.
- **State:** hover troca a borda para oliva e o texto para sumi. Ativo/pressionado (`aria-pressed="true"`) vira heri cheio com texto washi; a contagem passa a `kin-l`. Transições de 0,2s.

### Cards / Containers
- **Corner Style:** cantos vivos (0px).
- **Background:** tatame claro; no hover, #f2f0dd e laterais em oliva (0,25s).
- **Shadow Strategy:** nenhuma (ver Elevation & Depth).
- **Border:** 4px heri em cima e embaixo, 1px palha escura nas laterais.
- **Internal Padding:** 20px no celular, 24px a partir de 640px.
- **Card de evento:** bloco de data à esquerda (dia em mincho tabular, mês em label sumi, ano em meta) separado por um fio de palha escura; à direita título em mincho, título original com selo de idioma quando não traduzido, instrutor/linhagem, local com ícone de pino, e uma linha de pé com tipo do evento em oliva e "Abrir na fonte · origem" com seta diagonal. O card inteiro é o link (pseudoelemento cobrindo a área) e diz ao leitor de tela que abre o site da fonte em nova aba.

### Navigation
- **Masthead:** cabeçalho fixo em palha com trama, logotipo `aiki.hub` em mincho 800 com o ponto em `kin`, subtítulo em oliva a partir de 640px, fechado pela faixa heri de 14px.
- **Links:** gothic 0,95rem/500 em oliva; hover em sumi; ativo em sumi com uma linha de 2px em heri sob o rótulo.
- **Mobile:** abaixo de 640px, botão de menu (ícone de três linhas / x) abre uma lista empilhada com divisórias de palha escura; item ativo em 700.
- **Footer:** faixa heri e bloco em índigo, logotipo com ponto `kin-l`, nota editorial em washi a 85%, data da coleta sublinhada em `kin-l`, créditos de foto e fonte em 0,75rem.

### Links
- **Link de ouro:** texto sumi com sublinhado de 2px em `kin-l` e afastamento de 0,22em; no hover texto e sublinhado passam a `kin`. Usado nos links de abertura de seção ("Agenda completa", com seta), na linha de dados da home e nos estados vazios.
- **Links de título** (cards, notícias): sem sublinhado, o texto passa a `kin` no hover da linha ou do card.

### Selo de idioma
Marca de honestidade de tradução: código do idioma original (FR, EN, JA…) num retângulo de 3px, fundo washi, borda de palha escura, texto oliva 700 em no mínimo 0,75rem, antes de todo título que ainda não foi traduzido. O texto original ao lado leva o atributo `lang` correto.

### Faixa Heri (assinatura)
A faixa de tecido do tatame: 14px de índigo com dois fios de 1px em `kin-l` a 3px e 10px do topo. Separa moldura e conteúdo no topo e no fim de cada abertura, e abre o rodapé. É decorativa (`aria-hidden`) e sangra até as bordas da tela.

### Abertura de Seção (assinatura)
Kanji pincelado (Mark) à esquerda e título em mincho (Headline, ou Headline Page no H1 das páginas internas) alinhados pela base, com um link de ouro opcional à direita ("Agenda completa →"). Quebra em duas linhas no celular sem perder o alinhamento.

### Motion
Um único momento: ao carregar a home, o pincel traça 合気道 de cima para baixo (recorte vertical de 1,1s, `cubic-bezier(0.16, 1, 0.3, 1)`, 0,15s de atraso), só com JavaScript ativo e sem `prefers-reduced-motion`. Todo o resto são transições de cor e borda de 0,2–0,25s. Com movimento reduzido, rolagem suave, revelação de foto e animações são desligadas.

## Do's and Don'ts

### Do:
- **Do** emoldurar cada página com palha (`tatami` + trama) em cima e fechar a moldura com a faixa heri de 14px antes do conteúdo em washi.
- **Do** abrir cada seção com um kanji pincelado `aria-hidden` (com leitura no `title`) ao lado de um título em mincho 800 em português.
- **Do** usar o módulo para cards e estados vazios: tatame claro, 4px de heri em cima e embaixo, 1px de palha escura nas laterais, cantos vivos, 2:1 a partir de 768px.
- **Do** usar `kin` só como fio (sublinhado, anel de foco de 2px com 3px de afastamento, hover de texto) e só sobre washi ou tatame claro quando for texto.
- **Do** marcar com o selo de idioma todo título ainda não traduzido e colocar `lang` no texto original.
- **Do** mostrar dados reais (data da última coleta, contagens) como linha de texto com links, não como cartões.
- **Do** emoldurar fotos documentais de prática entre bordas de 4px em heri, em escala de cinza que volta à cor no hover.
- **Do** manter alvos de toque de 44px (chips, abas) e 48px (botões) e o foco no contêiner inteiro de cards clicáveis.

### Don't:
- **Don't** usar sombra ou levantar elementos no hover (`box-shadow`, `translateY`); o piso é plano.
- **Don't** preencher áreas de dourado ou usar `kin`/`kin-l` como texto sobre a palha.
- **Don't** colocar a trama de palha atrás de texto corrido.
- **Don't** pôr rótulos pequenos em caixa-alta com espaçamento largo acima dos títulos nem numerar seções; o kanji é a marca da seção.
- **Don't** escrever texto latino na fonte de pincel nem usar o kanji sem o título em português.
- **Don't** voltar ao vocabulário SaaS que este mundo substituiu: cartões de estatística no hero, selo "ao vivo" com ponto pulsante, Geist ou cinzas neutros frios.
- **Don't** decorar com o "zen" de cartão-postal: torii, jardim de pedras, partículas douradas.
- **Don't** usar cores da paleta padrão do Tailwind fora dos tokens acima.
