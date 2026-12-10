"""Arquivo: guia de onde está cada coisa no diário do modelo, no site (carrossel de 5 slides).

Texto em conteudo/arquivo.yaml. Sem número do diário, sem time do modelo, sem escudo, foto ou marca: pode
publicar com o mercado aberto. Sem --quando, sai na data da grade do YAML. O post vai fixado no perfil
(`fixar_no_perfil`), no lugar da `apresentacao`: o passo é manual no app, a API não fixa.
"""
from .. import fonte
from . import conteudo
from .comum import legenda, numerar

SEM_RODADA = True
NOME = "arquivo"


def montar(t, n, opcoes):
    y = conteudo.ler(NOME)
    if "carrossel" not in y:
        raise fonte.ErroFonte(f"conteudo/{NOME}.yaml sem o bloco 'carrossel'")
    bloco = y["carrossel"]
    conteudo.verificar(NOME, bloco["legenda"], conteudo.publicado(bloco["slides"]))
    slides = []
    for i, s in enumerate(bloco["slides"], 1):
        ctx = conteudo.contexto(s["template"], s["campos"], reel=False, onde=f"{NOME}, slide {i}")
        slides.append((s["template"], ctx, s["alt"]))
    return {
        "pauta": NOME, "id": f"{conteudo.ENTRESSAFRA}-{NOME}", "temporada": conteudo.ENTRESSAFRA,
        "slides": numerar(slides),
        "legenda": conteudo.conferir_legenda(NOME, legenda(bloco["legenda"])),
        "agendado_para": conteudo.horario(bloco["grade"], opcoes, NOME), "expira_em": None,
        "origem": {"conteudo": f"conteudo/{NOME}.yaml"},
    }
