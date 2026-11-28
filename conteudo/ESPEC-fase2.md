# Especificação de arte e roteiro: `apresentacao` e `testamos`

Para o `dev-pautas` implementar `ig/pautas/apresentacao.py`, `ig/pautas/testamos.py` e os templates. Texto final em `conteudo/apresentacao.yaml` e `conteudo/testamos.yaml` (o diretor de arte não muda texto; texto que não couber volta ao copywriter com o número de caracteres).

Os três templates novos abaixo foram prototipados e renderizados com o `ig/render.py` (Chrome headless) usando todos os textos dos dois YAML, em feed e em reel. Os limites da seção 4 saem dessas medidas.

Revisão de 2026-11-27 (pendências do `revisor-senior`): a primeira medida foi a olho e deixou passar dois estouros (cena 3 dos reels `um-clube-so` e `valorizacao`, nota por cima do rodapé). Agora a medida é do próprio Chrome (seção 2, item 4) e os casos-limite da seção 4 foram renderizados com textos do tamanho máximo. Mudou: folga mínima e variante densa do `barras.html` (3.3), texto sem lista ancorado na base e maior (3.2), tabela da seção 4.

## 1. Tela e grade

| | Feed (carrossel) | Reel (9:16) |
| --- | --- | --- |
| Tela | 1080 x 1350 | 1080 x 1920 |
| Área útil | `.slide` inteiro | de 240 px do topo a 400 px da base, 100 px livres à direita (`config.FAIXA_*`, a verificar no aparelho) |
| Margens internas | 72 laterais e topo, 64 base (`.slide` em `base.html`) | as mesmas, dentro da área útil |
| Coluna | única, 936 px | única, 836 px |
| Chamada `render.slide` | `reel=False` | `reel=True` |

Mesma grade em todos os slides: topo (`Cartola em Dados` + `topo_dir`) e rodapé (domínio + paginação) fixos, chapéu sempre na mesma altura, título logo abaixo. O leitor desliza e só o conteúdo muda.

Hierarquia, três níveis no máximo por slide:
1. Título (`h1` 104 a 112 px ou `h2` 76 px, Archivo 800 a 75%) ou o número (Plex Mono 700, 56 a 84 px).
2. Texto de apoio (Source Serif 4, 34 a 40 px) e rótulos das barras.
3. Chapéu, selo, sub e nota (Plex Mono 20 a 26 px; nota em itálico serifado 26 px).

Cores, todas de `base.html` (nenhuma nova):

| Função | Variável | Hex |
| --- | --- | --- |
| Fundo | `--papel` | `#F3F5F1` |
| Texto principal, barra padrão | `--tinta` | `#14231C` |
| Texto de apoio | `--tinta2` | `#3D5248` |
| Barra e texto "fraco" (a referência que perde) | `--tinta3` | `#5E6F66` |
| Linhas | `--linha` | `#C9D2CA` |
| Marca-texto (só na palavra-chave da capa e no domínio) | `--marca` / `--marca-fundo` | `#F2D43A` / `rgba(242,212,58,.55)` |
| Ganho | `--gramado` | `#1F7A3A` |
| Perda | `--erro` | `#B4332A` |
| O que o modelo esperava (só ao vivo) | `--previsto` | `#2546A8` |

Regra de cor nesta fase: azul caneta é só para "o modelo esperava" das rodadas ao vivo (slide 4 da `apresentacao`). Número de simulação nunca vai em azul, para não parecer previsão. Barra de simulação é tinta, tinta 3, gramado ou erro.

## 2. Mudanças em templates existentes

1. **`base.html`**: o bloco `topo_dir` passa a aceitar a variável `topo_dir`, para `cartoes.html` e `cta.html` saírem sem "Rodada N" nas pautas sem rodada:
   ```
   {% block topo_dir %}{% if topo_dir is defined and topo_dir %}{{ topo_dir }}{% else %}Rodada {{ rodada }} · {{ temporada }}{% endif %}{% endblock %}
   ```
   Sem `topo_dir`, nada muda nas pautas atuais. Valores: `Série Testamos` (testamos), `Quem somos` (carrossel `apresentacao`), `Temporada 2027` (reel `volta`). Com `topo_dir`, `rodada` e `temporada` não são lidas: os protótipos renderizaram sem elas, com o `StrictUndefined` ligado.
