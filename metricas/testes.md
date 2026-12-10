# Histórico de testes

Formato de registro. Teste não registrado será repetido.

| Data | Hipótese | Variável | Amostra | Resultado | Decisão |
|---|---|---|---|---|---|
| 2026-11-26 | Story e reel derivados das pautas de carrossel levam o previsto × real a quem não segue (reel) e reforçam o carrossel para quem segue (story), sem tirar alcance do carrossel | Formato: `story-time`, `story-resultado` e `reel-previsto-real` somados ao fluxo pre/pos | Rodadas 37 e 38 de 2026 e as primeiras da próxima temporada; ler com ao menos 4 de cada (abaixo disso é ruído) | Em andamento | Comparar o alcance do reel com o do `previsto-real` e o de seguidores ganhos; ver se o alcance do carrossel cai nos dias com story. Reel sem áudio: se o alcance ficar baixo, testar trilha livre de direitos antes de matar o formato |
| 2026-11-28 | `apresentacao` converte mais visita ao perfil em seguidor que post de rodada | Pauta: `apresentacao` contra `previsto-real` e `temporada`. Métrica: `follows` sobre `profile_visits` por post (`posts.csv`) | Carrossel de qui 10/12 18:00 e reel `volta` de 30/03, contra os posts de rodada de 2026. São 2 posts: leitura só indicativa. O carrossel sai fora dos horários fixos | Aguardando | A definir com a amostra |
| 2026-11-28 | Na série `testamos`, com o mesmo tipo de conteúdo, reel alcança mais quem não segue e carrossel gera mais salvos | Formato: reel contra carrossel, os dois sem trilha. Métricas: alcance e `follows` (reel), `saved` sobre `reach` (carrossel) | Grade de 13/12 a 28/03: 6 carrosséis e 4 reels (o reel `goleiro-fantasma` saiu bloqueado e o carrossel `luxo` entrou). Se o alcance dos reels ficar baixo, testar trilha livre de direitos antes de concluir contra o formato | Aguardando | A definir com a amostra |
| 2026-11-28 | `selecao` e `recordes` são os posts mais compartilhados da entressafra | Pauta `destaques-temporada`. Métrica: `shares` e `saved` sobre `reach` | 6 posts de 15/12 a 12/02, contra as outras pautas da entressafra | Aguardando | A definir com a amostra |
| 2026-11-28 | O `balanco`, que mostra a pior rodada junto da melhor, gera mais comentário que o `temporada` | Pauta `balanco` contra `temporada`. Métricas: `comments` e `follows` | Carrossel de 22/12 e reel de 02/01, contra os `temporada` das rodadas 34 a 38. São 2 posts: leitura só indicativa | Aguardando | A definir com a amostra |
| 2026-11-28 | `clube` tem a maior taxa de compartilhamento da entressafra | Pauta `clube`. Métrica: `shares` sobre `reach`, contra a média das outras pautas da entressafra | 20 posts de 05/01 a 26/03 | Aguardando | A definir com a amostra |
| 2026-11-28 | `posicao` é a pauta mais salva da entressafra | Pauta `posicao`. Métrica: `saved` sobre `reach` | 6 posts de 08/01 a 19/03 | Aguardando | A definir com a amostra |
| 2026-11-28 | `mercado-abriu` alcança mais gente que o `previsto-real` da mesma rodada, porque fala de todo jogador e não só do time do modelo | Pauta `mercado-abriu` contra `previsto-real`. Métricas: `reach` e `profile_visits` | A partir da abertura do mercado de 2027; ler com 4 rodadas ou mais | Suspensa (sem Cartola em 2027) | A definir com a amostra |
| 2026-12-09 | O `fim-do-cartola` alcança mais gente que a média das pautas da entressafra, por ser notícia | Pauta `fim-do-cartola` (carrossel de 10/12) contra a média das outras pautas da entressafra. Métricas: `reach`, `shares` e `follows` | 1 post: leitura só indicativa, sem conclusão | Aguardando | A definir; sem número esperado |

As hipóteses de 28/11 vêm de `../cartola-hub/docs/fase2-pautas.md`. Controle comum: horários fixos (ter 18:00, sex 12:00, dom 11:00) até 31/01, para a comparação entre pautas não misturar duas variáveis; comparar pautas só com 4 posts ou mais de cada.

## Conclusões vigentes
Padrões que já se sustentaram em mais de um ciclo. Cada linha com a amostra que a sustenta.

## Conclusões derrubadas
O que acreditávamos e o dado desmentiu. Manter aqui evita voltar atrás sem perceber.
