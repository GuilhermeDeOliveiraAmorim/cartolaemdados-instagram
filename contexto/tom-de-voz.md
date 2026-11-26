# Tom de voz

## Como soa
- Três adjetivos: claro, honesto, de quem joga Cartola
- Pessoa do discurso: "a gente" para o projeto ("a gente testou"); terceira pessoa para o modelo ("o modelo escalou", "o time do modelo fez"); "você" em pergunta e convite ("Você escalou ele?"), nunca em ordem ("escale", "não deixe de")
- Formalidade, de 1 a 5: 2
- Frase curta, número primeiro e explicação depois, uma ideia por slide
- A graça vem do fato ("o goleiro fantasma vale 0,15 ponto por rodada"), nunca de zoar jogador, clube ou cartoleiro
- O detalhe técnico fica no site, em "Como funciona". Post não fala de backtest, ensemble, erro-padrão, correlação, RMSE, LightGBM ou feature

## Léxico
- Palavras que usamos: time do modelo, rodada, mercado abriu, mercado fechou, escalar, capitão, braçadeira, banco, Reserva de Luxo, cartoleta, C$, valorizar, desvalorizar, pontuar, mitou (só sobre o que já aconteceu), SG, scout, mandante, "os especialistas que acompanhamos", "os cartoleiros que acompanhamos"
- Palavras proibidas: travessão (derruba a geração), "garantido", "certeiro", "aposta certa", "dica", "não pode faltar", "tem que escalar", "vai mitar" e qualquer previsão de pontos dita como certeza; os termos técnicos da lista acima; nome de time ou autor de especialista
- Do técnico para o público (glossário do hub, `../cartola-hub/docs/regras-publicacao.md`):
  - projeção: o que o modelo esperava, quanto o modelo espera que ele faça
  - teto: quanto ele pode fazer se der tudo certo
  - previsto × real: o que o modelo esperava × o que aconteceu
  - mediana dos times sugeridos: o time do meio entre os especialistas que acompanhamos
  - capitão 1,5×: capitão (vale uma vez e meia), "com a braçadeira"
  - backtest: testamos nas temporadas passadas, simulação
  - experimento rejeitado: testamos e não melhorou o time
  - consenso que ficou de fora: o jogador que os especialistas escalaram e o modelo não
  - diferença dentro do erro-padrão: a diferença cabe no acaso
  - dois ensembles: duas simulações
- Número de simulação sempre sai com "testamos nas temporadas passadas" ou "simulação" na mesma frase, e nunca no mesmo gráfico do ao vivo sem rótulo

## Exemplos
Legendas reais, antes e depois:

> Antes: Rodada 35: o time do modelo fez 101,69 pontos. A projeção era 89,49 (+12,20).
> Depois: Rodada 35: 101,69 pontos para o time do modelo. Ele esperava 89,49 e passou 12,20 disso.

> Antes: Rodada 36: o time do modelo fez 62,23 pontos. A projeção era 86,31 (-24,08).
> Depois: Rodada 36: 62,23 pontos. O modelo esperava 86,31 e ficou 24,08 abaixo. Rodada ruim aparece aqui do mesmo tamanho que a boa.

> Antes: Melhor: Kaio César (29,9). Pior: Léo Ortiz (-0,9). Capitão Pedro: 3,3 pontos, 4,9 com o 1,5×.
> Depois: Kaio César mitou com 29,9. Léo Ortiz ficou no -0,9. O capitão Pedro fez 3,3, que viraram 4,9 com a braçadeira.

> Antes: Capitão Matheus Pereira: 9,9 pontos, 14,9 com o 1,5×.
> Depois: Com a braçadeira, Matheus Pereira fez 9,9 e entregou 14,9.

> Antes: Entre 6 times de especialistas que acompanhamos, a mediana foi 69,19.
> Depois: O time do meio entre os 6 especialistas que acompanhamos fez 69,19.

> Antes: Fez mais que a projeção em 4 de 6 rodadas. Superou a mediana dos times de especialistas acompanhados em 4 de 6.
> Depois: Em 4 das 6 rodadas, o time fez mais do que o modelo esperava. Em 4 das 6, passou do time do meio dos especialistas que acompanhamos.

> Antes: Só contam rodadas em que o time foi registrado antes do fechamento do mercado.
> Depois: Só entra na conta rodada em que o time saiu antes de o mercado fechar.

Entressafra, com números do README do modelo:

> Goleiro fantasma: escalar um goleiro que não vai jogar para o titular de verdade entrar do banco. Os 9 cartoleiros que acompanhamos fizeram isso em 19% das rodadas. A gente testou nas temporadas passadas: vale 0,15 ponto por rodada. Quase nada.

> Encher o time de um clube só? A gente testou limitar a 3 e a 2 jogadores por clube. Nas 8 simulações o time fez menos pontos, até 9,2 a menos por rodada com o limite de 2.

> Os jogadores que pelo menos 5 dos 9 cartoleiros escalaram fizeram 6,7 pontos. Os que o modelo escolheu, 5,5. Essa o modelo perdeu.

O erro sai com o mesmo destaque que o acerto. É isso que sustenta a credibilidade.

## Nunca
- Promessa sem prova
- Urgência inventada
- Humor às custas de alguém
- Esconder rodada ruim ou escolher o recorte que favorece o modelo
- Nome de time ou autor dos especialistas
- `0` no lugar de dado ausente (é `–`)