2. **`cartoes.html`**: nova classe de valor `prev` (azul caneta), para "o modelo esperava":
   ```
   .c .v.prev { color: var(--previsto); }
   ```
3. **`cta.html`**: sem mudança. O convite para o site ("estão no site, em Como funciona") fica no texto; o caminho não entra no slide, porque o domínio a 64 px com `/como-funciona` passaria de 936 px.
4. **`base.html`, área útil e guarda de estouro**: a área útil do conteúdo é a caixa de `.corpo` (entre o fio do topo e o fio do rodapé, ou a faixa da `chamada`). `.corpo` ganha `data-folga`, a distância mínima entre o fim do conteúdo e o fio do rodapé:
   ```
   <main class="corpo" data-folga="{% block folga %}0{% endblock %}">
   ```
   Padrão 0 (o selo da capa encosta no rodapé de propósito); `barras.html` e `texto.html` usam 24. O `render.slide` mede no Chrome, depois de carregar as fontes, e **falha a geração** se: (a) o conteúdo termina a menos de `data-folga` px do fio do rodapé ou passa dele; (b) algum bloco passa da lateral da coluna; (c) algum bloco transborda a própria caixa em mais de 0,3 da altura da fonte (abaixo disso é a letra de título com entrelinha menor que 1, não estouro). Vale para todas as pautas; as três da rodada com estouro já medido (`time-modelo`, `story-time` e `reel-previsto-real`, com `GUARDA_ESTRITA = False`) só recebem o aviso até a revisão de arte delas.

## 3. Templates novos

### 3.1 `capa_pergunta.html`

Capa da série `testamos`, do carrossel `apresentacao` e gancho dos reels. Pergunta grande no alto, selo de procedência na base.

* Chapéu (`.chapeu`), depois `h1.pergunta` a 104 px (8 px menor que o `h1` padrão, para perguntas de até 5 linhas), com a palavra-chave em `.marca`.
* Selo ancorado na base (`margin-top: auto`): fio de 2 px tinta, etiqueta (Plex Mono 20 px, caixa alta) e texto (Plex Mono 700 36 px). O selo diz de onde vem o número ("Testamos nas temporadas passadas", "O que a gente olhou"), e repete a regra de rotular simulação já na capa.
* `marca_apagada` (opcional): renderiza a palavra sem o fundo amarelo. Usado só no primeiro quadro do gancho dos reels (seção 6).

```html
{% extends "base.html" %}
{% block estilo %}
h1.pergunta { font-size: 104px; line-height: .96; margin-top: 8px; }
.selo { margin-top: auto; border-top: 2px solid var(--tinta); padding-top: 28px; display: flex; flex-direction: column; gap: 14px; }
.selo strong { font: 700 36px/1.2 var(--f-dado); }
{% endblock %}
{% block corpo %}
{% set apagada = marca_apagada is defined and marca_apagada %}
<div class="chapeu">{{ chapeu }}</div>
<h1 class="pergunta">{{ titulo }}{% if marca %} <span class="{{ '' if apagada else 'marca' }}">{{ marca }}</span>{% endif %}</h1>
{% if selo %}<div class="selo"><span class="etiqueta">{{ selo.etiqueta }}</span><strong>{{ selo.texto }}</strong></div>{% endif %}
{% endblock %}
```

### 3.2 `texto.html`

Slide de texto: "o que a gente testou", "o que ficou no modelo", passos e listas. É o `cta.html` sem o domínio, com lista opcional e revelação item a item para reel.

