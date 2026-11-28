"""Quem somos: o modelo escala antes da bola rolar e mostra o resultado depois, acerte ou erre.

Texto em conteudo/apresentacao.yaml. Duas variantes: `entressafra` (carrossel, fixado no perfil à mão)
e `volta` (reel, antes da rodada 1 de 2027). Os pontos das rodadas 35 e 36 de 2026 vêm do diário
(fonte.diario), não do YAML: os valores escritos lá são trocados pelos do diário no cartão, no texto
alternativo e na legenda, e a geração falha se a rodada boa e a ruim mudarem de lado.
Não mostra o time do modelo: pode publicar com o mercado aberto. Sem --quando, sai na data da grade.
"""
import re

from .. import fonte
from ..formato import num
from . import conteudo
from .comum import legenda, numerar

SEM_RODADA = True
VARIANTES = ("entressafra", "volta")
TEMPORADA, RODADAS = 2026, ((35, "pos"), (36, "neg"))  # a rodada boa e a ruim, na ordem dos cartões
APAGADA = 1.0                 # segundos do gancho sem marca-texto
PASSO = 1.5                   # segundos de cada passo revelado na cena 2 do reel (o último fica o resto)


def _cartoes(yaml_cartoes):
    """Cartões do slide 4 com os números do diário e o mapa valor do YAML -> valor do diário."""
    if len(yaml_cartoes) != 2 * len(RODADAS):
        raise fonte.ErroFonte(f"apresentacao: esperava {2 * len(RODADAS)} cartões no slide 4")
    cartoes, troca = [], {}
    for i, (n, lado) in enumerate(RODADAS):
        fez, esperava = yaml_cartoes[2 * i], yaml_cartoes[2 * i + 1]
        if fez["etiqueta"] != f"Rodada {n}" or esperava["etiqueta"] != f"Rodada {n}":
            raise fonte.ErroFonte(f"apresentacao: os cartões do YAML não são da rodada {n}")
        d = fonte.diario(TEMPORADA, n)
        real, proj = d["resultado"]["pontos"], d["time"]["projecao"]
        if d["estado"] != "fechada" or real is None or proj is None:
            raise fonte.ErroFonte(f"apresentacao: rodada {n} de {TEMPORADA} sem pontos ou projeção no diário")
        saldo = real - proj
        if (saldo > 0) != (lado == "pos"):
            raise fonte.ErroFonte(f"apresentacao: no diário a rodada {n} ficou {'acima' if saldo > 0 else 'abaixo'} "
                                  "do esperado e o texto diz o contrário; volta ao copywriter")
        m = re.match(r"([\d.,]+) ", fez["linha"])
        if not m:
            raise fonte.ErroFonte(f"apresentacao: linha do cartão sem número: {fez['linha']!r}")
        troca.update({fez["valor"]: num(real), esperava["valor"]: num(proj), m.group(1): num(abs(saldo))})
        cartoes += [
            {**fez, "valor": num(real), "linha": f"{num(abs(saldo))} {'acima' if saldo > 0 else 'abaixo'} do esperado"},
            {**esperava, "valor": num(proj)},
        ]
    return cartoes, troca


def _trocar(texto, troca):
    if not texto:
        return texto
    padrao = re.compile("|".join(re.escape(k) for k in sorted(troca, key=len, reverse=True)))
    return padrao.sub(lambda m: troca[m.group()], texto)


def _carrossel(y, bloco, cartoes, troca):
    slides = []
    for i, s in enumerate(bloco["slides"], 1):
        campos = {**s["campos"], "cartoes": cartoes} if s["template"] == "cartoes.html" else s["campos"]
        ctx = conteudo.contexto(s["template"], campos, reel=False, onde=f"apresentacao, slide {i}", topo_dir=y["topo_dir"])
        slides.append((s["template"], ctx, _trocar(s["alt"], troca)))
    return {"slides": numerar(slides)}


def _reel(bloco, cartoes):
    cenas, capa = [], None
    roteiro = bloco["roteiro"]["cenas"]
    for c in roteiro:
        tpl, dur = c["template"], conteudo.segundos(c["tempo"])
        campos = {**c["campos"], "cartoes": cartoes} if tpl == "cartoes.html" else c["campos"]
        ctx = conteudo.contexto(tpl, campos, reel=True, onde=f"apresentacao volta, cena {c['n']}")
        if tpl == "capa_pergunta.html":
            cenas += conteudo.capa_reel(tpl, ctx, dur, APAGADA)
            capa = (tpl, ctx)
        elif tpl == "texto.html" and ctx["itens"]:
            k = len(ctx["itens"])
            tempos = [PASSO] * (k - 1) + [round(dur - PASSO * (k - 1), 2)]
            cenas += [(tpl, {**ctx, "revelados": i}, s, i == 1) for i, s in enumerate(tempos, 1)]
        else:
            cenas.append((tpl, ctx, dur, True))
    conteudo.conferir_duracao(cenas, roteiro, "apresentacao volta")
    return {"formato": "reel", "cenas": cenas, "capa": capa}


def montar(t, n, opcoes):
    variante = opcoes.get("variante") or "entressafra"
    if variante not in VARIANTES:
        raise fonte.ErroFonte(f"apresentacao: variante {variante!r}; use {' ou '.join(VARIANTES)}")
    y = conteudo.ler("apresentacao")
    car, volta = y["carrossel"], y["reel_volta"]
    bloco = car if variante == "entressafra" else volta
    nome = f"apresentacao {variante}"
    blocos = bloco["slides"] if variante == "entressafra" else bloco["roteiro"]["cenas"]
    conteudo.verificar(nome, bloco["legenda"], conteudo.publicado(blocos))

    yaml_cartoes = next(s for s in car["slides"] if s["template"] == "cartoes.html")["campos"]["cartoes"]
    cartoes, troca = _cartoes(yaml_cartoes)
    midia = _carrossel(y, car, cartoes, troca) if variante == "entressafra" else _reel(volta, cartoes)
    sufixo = "" if variante == "entressafra" else "-volta"
    return {
        "pauta": "apresentacao", "id": f"{conteudo.ENTRESSAFRA}-entressafra-apresentacao{sufixo}",
        "temporada": conteudo.ENTRESSAFRA, **midia, "legenda": conteudo.conferir_legenda(nome, legenda(_trocar(bloco["legenda"], troca))),
        "agendado_para": conteudo.horario(bloco["grade"], opcoes, nome), "expira_em": None,
        "origem": {"conteudo": "conteudo/apresentacao.yaml", "variante": variante,
                   "diario": [f"{TEMPORADA}-{r}" for r, _ in RODADAS]},
    }
