# Instagram do Cartola em Dados

Automação do [@cartolaemdados](https://www.instagram.com/cartolaemdados/): gera os posts a partir do modelo do `cartola-dados`, agenda, publica pela API oficial do Instagram e coleta as métricas.

## Conceito

O perfil é a vitrine do diário do modelo (`cartolaemdados.com.br`): o time sai **antes** da bola rolar e o resultado **depois**, acerte ou erre. Como no site, o time do modelo não sai com o mercado aberto: os posts pré só publicam a partir do fechamento. Pautas sem o time podem sair com o mercado aberto. A identidade visual é a do site: papel quadriculado, marca-texto amarelo, caneta azul para o previsto.

| Momento | Pauta | Formato | Quando publica | O que mostra |
| --- | --- | --- | --- | --- |
| Depois do fechamento | `time-modelo` | carrossel, 4 slides | no fechamento do mercado (ou ao aprovar, se for depois) | capa com a projeção, campinho, banco, Luxo e consenso que ficou de fora |
| Depois do fechamento | `story-time` | story, 1 imagem 9:16 | 1 min depois do `time-modelo` | projeção, esquema e capitão, chamando para o post |
| Depois do fechamento | `raio-x` | carrossel, 8 slides | 2 h depois do fechamento (ou ao aprovar, se for depois) | top 5 de projeção por posição, com teto e quem está no time |
| Depois da rodada | `previsto-real` | carrossel, 4 slides | próximo 12:00 | pontos contra projeção, jogador a jogador, destaques |
| Depois da rodada | `story-resultado` | story, 1 imagem 9:16 | 1 min depois do `previsto-real` | placar previsto × real, média do Cartola e mediana dos especialistas |
| Depois da rodada | `reel-previsto-real` | reel, uns 22 s | 19:00 do dia do `previsto-real` | o previsto × real em cenas: gancho com o real escondido, revelação, titulares um a um, destaques |
| Depois da rodada | `temporada` | carrossel, 3 slides | dia seguinte, 18:00 | acumulado previsto × real das rodadas registradas ao vivo |
| Entressafra | `apresentacao` | carrossel, 5 slides (`--variante entressafra`) ou reel, 15,5 s (`--variante volta`) | suspensa (a de 10/12 passou para o `fim-do-cartola`; o texto promete 2027 e precisa ser reescrito) | quem somos: os 3 passos, o que o modelo olha, a rodada boa e a ruim (35 e 36 de 2026, lidas do diário) e o que vem até 2027 |
| Entressafra | `fim-do-cartola` | carrossel, 4 slides, e `story-fim-do-cartola` (caixa de pergunta posta à mão no app, depois do carrossel) | qui 10/12/2026 18:00 (story 1 min depois) | a Globo anunciou que o Cartola não volta em 2027 e o diário fica; sem número, sem time do modelo |
| Entressafra | `arquivo` | carrossel, 5 slides; fixar no perfil à mão no app (no lugar da `apresentacao`) | dom 03/01/2027 11:00 | onde está cada coisa no diário do site: home e rodadas, temporada e como funciona; sem número, sem time do modelo |
| Entressafra | `testamos` | carrossel, 5 slides, ou reel, 17 a 20 s, conforme o episódio (`--episodio <id>`) | data da grade do episódio; da reserva, só com `--quando` | uma crença de cartoleiro posta à prova nas temporadas passadas |

Com `--quando`, todas as pautas usam o horário dado; o story sai 1 min depois e o reel 2 min depois (menos nas pautas de entressafra, que usam o horário exato).

As pautas de entressafra (`apresentacao` e `testamos`) não dependem de rodada nem mostram o time do modelo, então podem publicar com o mercado aberto. O texto aprovado fica em `conteudo/<pauta>.yaml` (arte e roteiro em `conteudo/ESPEC-fase2.md`); o código não reescreve texto. Campo com "A VERIFICAR" derruba a geração, e também campo acima do limite de caracteres da seção 4 do ESPEC (`LIMITES` em `ig/pautas/conteudo.py`). Sem `--quando`, o horário é o do campo `grade` do YAML, que segue o `calendario.md` do hub; grade sem data e hora (episódio da reserva) ou já passada exige `--quando`. A `apresentacao` entressafra vai fixada no perfil à mão, pelo app.

Os stories chamam para o carrossel ("no post de hoje"), por isso só publicam depois que o carrossel da mesma rodada sai (`depende_de` no `post.json`). Se o carrossel falhar, o story espera.

Regras do conteúdo (as mesmas do site):

- Times de especialistas só aparecem agregados (mediana e contagem), nunca com nome de time ou autor.
- Ausência de dado aparece como `–`, nunca como `0`.
- Sem travessão em nenhum texto (a legenda com travessão derruba a geração).
- Sem escudos ou fotos da Globo. Clube por sigla ou pelo nome, e a hashtag do clube pode ir na legenda.

## Fluxo

```
cartola-hub (/rodada-pre ou /rodada-pos: escalar ou pos-rodada → publicar-site → publicar-instagram)
        │  exportar_diario.py (contrato v1 do site)
        ▼
gerar.py pre|pos --pr      local: renderiza os JPEG e abre um PR com a prévia
        │
        ▼  merge do PR = aprovação
GitHub Actions publicar.yml  no merge e a cada 30 min: publica o que está no horário
GitHub Actions metricas.yml  todo dia 09:00: métricas dos posts e da conta, metricas/RELATORIO.md
                             de hora em hora: coleta final dos stories entre 20 h e 24 h de vida
GitHub Actions token.yml     toda segunda: renova o token (só no login do Instagram legado)
```

As imagens são servidas pelo próprio repositório (`raw.githubusercontent.com`, fixado no commit), por isso **o repositório precisa ser público**. O vídeo do reel sobe direto do checkout do Actions por upload resumível (`rupload.facebook.com`) no login unificado; no login do Instagram, onde esse upload não é documentado, vai por URL do repositório. Os segredos ficam nos Secrets do GitHub, nunca no código.

## Uso

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt

# o normal é rodar pela skill publicar-instagram do cartola-hub; à mão:
# depois do /escalar no cartola-dados (gera a qualquer hora, publica a partir do fechamento)
.venv/bin/python gerar.py pre --pr

# depois do /pos-rodada (a média do Cartola é opcional)
.venv/bin/python gerar.py pos --media-cartola 52.3 --pr

# uma pauta, rodada e horário específicos, sem PR (para revisar as imagens em fila/)
.venv/bin/python gerar.py previsto-real --rodada 33 --quando "2026-11-14 12:00"

# entressafra: sem rodada, no horário da grade do YAML (ou --quando)
.venv/bin/python gerar.py apresentacao --pr                      # carrossel (suspenso: reescrever sem 2027)
.venv/bin/python gerar.py fim-do-cartola --pr                  # carrossel de 10/12
.venv/bin/python gerar.py story-fim-do-cartola --pr            # story da pergunta
.venv/bin/python gerar.py arquivo --pr                         # carrossel de 03/01/2027 (fixar no perfil à mão)
.venv/bin/python gerar.py apresentacao --variante volta --pr     # reel de 30/03
.venv/bin/python gerar.py testamos --episodio media-simples --pr
.venv/bin/python gerar.py testamos --episodio xg --quando "2027-04-04 11:00" --pr   # episódio da reserva
```

- `gerar.py` lê `../cartola-dados` e `../cartola` (troque com `CARTOLA_DADOS` e `CARTOLA_SITE`) e precisa do Google Chrome (`CHROME`) e do ffmpeg (`FFMPEG`, só para reel).
- Cada post vira `fila/<temporada>-<rodada>-<pauta>/` (na entressafra, `fila/2026-entressafra-<pauta>[-<episódio ou variante>]/`) com `post.json` e, conforme o formato:
  - carrossel: `legenda.txt` e `01.jpg`, `02.jpg`... (1080×1350)
  - story: `01.jpg` (1080×1920), sem legenda, porque a API não aceita legenda em story
  - reel: `legenda.txt`, `video.mp4` (1080×1920, H.264, 30 fps, áudio AAC silencioso) e `capa.jpg`
- No 9:16, o conteúdo fica entre 240 px do topo e 400 px da base, fora da interface do Instagram (`FAIXA_TOPO` e `FAIXA_BASE` em `ig/config.py`; medida a verificar no aparelho).
- Regerar um post não publicado sobrescreve a pasta. Post publicado não é regerado.
- `publicar.py --simular` mostra o que seria publicado agora.
- `metricas.py --so-relatorio` regrava o relatório sem chamar a API.

Para tirar um post da fila antes de publicar: apague a pasta em `main` ou mude `agendado_para` no `post.json`.

## Configuração (uma vez)

Desde o fim de outubro de 2026, a Meta recomenda o **login unificado** para a API do Instagram, Este projeto aceita os dois tipos de token e decide pelo prefixo: `EA...` é token de sistema do login unificado (API em `graph.facebook.com`, não expira); `IG...` é token do login do Instagram (API em `graph.instagram.com`, vale 60 dias e o `token.yml` renova). Para forçar, defina a variável `IG_LOGIN` (`unificado` ou `instagram`).

1. **Conta profissional** no Instagram (Criador de conteúdo ou Empresa). Não precisa de Página do Facebook.
2. **App na Meta** ([developers.facebook.com/apps](https://developers.facebook.com/apps)): Criar app, caso de uso **Gerenciar mensagens e conteúdo no Instagram**, sem portfólio no assistente.
3. **Portfólio empresarial.** Em Casos de uso, Personalizar, **API setup with Unified login**: conecte um portfólio próprio do Cartola em Dados (criar é grátis; para uso na própria conta não precisa de verificação).
4. **Configuração** na mesma aba: permissões obrigatórias mais `instagram_content_publish` e `instagram_manage_insights`; expiração do token **Nunca**, se houver a opção; URL de redirecionamento `https://cartolaemdados.com.br/` (obrigatória, não é usada).
5. **Token.** Em Gerar tokens de acesso, adicione o @cartolaemdados como testador do Instagram, aceite o convite (Instagram na web: Configurações, Permissões do site, Apps e sites, Convites de testador) e clique em Gerar token. Ele aparece uma vez só. Com o app em modo de desenvolvimento, não precisa de análise do app.
6. **Confira e grave o segredo**, sem o token passar pelo histórico do shell:
   ```bash
   read -rs -p "Token: " IG_TOKEN && echo && export IG_TOKEN \
     && .venv/bin/python checar.py \
     && printf %s "$IG_TOKEN" | gh secret set IG_TOKEN -R GuilhermeDeOliveiraAmorim/cartolaemdados-instagram
   ```
   O `checar.py` mostra a conta, a cota de publicação e quando o token vence.
7. **Validade.** O token de sistema não é renovado pelo `token.yml` (ele só age com `IG_LOGIN=instagram`). Se o `checar.py` mostrar uma data de expiração, gere um novo no painel antes dela.

## Métricas

- `metricas/posts.csv`: uma linha por post e por dia, nos 30 dias depois da publicação (alcance, views, curtidas, comentários, salvos, compartilhamentos, interações, seguidores ganhos, visitas ao perfil). Dá a curva de cada post. Reel tem também tempo médio assistido (ms) e taxa de pulo; story tem respostas.
- Story só tem métrica nas primeiras 24 h (depois a API não devolve mais nada) e valores abaixo de 5 vêm vazios. Por isso há uma coleta extra de hora em hora para o story entre 20 h e 24 h.
- `metricas/conta.csv`: uma linha por dia (seguidores, alcance, visitas ao perfil, cliques no link, quem seguiu e deixou de seguir). Algumas métricas de conta só aparecem com 100 seguidores ou mais; até lá ficam vazias.
- `metricas/RELATORIO.md`: tabela por post, médias por pauta (alcance, salvos e compartilhamentos sobre o alcance) e alerta para a pauta que fica abaixo de 60% do alcance médio em 3 posts ou mais.

A API não dá métrica de cada slide de um carrossel, só do post inteiro.

## Estrutura

```
gerar.py           gera os posts na fila (local) e abre o PR
publicar.py        publica o que está no horário (Actions)
metricas.py        coleta métricas e gera o relatório (Actions)
renovar_token.py   renova o token do login do Instagram legado (Actions)
checar.py          confere token, conta e cota de publicação
ig/                config, leitura dos dados, renderização, vídeo (ffmpeg), fila, cliente da API
ig/pautas/         uma pauta por arquivo: monta slides, legenda e horário
conteudo/          texto aprovado das pautas de entressafra (YAML) e a especificação de arte e roteiro
templates/         HTML/CSS dos slides (1080×1350 no feed, 1080×1920 em story e reel) e as fontes do site (OFL)
fila/              posts gerados, aprovados e publicados
metricas/          CSVs, relatório e histórico de testes (testes.md)
contexto/          perfil, tom de voz e identidade visual, lidos pelos agentes
.claude/agents/    subagentes de conteúdo (estratégia, copy, arte, vídeo, revisão, performance)
.claude/skills/    conhecimento compartilhado pelos subagentes
```

Os subagentes servem para pauta nova, mudança de legenda ou arte e análise de métricas, na ordem descrita em `.claude/CLAUDE.md`. Antes de usar, complete o que está marcado "a preencher" em `contexto/perfil.md`.

Pauta nova: um arquivo em `ig/pautas/` com `montar(temporada, rodada, opcoes)` e o registro em `ig/pautas/__init__.py`. Pauta sem rodada declara `SEM_RODADA = True`, recebe `rodada` `None` e devolve o próprio `id`. O formato sai do campo `formato` do dict (carrossel por padrão, `story` ou `reel`); o contrato de cada um está no docstring de `ig/pautas/__init__.py`. Reel é uma sequência de cenas estáticas (template, contexto, segundos, fusão); a animação vem de renderizar o mesmo template em passos, como o `revelados` de `halteres.html`.

Guarda de estouro: o `render.slide` mede cada slide no Chrome e falha a geração (`render.Estouro`) quando o conteúdo passa do fio do rodapé (ou fica a menos de `data-folga` px dele; 24 no `barras.html`), passa da lateral ou transborda a própria caixa; a pasta do post é apagada. Pauta com `GUARDA_ESTRITA = False` só recebe o aviso: hoje `time-modelo`, `story-time` e `reel-previsto-real`, com estouros já medidos (`banco.html`, `capa_time.html` do story e `halteres.html` do reel) à espera da revisão de arte.