* Chapéu, `h2` (76 px).
* **Com lista**: texto de apoio a 40 px logo abaixo do título (`max-width: 30ch`, ~33 caracteres por linha, tinta 2) e lista numerada ancorada na base, no mesmo desenho do `cta.html` (fio de 2 px, `01` em Plex Mono 24 px, item a 34 px). Repete o sistema visual do CTA.
* **Sem lista** (revisão de 2026-11-27): o texto é a resposta do slide e desce para a base, no mesmo lugar e com o mesmo fio de 2 px tinta da lista e do selo da capa (`margin-top: auto`, `padding-top: 28px`). Corpo 46 px, entrelinha 1,3, cor tinta, linha de até 30ch (~31 caracteres a 46 px). Antes ele ficava a 40 px colado no título e o slide saía com 42% a 60% de área vazia embaixo, que lia como peça inacabada. Agora o vazio fica entre a pergunta (título) e a resposta (texto), como entre a pergunta e o selo na capa: respiro com função, e a mesma estrutura em capa, lista e texto. O tamanho sobe 15%, não mais, para o título (76 px, Archivo 800 caixa alta) continuar o primeiro nível.
* `revelados` (opcional): mostra só os N primeiros itens; os outros ficam com `visibility: hidden` (não mudam o layout entre quadros).
* `nota` opcional: itálico 26 px, 20 px abaixo do texto ou da lista.
* Folga (2ª revisão, 2026-11-27): no mínimo 24 px entre o fim do conteúdo (texto, lista ou nota) e o fio do rodapé, como no `barras.html`: `.corpo { padding-bottom: 24px; }` e `data-folga="24"`. Com o texto ancorado na base e folga 0, a última linha encostava no fio (3 px no feed do `estilo-dos-times` slide 4 e nas cenas 2 e 4 do `um-clube-so`).

```html
{% extends "base.html" %}
{% block folga %}24{% endblock %}
{% block estilo %}
.corpo { padding-bottom: 24px; }
.texto { font: 400 40px/1.35 var(--f-texto); color: var(--tinta2); margin-top: 36px; max-width: 30ch; }
ul { list-style: none; margin-top: auto; border-top: 2px solid var(--tinta); }
li { padding: 26px 0; border-bottom: 1px solid var(--linha); font: 400 34px/1.35 var(--f-texto); color: var(--tinta2); display: flex; gap: 24px; align-items: baseline; }
li b { font: 700 24px/1 var(--f-dado); color: var(--tinta); min-width: 48px; }
li.oculto { visibility: hidden; }
.texto.so { font-size: 46px; line-height: 1.3; color: var(--tinta); margin-top: auto; padding-top: 28px; border-top: 2px solid var(--tinta); max-width: none; }
.texto.so span { display: block; max-width: 30ch; }
{% endblock %}
{% block corpo %}
{% set rev = revelados if revelados is defined and revelados is not none else (itens or [])|length %}
<div class="chapeu">{{ chapeu }}</div>
<h2>{{ titulo }}</h2>
{% if texto %}<p class="texto{% if not itens %} so{% endif %}">{% if itens %}{{ texto }}{% else %}<span>{{ texto }}</span>{% endif %}</p>{% endif %}
{% if itens %}<ul>{% for item in itens %}<li{% if loop.index > rev %} class="oculto"{% endif %}><b>{{ "%02d"|format(loop.index) }}</b><span>{{ item }}</span></li>{% endfor %}</ul>{% endif %}
{% if nota %}<p class="nota" style="margin-top:{{ '20px' if itens or texto else 'auto' }}">{{ nota }}</p>{% endif %}
{% endblock %}
```

### 3.3 `barras.html`

O número principal da série. Por que não `halteres.html`: a legenda dele é fixa em "previsto/real" e o ponto azul é previsão; aqui são resultados de simulação ou contagens, e a legenda mentiria. `cartoes.html` fica para quando o número não é comparável numa escala (`estilo-dos-times`).

