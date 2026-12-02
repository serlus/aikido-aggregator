# Product

<!-- impeccable:product-schema 1 -->

> Escrito sem entrevista: o dono pediu para seguir sem pausas. Fatos tirados do PRD.md, do ARCHITECTURE.md, do código e da conversa. Itens marcados *(inferido)* devem ser confirmados.

## Platform

web

## Users

- **Praticante de aikido no Brasil** (principal): quer descobrir seminários (estágios) perto de casa e eventos internacionais que valem a viagem, e entender a linhagem de quem ensina. Acessa sobretudo pelo celular *(inferido)*.
- **Praticante lusófono em geral**: quer acompanhar notícias do Hombu Dojo, da FFAAA e de outras matrizes em português, sem ler japonês ou francês.
- **O dono (Sergio)**: usa o site para organizar a própria pesquisa e acompanhar fontes do Japão e da França sem visitar 15 sites.
- **Instrutor ou dono de dojo** *(inferido, objetivo de v2)*: quer ver se o próprio dojo, federação ou linhagem aparece e como.

## Product Purpose

Reunir num lugar só, em português, a agenda de seminários, as notícias e o diretório de linhagens do aikido, hoje espalhados em dezenas de sites em 4+ idiomas. O sucesso é o praticante achar em segundos um seminário relevante para ele e confiar que a informação é atual e leva à fonte original.

## Positioning

Agenda unificada de seminários que cruza Japão, França e América do Sul, com filtros por linhagem, país e formato. Não existe outra. Coleta automática de fontes oficiais, com tradução dos títulos e transparência total sobre de onde vem cada item (página de status das fontes).

## Operating Context

- Modelo editorial: título + resumo + link para a fonte original; o conteúdo integral fica sempre no site de origem.
- Dados coletados por scrapers em cadências calibradas por fonte (diária, semanal, quinzenal), via GitHub Actions; o site estático é reconstruído a cada coleta.
- Vocabulário da comunidade: seminário/estágio (stage), keiko, exame, shihan, sensei, dojo, linhagem, Hombu Dojo, Aikikai, FFAAA.

## Capabilities and Constraints

- Astro 5 + Tailwind 4, site estático no GitHub Pages; dados lidos de SQLite em build time (`db/aikido.db`).
- Páginas: home, agenda (com filtros), notícias, diretório de linhagens, status dos scrapers.
- Campos de evento: datas, cidade, país, região, online, instrutor, linhagem, organização. Instrutor quase sempre vazio hoje.
- Tradução dos títulos via Gemini com cache; cobertura parcial (itens recentes sem `title_pt`).
- Fora de escopo em v1: contas de usuário, submissão de eventos por terceiros (planejada na Fase 8), redes sociais, app, monetização.
- Lighthouse mobile ≥ 90 nas 5 páginas foi uma meta atingida e deve ser mantida.

## Brand Commitments

- Nome: **AikiHub** (marca escrita `aiki.hub`).
- Tese: "O aikido do mundo, em português" / "do Hombu Dojo ao Sul do Brasil".
- Direção visual pedida pelo dono (2026-12-01): estética japonesa marcada, com tipografia e caligrafia próprias.
- Respeito às fontes: créditos de foto com licença, links para o original, robots.txt respeitado.

## Evidence on Hand

- Dados reais coletados: ~33 fontes, 327 itens, eventos futuros (hoje majoritariamente França/Tissier e Hombu), 10 linhagens, 35 organizações.
- Fotos auto-hospedadas do Wikimedia Commons com licenças em `site/src/assets/img/CREDITS.json` (torii de Itsukushima, jardim do Ryōan-ji, kumitachi, retrato de Morihei Ueshiba em domínio público).
- Não existem: depoimentos, números de visitantes, parcerias oficiais com federações. Não inventar.

## Product Principles

1. A fonte original é sempre a autoridade; o AikiHub organiza e aponta, não substitui.
2. Português primeiro: o que não estiver traduzido é sinalizado, nunca disfarçado.
3. Relevância local: o praticante brasileiro precisa ver o que acontece perto dele antes do resto do mundo.
4. Honestidade sobre o frescor dos dados: mostrar quando foi a última coleta, nunca fingir "ao vivo".
5. Leve e rápido no celular.

## Accessibility & Inclusion

WCAG 2.1 AA: contraste mínimo 4,5:1 no texto, foco visível, respeito a `prefers-reduced-motion`, navegação por teclado. Conteúdo em pt-BR com termos japoneses e franceses marcados com `lang` quando possível.
