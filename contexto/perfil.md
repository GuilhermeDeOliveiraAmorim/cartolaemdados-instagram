# Contexto do perfil

O que está marcado com **a preencher** o agente não pode deduzir do repo. Enquanto estiver vazio, ele assume e declara a suposição.

## Negócio
- O que vende: nada por enquanto. O @cartolaemdados é a vitrine do diário do modelo em cartolaemdados.com.br: o time sai antes da bola rolar e o resultado depois, acerte ou erre.
- Ticket: não se aplica
- Como a venda acontece hoje: não há venda. A conversão é a visita ao site (link na bio). **a preencher** se houver plano de monetização.

## Público
- Quem é a pessoa: quem joga Cartola FC e quer escalar com critério, não com palpite. **a preencher** com mais detalhe (nível de engajamento, idade, liga).
- O que ela quer mudar na vida dela: pontuar mais e decidir a escalação com menos achismo. **a preencher** se for outra coisa.
- Onde ela já está, além do Instagram: **a preencher**

## Posicionamento em uma frase
Para quem joga Cartola, é o perfil que mostra o time de um modelo estatístico diferente das dicas de especialista porque publica a escalação antes da rodada e o resultado depois, inclusive quando erra.

(Rascunho deduzido do conceito no `README.md`. Revise.)

## Objetivo do ciclo atual
Definido em 2026-11-26 (Fase 2 do `cartola-hub`, `../cartola-hub/docs/fase2-pautas.md`):
- Métrica principal: seguidores (`metricas/conta.csv`). Apoio: `seguiu` por post e alcance médio por pauta.
- Meta: 100 seguidores. É o piso a partir do qual a API devolve as métricas de conta que hoje vêm vazias. Aposta declarada, sem histórico que a sustente.
- Prazo: 31/03/2027 (o Cartola não volta em 2027, anúncio da Globo de 09/12/2026; a rodada 1 deixou de existir). Revisão em 31/01/2027: se a curva não andar, rever pauta e formato antes da meta.
- Grade da entressafra: `../cartola-hub/docs/calendario.md`.

## Histórico
Dados em `metricas/`. Retrato de 2026-11-25:
- Conta com 8 seguidores, alcance de 6 em 7 dias, 1 clique no link.
- 4 posts com métrica (rodadas 34 e 35, pautas `previsto-real` e `temporada`), alcance de 3 a 6 por post, nenhum salvo ou compartilhamento. Amostra pequena demais para concluir qualquer coisa.
- O que já funcionou: **a preencher**
- O que já falhou: **a preencher**
- O que nunca foi testado: Reels, horário de publicação, pautas pré (`time-modelo` e `raio-x`) com métrica, hook diferente na capa.

## Restrições
- Tempo de produção disponível por semana: **a preencher**. Hoje tudo é gerado por código a cada rodada; peça manual é exceção.
- Quem grava, quem edita: ninguém grava. Os carrosséis saem de `gerar.py` e são aprovados no merge do PR.
- O que a marca não faz, em nenhuma hipótese:
  - publicar o time do modelo com o mercado aberto (post sem o time pode)
  - mostrar time ou autor de especialista (só agregado)
  - usar escudo ou foto da Globo
  - mostrar `0` no lugar de dado ausente
  - publicar número que não saia dos dados da rodada