* Chapéu, `h2`, selo em caixa (Plex Mono 600 22 px, borda 2 px tinta) com o rótulo da simulação ou do recorte. Obrigatório quando o número é de simulação.
* Até 4 linhas. Cada linha: rótulo (Archivo 800 46 px a 70%) e sub (Plex Mono 22 px, tinta 3) à esquerda, valor (Plex Mono 700 56 px) à direita, e a barra de 20 px numa faixa de 28 px abaixo, partindo do zero.
* Escala: a mesma `escala()` de `ig/pautas/previsto_real.py` (inclui o zero, folga de 6%), passada como `x`. Barras negativas crescem para a esquerda do zero. Eixo sempre começa no zero: não truncar para "aumentar" diferença.
* Classes por linha: padrão (tinta), `fraco` (tinta 3, a referência), `pos` (gramado), `neg` (erro).
* `revelados` (opcional), como no `halteres.html`: linhas além de N mostram rótulo e sub, sem barra e sem valor.
* `nota` opcional abaixo da lista: é onde vai "Simulação. ..." quando o selo não basta.
* Folga (revisão de 2026-11-27): no mínimo 24 px entre o fim da nota (ou da lista, sem nota) e o fio do rodapé. `.corpo` com `padding-bottom: 24px` e `data-folga="24"`: a lista (`flex: 1`) ocupa o resto e a guarda do render confere. Sem essa folga a nota encostava no rodapé e, com 4 linhas no reel, passava 13 px por cima dele.
* Variante densa, com 4 linhas (feed e reel): `.lista.densa`, com `.item` de padding 12 → 6 px e `.graf` de margin-top 16 → 10 px. São 18 px a menos por linha (72 px nas 4), o que devolve a folga de 24 px no reel com título de 1 linha e nota de 1 linha, e no feed com a nota de 2 linhas do `tiro-curto`. Com até 3 linhas nada muda.

```html
{% extends "base.html" %}
{% block folga %}24{% endblock %}
{% block estilo %}
.corpo { padding-bottom: 24px; }
.selo { display: inline-block; align-self: flex-start; margin-top: 28px; padding: 8px 12px; border: 2px solid var(--tinta); font: 600 22px/1 var(--f-dado); letter-spacing: .08em; text-transform: uppercase; }
.lista { margin-top: 36px; border-top: 2px solid var(--tinta); flex: 1; display: flex; flex-direction: column; }
.item { flex: 1; max-height: 210px; display: flex; flex-direction: column; justify-content: center; border-bottom: 1px solid var(--linha); padding: 12px 0; }
.cab { display: flex; align-items: baseline; justify-content: space-between; gap: 24px; }
.rot { font: 800 46px/1 var(--f-titulo); font-stretch: 70%; text-transform: uppercase; }
.sub { font: 500 22px/1.3 var(--f-dado); color: var(--tinta3); margin-top: 8px; }
.val { font: 700 56px/1 var(--f-dado); letter-spacing: -.03em; white-space: nowrap; }
.graf { position: relative; height: 28px; margin-top: 16px; }
.trilho { position: absolute; left: 0; right: 0; top: 13px; height: 2px; background: var(--linha); }
.zero { position: absolute; top: 0; bottom: 0; width: 2px; background: var(--tinta3); }
.barra { position: absolute; top: 4px; height: 20px; background: var(--tinta); }
.item.fraco .barra { background: var(--tinta3); } .item.fraco .val, .item.fraco .rot { color: var(--tinta3); }
.item.pos .barra { background: var(--gramado); } .item.pos .val { color: var(--gramado); }
.item.neg .barra { background: var(--erro); } .item.neg .val { color: var(--erro); }
.item.oculto .barra { display: none; } .item.oculto .val { visibility: hidden; }
.lista.densa .item { padding: 6px 0; } .lista.densa .graf { margin-top: 10px; }
{% endblock %}
{% block corpo %}
{% set rev = revelados if revelados is defined and revelados is not none else itens|length %}
<div class="chapeu">{{ chapeu }}</div>
<h2>{{ titulo }}</h2>
{% if selo %}<span class="selo">{{ selo }}</span>{% endif %}
<div class="lista{% if itens|length >= 4 %} densa{% endif %}">
{% for a in itens %}
<div class="item {{ a.get('classe','') }}{% if loop.index > rev %} oculto{% endif %}">
  <div class="cab"><div><div class="rot">{{ a.rotulo }}</div>{% if a.get('sub') %}<div class="sub">{{ a.sub }}</div>{% endif %}</div><span class="val">{{ a.texto }}</span></div>
  <div class="graf"><div class="trilho"></div><div class="zero" style="left: {{ x(0) }}%"></div><div class="barra" style="left: {{ [x(0), x(a.valor)]|min }}%; width: {{ ((x(a.valor) - x(0))|abs)|round(2) }}%"></div></div>
</div>
{% endfor %}
</div>
{% if nota %}<p class="nota" style="margin-top:20px">{{ nota }}</p>{% endif %}
{% endblock %}
```

