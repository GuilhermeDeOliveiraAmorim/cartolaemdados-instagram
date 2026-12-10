"""Fim do Cartola: aviso de que a Globo anunciou que o Cartola não volta em 2027, e que o diário fica.

Texto em conteudo/fim-do-cartola.yaml (carrossel de 4 slides e story com a caixa de pergunta). Sem número
do diário, sem time do modelo, sem escudo, foto ou marca: pode publicar com o mercado aberto. Sem --quando,
sai na data da grade do YAML. O adesivo de pergunta do story é posto à mão no app.
"""
from .. import fonte
from . import conteudo
from .comum import legenda, numerar

SEM_RODADA = True
NOME = "fim-do-cartola"


def _bloco(y, chave):
    if chave not in y:
        raise fonte.ErroFonte(f"conteudo/{NOME}.yaml sem o bloco {chave!r}")
    return y[chave]


def montar(t, n, opcoes):
    y = conteudo.ler(NOME)
    bloco = _bloco(y, "carrossel")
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


def montar_story(t, n, opcoes):
    """Story com a pergunta, um minuto depois do carrossel e só depois que ele estiver publicado."""
    from datetime import timedelta
    y = conteudo.ler(NOME)
    car, st = _bloco(y, "carrossel"), _bloco(y, "story_chamada")
    conteudo.verificar(f"story-{NOME}", st["campos"], st["alt"])
    ctx = conteudo.contexto("texto.html", st["campos"], reel=True, onde=f"story-{NOME}")
    return {
        "pauta": f"story-{NOME}", "id": f"{conteudo.ENTRESSAFRA}-story-{NOME}", "temporada": conteudo.ENTRESSAFRA,
        "formato": "story", "slides": [("texto.html", ctx, st["alt"])], "legenda": "",
        "depende_de_id": f"{conteudo.ENTRESSAFRA}-{NOME}",
        "agendado_para": conteudo.horario(car["grade"], opcoes, NOME) + timedelta(minutes=1), "expira_em": None,
        "origem": {"conteudo": f"conteudo/{NOME}.yaml"},
    }
