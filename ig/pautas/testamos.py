"""Série "Testamos e...": uma crença de cartoleiro posta à prova nas temporadas passadas.

Um episódio por post, carrossel ou reel conforme o bloco em conteudo/testamos.yaml (texto do
copywriter, fonte de cada número no README do cartola-dados). Arte e roteiro em conteudo/ESPEC-fase2.md.
Não mostra o time do modelo: pode publicar com o mercado aberto. Sem --quando, sai na data da grade
do episódio; episódio da reserva exige --quando.
"""
from .. import fonte
from . import conteudo
from .comum import legenda, numerar

SEM_RODADA = True
APAGADA = 1.2                         # segundos do gancho sem marca-texto
REVELA_INICIO, REVELA_PASSO, REVELA_FIM = 1.0, 1.2, 2.2  # barras do reel, linha a linha


def _episodio(y, opcoes):
    ids = [e["id"] for e in y["episodios"]]
    ep_id = opcoes.get("episodio")
    if not ep_id:
        raise fonte.ErroFonte("use --episodio: " + ", ".join(ids))
    ep = next((e for e in y["episodios"] if e["id"] == ep_id), None)
    if ep is None:
        raise fonte.ErroFonte(f"episódio desconhecido: {ep_id} (há {', '.join(ids)})")
    return ep


def _ctx(serie, tpl, campos, reel, onde):
    if tpl == "cta.html":
        padrao = {k: v for k, v in serie["cta_padrao"].items() if k != "template"}
        campos = {**padrao, **campos}
    return conteudo.contexto(tpl, campos, reel=reel, onde=onde, topo_dir=serie["topo_dir"])


def _cenas(serie, roteiro, nome):
    cenas, capa = [], None
    for c in roteiro["cenas"]:
        tpl, dur = c["template"], conteudo.segundos(c["tempo"])
        ctx = _ctx(serie, tpl, c["campos"], True, f"{nome}, cena {c['n']}")
        if tpl == "capa_pergunta.html":
            cenas += conteudo.capa_reel(tpl, ctx, dur, APAGADA)
            capa = (tpl, ctx)
        elif tpl == "barras.html":
            k = len(ctx["itens"])
            tempos = [REVELA_INICIO] + [REVELA_PASSO] * (k - 1) + [REVELA_FIM]
            if abs(sum(tempos) - dur) > 0.05:
                raise fonte.ErroFonte(f"{nome}: cena {c['n']} tem {dur} s, a revelação de {k} barras pede {sum(tempos):.1f} s")
            cenas += [(tpl, {**ctx, "revelados": i}, s, i == 0) for i, s in enumerate(tempos)]
        else:
            cenas.append((tpl, ctx, dur, True))
    if capa is None:
        raise fonte.ErroFonte(f"{nome}: reel sem cena de capa_pergunta.html")
    conteudo.conferir_duracao(cenas, roteiro["cenas"], nome)
    return cenas, capa


def montar(t, n, opcoes):
    y = conteudo.ler("testamos")
    serie, ep = y["serie"], _episodio(y, opcoes)
    nome = f"testamos {ep['id']}"
    reel = ep["formato"] == "reel"
    blocos = ep["roteiro"]["cenas"] if reel else ep["slides"]
    conteudo.verificar(nome, ep["legenda"], conteudo.publicado(blocos))
    if serie["legenda_convite"] not in ep["legenda"]:
        raise fonte.ErroFonte(f"{nome}: a legenda não tem o parágrafo fixo da série (serie.legenda_convite)")

    spec = {
        "pauta": "testamos", "id": f"{conteudo.ENTRESSAFRA}-entressafra-testamos-{ep['id']}",
        "temporada": conteudo.ENTRESSAFRA, "legenda": conteudo.conferir_legenda(nome, legenda(ep["legenda"])),
        "agendado_para": conteudo.horario(ep["grade"], opcoes, nome), "expira_em": None,
        "origem": {"conteudo": "conteudo/testamos.yaml", "episodio": ep["id"]},
    }
    if reel:
        cenas, capa = _cenas(serie, ep["roteiro"], nome)
        return {**spec, "formato": "reel", "cenas": cenas, "capa": capa}
    slides = numerar([(s["template"], _ctx(serie, s["template"], s["campos"], False, f"{nome}, slide {i}"), s["alt"])
                      for i, s in enumerate(ep["slides"], 1)])
    return {**spec, "slides": slides}