## 4. Limites de texto por campo

Medidos no Chrome (revisão de 2026-11-27): cada limite foi renderizado com texto do tamanho máximo, todos os campos do slide no máximo ao mesmo tempo, e passou na guarda da seção 2 (item 4). Archivo a 75% em caixa alta rende ~17 caracteres por linha a 104 px no feed e ~15 no reel; `h2` ~24 no feed e ~21 no reel. Passou do limite, o texto volta ao copywriter; não diminuir fonte. O `gerar.py` falha a geração quando um campo passa do limite (`ig/pautas/conteudo.py`, `LIMITES`) e, independente disso, quando o Chrome mede estouro.

O que mudou na tabela: a primeira versão permitia combinações que não cabiam (lista com 4 itens de 120 caracteres, 4 barras no reel com nota de 2 linhas) e tinha o CTA do reel em 36, abaixo do que cabe.

| Template | Campo | Feed | Reel | Maior usado hoje |
| --- | --- | --- | --- | --- |
| todos | `chapeu` | 30 | 30 | 30 (`estilo-dos-times` slide 3) |
| `capa_pergunta` | `titulo` + `marca` | 72 car., até 5 linhas | 55 car., até 5 linhas | 71 (capa `apresentacao`, feed); 53 (`quem-joga`, reel) |
| | `selo.etiqueta` | 40 | 40 | 36 |
| | `selo.texto` | 38 | 38 | 33 |
| `texto` | `titulo` | 44 (2 linhas); 24 (1 linha) com lista | 40 (2 linhas) | 33 feed; 31 reel; 23 com lista |
| | `texto` sem lista (46 px, ancorado na base) | 220 | 180 | 193 (`estilo-dos-times` slide 4); 178 no reel (`capitao` cena 2) |
| | `texto` com lista (40 px, no alto) | 110 | 60 | 105 (`apresentacao` slide 3); 52 no reel (`volta` cena 2) |
| | `itens` | 4 itens de até 80 car., sem nota; ou 3 de até 120 (até 90 com nota) | até 3, 90 car. cada | 71 com 4 itens, 116 com 3 (`descobertas`); 81 no reel |
| | `nota` | 85 | 75 | 73 feed; 60 reel |
| `barras` | `titulo` | 44 com até 3 linhas de barra; 24 com 4 | 40 com até 3; 20 com 4 | 33 feed; 20 com 4 no reel |
| | `selo` | 32 | 32 | 31 |
| | `rotulo` | 24 | 24 | 24 |
| | `sub` | 34 | 32 | 28 feed; 32 reel (`capitao`) |
| | `texto` (valor) | 6 | 6 | 5 |
| | linhas | 4 (densa) | 4 (densa, só com título de 1 linha) | 4 |
| | `nota` | 85 (até 2 linhas) | 75 com até 3 linhas; **68 (1 linha) com 4** | 81 (`tiro-curto`, 4 linhas, feed); 67 (`um-clube-so`, 4 linhas, reel) |
| `cartoes` | `titulo` (`h2`) | 24 (1 linha) | 21 | 17 |
| | `nome` | 18 (até 2 linhas) | 18 (até 2 linhas; era 16, medido de novo) | 17 (`O modelo esperava`, feed e reel) |
| | `linha` | 30 | 26 | 28 feed; 23 reel (`volta`) |
| | `valor` | 7 | 7 | 7 (`C$ 14,2`) |
| `cta` | `titulo` (`h1` 112) | 40 (3 linhas) | 40 (3 linhas) | 35 feed; 40 reel (`quem-joga`) |
| | `texto` | 120 | 110 | 89 feed; 107 reel (`valorizacao`) |
| Legenda | total | 2.200 (a verificar) | idem | 916 (`capitao`) |
| | hashtags | 30 (a verificar) | idem | 5 |

