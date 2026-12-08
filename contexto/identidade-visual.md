# Identidade visual

Direção "Placar", a mesma do site (cartolaemdados.com.br). A fonte da verdade é `../cartola-hub/docs/design-system.md` (tokens, componentes, regra de cor, clubes, acessibilidade). Este arquivo só resume o que o Instagram usa; se divergir, vale o doc do hub. Os tokens vêm do site: `templates/tokens.json` é cópia de `design/tokens.json` do `../cartola`, injetada em `templates/base.html` por `ig/render.py` e conferida por `ig/tokens.py` no `gerar.py`.

## Tipografia
- Archivo variável (eixo `wdth` 62 a 125 e `wght`) para título, nome e número, com algarismos tabulares. Título em caixa alta a 75%, nome a 87%, número a 100%.
- IBM Plex Mono 500, 600 e 700 só em rótulo, aba, sigla, moldura e nota de fonte.
- Sai a serifa. Duas famílias.

## Paleta
Só o tema escuro, com os tokens de 2.1 do doc: fundo `#0E1311`, cartão `#18201C`, fio `#2C3832`, texto `#F2F5F3`, texto 2 `#A3B0A9`, previsto `#7C9BFF`, acima `#3DDC84`, abaixo `#FF6B5E`, marca `#FFD23F`. Fundo liso, sem textura. Cor de clube só em pílula de sigla.

## Ativos distintivos
- Cartão com aba amarela
- Régua com anel (previsto) e disco (real)
- Selo de contorno na cor de função (verde acima, vermelho abaixo, neutro igual ou sem real)
- Pílula de sigla do clube (cheia é clube; contorno é função; contorno neutro quando a luminância fica abaixo de 3:1)
- Título em duas vozes (a segunda em amarelo)
- C amarelo do capitão. O C vazado (capitão que saiu, só contorno amarelo) não conta nos 3 elementos amarelos do slide.
- Clube por sigla, nunca escudo ou foto. Saem quadriculado, marca-texto e caneta azul como metáfora.

## Grade
- Feed 4:5, 1080 x 1350, margens 96 (topo), 108 (laterais) e 88 (base).
- Story e reel 9:16, 1080 x 1920: conteúdo na área útil de y 288 a 1472 (faixas de 240 e 400 mais 48 de respiro), laterais de 108. Medidas das faixas a verificar no aparelho; ficam em `ig/config.py`.
- No máximo 7 linhas e 3 elementos amarelos por slide (o C vazado, só contorno, não conta); corpo a 32 px ou mais. Time com mais de 7 linhas no halteres divide em dois slides: defesa e técnico, depois meio e ataque; quem entrou do banco aparece na posição de quem saiu.

## Templates
`capa_resultado`, `halteres`, `cartoes`, `cta`, `capa_time`, `campo`, `banco`, `capa_raiox`, `posicao`, `capa_pergunta`, `texto` e `barras`, em `templates/`, com os componentes em `templates/base.html` e `templates/componentes.html`.
