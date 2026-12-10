"""Pós-rodada: quanto o time do modelo fez contra o que projetou, jogador a jogador."""
import statistics

from .. import config, fonte
from ..formato import num, sinal
from .comum import ctx, legenda, marcar_trocas, numerar, proximo

MAX_LINHAS = 7
DEFESA = ("GOL", "LAT", "ZAG", "TEC")
ORDEM = {"GOL": 0, "LAT": 1, "ZAG": 2, "MEI": 3, "ATA": 4, "TEC": 5}


def escala(valores, folga=0.06):
    lo, hi = min(0, *valores), max(0, *valores)
    pad = (hi - lo) * folga
    lo, hi = lo - pad, hi + pad
    return lambda v: round((v - lo) / (hi - lo) * 100, 2)


def sugeridos_pontos(d):
    return [s["pontos"] for s in d.get("sugeridos") or [] if s["objetivo"] == "pontos" and s["pontos"] is not None]


def dados(t, n, opcoes):
    """Os números do pós-rodada, os mesmos no carrossel, no story e no reel."""
    d = fonte.diario(t, n, opcoes.get("media_cartola"))
    if d["estado"] != "fechada":
        raise fonte.ErroFonte(f"rodada {n} ainda aberta; rode o /pos-rodada no cartola-dados antes")
    real, proj = d["resultado"]["pontos"], d["time"]["projecao"]
    tit = sorted([a for a in d["atletas"] if a["papel"] == "titular"], key=lambda a: ORDEM[a["posicao"]])
    jogaram = [a for a in tit if a["pontos"] is not None]
    cap = next(a for a in tit if a["capitao"])
    luxo = next((a for a in d["atletas"] if a["papel"] == "reserva_de_luxo"), None)

    comp = []
    if d["resultado"].get("media_cartola") is not None:
        comp.append({"texto": "Média dos times do Cartola", "valor": num(d["resultado"]["media_cartola"])})
    sp = sugeridos_pontos(d)
    if sp:
        comp.append({"texto": f"Mediana de {len(sp)} times de especialistas acompanhados", "valor": num(statistics.median(sp))})
        comp.append({"texto": "Times acompanhados que fizeram mais que o modelo", "valor": f"{sum(p > real for p in sp)} de {len(sp)}"})
    subs = d["resultado"].get("substituicoes")
    if subs is not None:
        comp.append({"texto": "Substituições automáticas do banco", "valor": str(subs)})

    marcas = marcar_trocas(d)
    # capitania herdada: o cartão e a legenda seguem o herdeiro, inclusive o Reserva de Luxo (com a marca LUXO e o 1,5× dele)
    herdeiro = next((a for a in d["atletas"] if marcas[a["atleta_id"]]["capitao"] and a["atleta_id"] != cap["atleta_id"]), None)
    troca_cap, cap_luxo = None, False
    if herdeiro:
        # PROVISÓRIA: frase da troca de capitão, à espera da revisão do copywriter
        troca_cap = f"{cap['apelido']} saiu e {herdeiro['apelido']} herdou a capitania"
        cap_luxo = herdeiro["papel"] == "reserva_de_luxo"
        cap = herdeiro
    por_id = {a["atleta_id"]: a for a in d["atletas"]}

    def item(a):
        m = marcas[a["atleta_id"]]
        return {"rotulo": a["posicao"], "clube": a["clube"], "nome": a["apelido"], "capitao": m["capitao"], "cap_vazado": m["cap_vazado"],
                "saiu": m["saiu"], "entrou": m["entrou"], "prev": a["proj"], "real": a["pontos"]}

    # quem entrou fica logo abaixo de quem saiu, na posição dele; mais de 7 linhas divide o time em dois slides
    itens = []
    for a in tit:
        itens.append(item(a))
        for t in fonte.trocas(d) or []:
            if t["saiu"] == a["atleta_id"]:
                itens.append(item(por_id[t["entrou"]]))
    if len(itens) > MAX_LINHAS:
        partes = [("defesa e técnico", [i for i in itens if i["rotulo"] in DEFESA]),
                  ("meio e ataque", [i for i in itens if i["rotulo"] not in DEFESA])]
        for nome, p in partes:
            if len(p) > MAX_LINHAS:
                raise fonte.ErroFonte(f"rodada {n}: {len(p)} linhas em {nome}; o slide comporta {MAX_LINHAS}")
    else:
        partes = [(None, itens)]
    x = escala([v for i in itens for v in (i["prev"], i["real"]) if v is not None])

    melhor = max(jogaram, key=lambda a: a["pontos"])
    pior = min(jogaram, key=lambda a: a["pontos"])
    cartoes = [
        {"etiqueta": "Melhor do time", "nome": melhor["apelido"], "linha": f"{melhor['posicao']} · {melhor['clube']} x {melhor['adversario']}",
         "valor": num(melhor["pontos"], 1), "sub": f"proj. {num(melhor['proj'], 1)}", "classe": "pos",
         "real": melhor["pontos"], "prev": melhor["proj"]},
        {"etiqueta": "Pior do time", "nome": pior["apelido"], "linha": f"{pior['posicao']} · {pior['clube']} x {pior['adversario']}",
         "valor": num(pior["pontos"], 1), "sub": f"proj. {num(pior['proj'], 1)}", "classe": "neg" if pior["pontos"] < 0 else "",
         "real": pior["pontos"], "prev": pior["proj"]},
        {"etiqueta": "Capitão (1,5×)", "nome": cap["apelido"], "luxo": cap_luxo,
         "linha": troca_cap or f"{cap['clube']} x {cap['adversario']} · fez {num(cap['pontos'], 1)}",
         "valor": num(cap["pontos"] * 1.5, 1) if cap["pontos"] is not None else "–", "sub": f"proj. {num(cap['proj'] * 1.5, 1)}",
         "classe": "neg" if (cap["pontos"] or 0) < 0 else "",
         "real": cap["pontos"] * 1.5 if cap["pontos"] is not None else None, "prev": cap["proj"] * 1.5},
    ]
    if luxo and not cap_luxo:  # o Luxo capitão já aparece no cartão do capitão
        cartoes.append({"etiqueta": "Reserva de Luxo", "nome": luxo["apelido"], "linha": f"{luxo['posicao']} · {luxo['clube']} x {luxo['adversario']}",
                        "valor": num(luxo["pontos"], 1), "sub": f"proj. {num(luxo['proj'], 1)}",
                        "real": luxo["pontos"], "prev": luxo["proj"]})

    return {"d": d, "real": real, "proj": proj, "saldo": real - proj, "comp": comp, "sp": sp, "itens": itens, "x": x,
            "cap": cap, "troca_cap": troca_cap, "cap_luxo": cap_luxo, "partes": partes, "melhor": melhor, "pior": pior, "cartoes": cartoes}