## 5. Slide a slide

### `testamos`, carrossel (5 slides, mesmo molde em todos)

| Slide | Template | Conteúdo |
| --- | --- | --- |
| 1 | `capa_pergunta.html` | pergunta do cartoleiro, selo com a procedência |
| 2 | `texto.html` | o que a gente testou, numa frase |
| 3 | `barras.html` (padrão) ou `cartoes.html` (`estilo-dos-times`) ou `texto.html` com lista (`proximos-testes`, `descobertas`) | o número principal |
| 4 | `texto.html` | o que ficou no modelo |
| 5 | `cta.html` | pergunta para comentário no título; texto fixo do convite para o site, em Como funciona (`serie.cta_padrao`) |

Exceções, todas já no YAML: `proximos-testes` usa `texto.html` nos slides 2, 3 e 4 (sem número no 3, como a ficha pede); `descobertas` usa `texto.html` com lista no 2 e texto nos 3 e 4.

### `apresentacao`, carrossel (5 slides, fixado no perfil)

| Slide | Template | Conteúdo |
| --- | --- | --- |
| 1 | `capa_pergunta.html` | "Um modelo escala o Cartola. A gente mostra o resultado, acerte ou erre." |
| 2 | `texto.html` com 3 itens | os 3 passos |
| 3 | `texto.html` com 4 itens | o que o modelo olha |
| 4 | `cartoes.html` com 4 cartões (`pos`, `prev`, `neg`, `prev`) | rodada 35 e 36, o real e o esperado lado a lado, do mesmo tamanho |
| 5 | `cta.html` com 3 itens | o que vem até 2027 e o site |

Slide 4: os números saem do diário (`fonte.py`, `content/rodadas/2026-35.json` e `2026-36.json`: `resultado.pontos` e `time.projecao`), não do YAML, que só guarda os rótulos. `linha` do cartão do real é `num(abs(real - proj))` + "acima/abaixo do esperado"; a do esperado é "titulares, capitão 1,5×" (a projeção do time soma os titulares com o capitão valendo 1,5).

## 6. Reels

Mesmo pipeline do `reel-previsto-real`: cada cena é um slide 9:16 (`render.slide(..., reel=True)`), e `video.compor` junta as cenas em MP4 com corte seco ou fusão de 0,3 s (`FUSAO`). A pauta devolve `{"formato": "reel", "cenas": [(template, ctx, segundos, fundir)], "capa": (template, ctx), ...}`, como `reel_previsto_real.montar`. O tempo de cada cena já inclui a fusão de entrada. O áudio é a faixa silenciosa do `video.py`; não há fala, e o texto na tela carrega tudo (a maioria assiste sem som).

### Construtor único da série `testamos`

| Cena | Template | Tempo | Entrada | O que acontece |
| --- | --- | --- | --- | --- |
| 1a | `capa_pergunta.html`, `marca_apagada=True` | 1,2 s | corte | a pergunta, sem marca-texto |
| 1b | `capa_pergunta.html` | 1,8 s | corte seco | o marca-texto acende na palavra-chave: mudança de estado nos 3 primeiros segundos, sem vinheta nem logo |
| 2 | `texto.html` | 3,5 s | fusão | o que a gente testou |
| 3 | `barras.html` com `revelados` 0, 1, ..., N | 1,0 s no 0; 1,2 s em cada linha; 2,2 s na última | fusão só no 0, corte seco entre revelações | o número revelado linha a linha, como o `halteres.html` no `reel-previsto-real` (lá 0,4 s por titular; aqui 1,2 s, porque são 2 a 4 linhas e cada uma traz um número para ler) |
| 4 | `texto.html` | 3,5 s | fusão | o que ficou no modelo |
| 5 | `cta.html` | 3,0 s | fusão | pergunta para comentário |

Capa do reel (`cover_url`): o quadro 1b (com marca-texto), em 9:16. O conteúdo fica na área útil, que também cabe no recorte 3:4 da grade do perfil (a verificar).

Cada episódio no YAML lista as cenas com `tempo`, `campos`, `revelar`, `acao_visual` e `nota_de_corte`. Exceção: `quem-joga` abre com o placar (barras na cena 2) e põe dois `texto.html` em seguida; a ficha da pergunta já é sobre o placar.

| Reel | Cenas | Duração | Valor que muda |
| --- | --- | --- | --- |
| `goleiro-fantasma` | 1, 2, 3 (3 barras), 4, 5 | 18,6 s | a jogada parece esperta → rende 0,15 por rodada |
| `capitao` | 1, 2, 3 (2 barras), 4, 5 | 17,4 s | existe regra esperta → nenhuma ganhou; o perfeito ninguém sabe antes |
| `um-clube-so` | 1, 2, 3 (4 barras), 4, 5 | 19,8 s | limitar protege → limitar custou pontos nos 8 testes |
| `quem-joga` | 1, 3 (3 barras), 2, 2, 5 | 18,1 s | o modelo perdeu → metade é saber quem joga |
| `valorizacao` | 1, 2, 3 (4 barras), 4, 5 | 19,8 s | valorizar paga → o patrimônio subiu, os pontos não |

Os dois reels com 4 barras (`um-clube-so` e `valorizacao`) usam a variante densa do `barras.html` (3.3), com título de 1 linha e nota de 1 linha.

### Reel `volta` (`apresentacao`)

| Cena | Template | Tempo | Entrada |
| --- | --- | --- | --- |
| 1a / 1b | `capa_pergunta.html` ("O Cartola volta. O modelo também."), sem e com marca-texto | 1,0 s + 1,5 s | corte |
| 2 | `texto.html` com 3 passos, `revelados` 1, 2, 3 | 1,5 + 1,5 + 3,0 s | fusão na entrada, corte seco entre passos |
| 3 | `cartoes.html`, os 4 cartões do slide 4 | 4,0 s | fusão |
| 4 | `cta.html` "Acerte ou erre, a gente mostra" | 3,0 s | fusão |

Total 15,5 s. Nenhum plano passa de 4 s sem evento.

**Antes de gerar (30/03): rever a escolha das rodadas.** O reel usa as rodadas 35 e 36 de 2026 fixas (`RODADAS` em `ig/pautas/apresentacao.py`, nota `rever_antes_de_gerar` no YAML). Até lá as rodadas 37 e 38 terão saído; a regra é mostrar a rodada boa e a ruim do mesmo tamanho, não escolher a que favorece. Não muda agora.

### Checklist do roteiro

* [x] Funciona sem som: não há fala; todo número está na tela.
* [x] Algo muda do primeiro ao último segundo: cada reel tem o "valor que muda" acima.
* [x] Nenhum plano com mais de 4 s sem evento (o maior é 3,5 s; no `volta`, 4,0 s).
* [x] Promessa do hook cumprida antes do fim: a resposta vem na cena 3 ou 4.
* [~] Um CTA falado e escrito: escrito só (não há fala).
* [x] Nada antes do hook.

### Plano de gravação

Nenhum plano gravado: tudo é gerado por código, sem câmera nem microfone. Se um dia entrar narração, gravar só o áudio (celular a 20 cm, ambiente fechado) e manter o texto na tela igual; áudio ruim é pior que nenhum.

### Experimento declarado

Hipótese da ficha: com o mesmo tipo de conteúdo, reel alcança mais gente que não segue e carrossel gera mais salvos. 5 reels e 5 carrosséis na grade. Pelo `CLAUDE.md` do conselho, o `analista-performance` registra a hipótese em `metricas/testes.md` antes do primeiro post (13/12). Sem trilha sonora, como no teste de formatos já registrado; se o alcance dos reels ficar baixo, testar trilha livre de direitos antes de concluir contra o formato.

## 7. Plataforma