def frase_capitao(v):
    """Capitão na legenda, com a troca quando a capitania mudou (frase PROVISÓRIA, à espera do copywriter)."""
    cap = v["cap"]
    com = f"{num(cap['pontos'] * 1.5, 1)} com o 1,5×" if cap["pontos"] is not None else "– com o 1,5×"
    marca = " (Reserva de Luxo)" if v["cap_luxo"] else ""
    return f"Capitão {cap['apelido']}{marca}: {num(cap['pontos'], 1)} pontos, {com}." + (f" {v['troca_cap']}." if v["troca_cap"] else "")


def slides_halteres(v, d):
    """Um slide de halteres por parte do time (o time inteiro cabe em um só até 7 linhas)."""
    saida = []
    for nome, p in v["partes"]:
        nota = "pontos sem o 1,5× do capitão" + (f" · {nome}" if nome else "")
        saida.append(("halteres.html", ctx(d, chapeu="Jogador a jogador", titulo="Onde o modelo acertou e errou", itens=p, x=v["x"],
                                           nota_legenda=nota, rodape_texto=None),
                      "Gráfico de previsto contra real por titular" + (f" ({nome})" if nome else "") + ": " + "; ".join(
                          f"{i['nome']} previsto {num(i['prev'], 1)}, real {num(i['real'], 1) if i['real'] is not None else 'não jogou'}" for i in p) + "."))
    return saida


def montar(t, n, opcoes):
    v = dados(t, n, opcoes)
    d, real, proj, saldo, comp, sp = v["d"], v["real"], v["proj"], v["saldo"], v["comp"], v["sp"]
    itens, x, cartoes, cap, melhor, pior = v["itens"], v["x"], v["cartoes"], v["cap"], v["melhor"], v["pior"]
    slides = numerar([
        ("capa_resultado.html", ctx(d, real=real, projecao=proj, saldo=saldo, comparacoes=comp),
         f"Rodada {n}: o time do modelo fez {num(real)} pontos contra {num(proj)} projetados ({sinal(saldo)})."),
        *slides_halteres(v, d),
        ("cartoes.html", ctx(d, chapeu="Quem decidiu", titulo="Destaques da rodada", cartoes=cartoes),
         "Destaques: " + "; ".join(f"{c['etiqueta']} {c['nome']} {c['valor']}" for c in cartoes) + "."),
        ("cta.html", ctx(d, chapeu="Toda rodada", titulo="Acerte ou erre, a gente mostra",
                         texto="O time é escalado antes do fechamento do mercado e publicado depois. O resultado sai depois do jogo, sem apagar rodada ruim.",
                         itens=["Previsto × real de todas as rodadas no site.",
                                "Times de especialistas entram só agregados, sem nome.",
                                "Próxima escalação sai depois do fechamento do mercado."]),
         f"Chamada para o diário em {config.DOMINIO}."),
    ])
    texto = legenda(
        f"Rodada {n}: o time do modelo fez {num(real)} pontos. A projeção era {num(proj)} ({sinal(saldo)}).",
        f"Melhor: {melhor['apelido']} ({num(melhor['pontos'], 1)}). Pior: {pior['apelido']} ({num(pior['pontos'], 1)}). "
        + frase_capitao(v),
        (f"Entre {len(sp)} times de especialistas que acompanhamos, a mediana foi {num(statistics.median(sp))}." if sp else ""),
        f"Todas as rodadas, previsto × real, em {config.DOMINIO} (link na bio).",
        f"Quanto seu time fez? {config.HASHTAGS}",
    )
    return {
        "pauta": "previsto-real", "slides": slides, "legenda": texto,
        "agendado_para": opcoes.get("quando") or proximo(12),
        "expira_em": None,
        "origem": {"estado": d["estado"], "pontuado_em_utc": d["pontuado_em_utc"], "commit_modelo": d["modelo"]["commit"]},
    }