Confirmado na skill `formatos-instagram` (verificada em 2026-11-26):
* Feed 1080 x 1350 (4:5); a primeira mídia do carrossel define a proporção das demais.
* Reel 1080 x 1920 (9:16), MP4 H.264, AAC, 23 a 60 fps, de 3 s a 15 min, até 300 MB; capa JPEG até 8 MB em sRGB. O `ig/video.py` já entrega nesse formato. Pela API não dá para escolher música da biblioteca.

A verificar:
* Faixas de interface do reel (240 px topo, 400 px base, 100 px direita): medida adotada no projeto, não confirmada no aparelho.
* Recorte 3:4 da capa do reel na grade do perfil.
* Limite de caracteres da legenda (o retrato usual é 2.200) e de hashtags (usual 30). A maior legenda aqui tem 906 caracteres e 5 hashtags, longe dos dois.
* Número máximo de slides no carrossel orgânico. Usamos 5, abaixo de qualquer limite conhecido.
* Fixar post no perfil (`apresentacao`): não consta na skill se a API permite; se não permitir, é manual pelo app.

## 8. Para o `dev-pautas`

1. `requirements.txt` e `requirements-ci.txt` não têm `pyyaml`. Ou adiciona a dependência, ou o conteúdo vira JSON. O YAML aqui é a fonte de texto aprovada; manter um formato só.
2. `gerar.py`/pauta `testamos` com `--episodio <id>`, lendo o bloco do episódio. `numeros`, `hooks`, `divergencias` e `checklist_obs` são para revisão e não vão ao post.
3. A legenda passa pelo `comum.legenda()` (barra travessão). `serie.cta_padrao` e `serie.legenda_convite` são fixos da série; o código não os repete em cada episódio.
4. O texto alternativo de cada slide é o campo `alt` (terceiro elemento da tupla de slides, como nas pautas atuais).
5. Horário: a grade só define ter 18:00, sex 12:00 e dom 11:00. A `apresentacao` de 10/12 cai numa quinta (ver dúvidas no relatório). O agendamento das pautas de entressafra não depende do fechamento; sem `--quando`, falhar em vez de escolher horário.
6. `odds-finalizacoes` tem `sub: "A VERIFICAR"` em duas barras: a geração deve falhar se encontrar "A VERIFICAR" em qualquer campo.
7. `apresentacao` lê as rodadas 35 e 36 do diário (`fonte.py`); o YAML não fixa os pontos.

## 9. Revisão de arte (checklist `direcao-de-arte`)

* [x] Legível em miniatura de 150 px: capa com `h1` a 104 px e no máximo 5 linhas.
* [x] Um ponto focal por slide: a pergunta na capa, o maior número no slide 3, o título nos de texto.
* [x] Três níveis de hierarquia no máximo (seção 1).
* [x] Alinhamento em eixo único à esquerda; valores das barras alinhados à direita da coluna.
* [x] Ativos da marca: quadriculado, marca-texto na palavra-chave, topo e rodapé fixos, azul só para o esperado ao vivo.
* [x] Texto dentro das margens: medido pelo Chrome em todos os slides e cenas, com a guarda do render (seção 2, item 4) falhando a geração em caso de estouro. A conferência a olho da primeira versão deixou passar dois estouros.
* [x] Espaço vazio com função (revisão de 2026-11-27): slide de texto sem lista tinha de 42% a 60% de vazio embaixo do texto. Agora o texto desce para a base com o fio, como lista e selo, e o vazio fica entre pergunta e resposta (3.2).
* [x] Mesma proporção em todos os slides.
* [!] Três famílias tipográficas, uma acima do limite da skill: decisão herdada do site (`contexto/identidade-visual.md`), mono só em número e rótulo.
* [!] `texto.html` com lista e sem texto de apoio deixa um vazio grande entre título e lista (a lista é ancorada na base, como no `cta.html`). Por isso todos os slides com lista ganharam texto de apoio; manter essa regra.
* [!] Em `barras.html`, comparações próximas (85,0 contra 79,0; 7,3 contra 7,4) ficam com barras quase iguais, porque o eixo começa no zero. É de propósito: o número escrito carrega a diferença, e o gráfico não exagera.
