"""Pautas sem rodada (entressafra): texto aprovado em conteudo/<pauta>.yaml.

O YAML é a fonte do texto; o código só monta os slides e as cenas. Campo com "A VERIFICAR"
derruba a geração. O pyyaml só é importado aqui dentro: o publicar.py do Actions não precisa dele.
"""
import re
from datetime import datetime

from .. import config, fonte
from .comum import agora
from .previsto_real import escala

# Entressafra 2026/2027: prefixo do id na fila, sem colidir com <temporada>-<rodada>-<pauta>.
ENTRESSAFRA = 2026
PENDENTE = "A VERIFICAR"

# Variáveis opcionais de cada template: com o StrictUndefined, ausente precisa existir como vazio.
OPCIONAIS = {
    "capa_pergunta.html": {"marca": None, "selo": None},
    "texto.html": {"texto": None, "itens": [], "nota": None},
    "barras.html": {"selo": None, "nota": None},
    "cta.html": {"itens": []},
}


def ler(nome):
    import yaml
    caminho = config.RAIZ / "conteudo" / f"{nome}.yaml"
    if not caminho.exists():
        raise fonte.ErroFonte(f"sem {caminho.relative_to(config.RAIZ)}")
    return yaml.safe_load(caminho.read_text(encoding="utf-8"))


def _textos(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from _textos(x)
    elif isinstance(v, list):
        for x in v:
            yield from _textos(x)


def verificar(nome, *publicado):
    """Falha se algum campo que vai ao post ainda tem "A VERIFICAR"."""
    if any(PENDENTE in s for s in _textos(list(publicado))):
        raise fonte.ErroFonte(f"{nome}: há campo com \"{PENDENTE}\" no YAML; confirme o número antes de gerar")


def publicado(blocos):
    """O que vai ao post de cada slide ou cena: campos e texto alternativo."""
    return [{"campos": b.get("campos"), "alt": b.get("alt")} for b in blocos]


def horario(grade, opcoes, nome):
    """--quando, ou a data e hora da grade do YAML (que segue o calendario.md do hub)."""
    if opcoes.get("quando"):
        return opcoes["quando"]
    m = re.search(r"(\d{2})/(\d{2})/(\d{4}),? (\d{2}):(\d{2})", grade or "")
    if not m:
        raise fonte.ErroFonte(f"{nome}: a grade não tem data e hora ({grade!r}); use --quando")
    d, mes, a, h, mi = map(int, m.groups())
    quando = datetime(a, mes, d, h, mi, tzinfo=config.FUSO)
    if quando <= agora():
        raise fonte.ErroFonte(f"{nome}: a data da grade ({quando:%d/%m/%Y %H:%M}) já passou; use --quando")
    return quando


def _intervalo(tempo):
    m = re.fullmatch(r"\s*([\d,]+) a ([\d,]+)\s*", tempo)
    if not m:
        raise fonte.ErroFonte(f"tempo de cena ilegível: {tempo!r}")
    return tuple(float(x.replace(",", ".")) for x in m.groups())


def segundos(tempo):
    """Duração de "3,0 a 6,5" (campo tempo do roteiro)."""
    ini, fim = _intervalo(tempo)
    return round(fim - ini, 2)


# Limites de caracteres da seção 4 do conteudo/ESPEC-fase2.md, (feed, reel). Passou, volta ao copywriter.
# A guarda do render (estouro medido no Chrome) vale além destes.
# Placar (07/12/2026): título em duas vozes a 92 px comporta cerca de 18 caracteres por voz em 1 linha (medido na Archivo
# 75%: 46 px por caractere em caixa alta); voz com mais de 16 cai para 72 px (h1.longo), cerca de 23 por linha. Os valores
# abaixo ainda passam com os textos aprovados; para o título caber em 2 linhas a 92 px, cada voz teria de ter até 18.
LIMITES = {
    "capa_pergunta.html": {"pergunta": (72, 55), "selo.etiqueta": (40, 40), "selo.texto": (38, 38)},
    "texto.html": {"titulo": (44, 40), "texto": (220, 180), "texto com lista": (110, 60), "nota": (85, 75)},
    "barras.html": {"titulo": (44, 40), "titulo com 4 linhas": (24, 20), "selo": (32, 32), "rotulo": (24, 24),
                    "sub": (34, 32), "texto": (6, 6), "nota": (85, 75), "nota com 4 linhas": (85, 68)},
    "cartoes.html": {"titulo": (24, 21), "nome": (18, 18), "linha": (30, 26), "valor": (7, 7)},
    "cta.html": {"titulo": (40, 40), "texto": (120, 110)},
}
CHAPEU = 30
LEGENDA, HASHTAGS = 2200, 30


def _medir(tpl, c, reel):
    """[(campo, texto, limite)] de um slide, com as regras de combinação da seção 4."""
    lim = LIMITES.get(tpl, {})
    k = 1 if reel else 0
    campos = [("chapeu", c.get("chapeu"), CHAPEU)]
    if tpl == "capa_pergunta.html":
        pergunta = c["titulo"] + (" " + c["marca"] if c.get("marca") else "")
        campos.append(("titulo + marca", pergunta, lim["pergunta"][k]))
        if c.get("selo"):
            campos += [("selo.etiqueta", c["selo"]["etiqueta"], lim["selo.etiqueta"][k]),
                       ("selo.texto", c["selo"]["texto"], lim["selo.texto"][k])]
    elif tpl == "texto.html":
        itens = c.get("itens") or []
        if itens and not reel:
            # Com lista no feed: título de 1 linha; 4 itens de até 80 sem nota, ou 3 de até 120 (90 com nota).
            if len(itens) > 4 or (len(itens) == 4 and c.get("nota")):
                raise fonte.ErroFonte(f"texto.html com {len(itens)} itens{' e nota' if c.get('nota') else ''}; "
                                      "no feed cabem 4 sem nota ou 3")
            teto = 80 if len(itens) == 4 else 90 if c.get("nota") else 120
            campos.append(("titulo (com lista)", c["titulo"], 24))
        elif itens:
            if len(itens) > 3:
                raise fonte.ErroFonte(f"texto.html com {len(itens)} itens; no reel cabem 3")
            teto = 90
        campos.append(("titulo", c["titulo"], lim["titulo"][k]))
        campos.append(("texto", c.get("texto"), lim["texto com lista" if itens else "texto"][k]))
        campos += [(f"item {i}", x, teto) for i, x in enumerate(itens, 1)]
        campos.append(("nota", c.get("nota"), lim["nota"][k]))
    elif tpl == "barras.html":
        n = len(c["itens"])
        if n > 4:
            raise fonte.ErroFonte(f"barras.html com {n} linhas; o limite é 4")
        quatro = " com 4 linhas" if n == 4 else ""
        campos += [("titulo", c["titulo"], lim["titulo" + quatro][k]), ("selo", c.get("selo"), lim["selo"][k]),
                   ("nota", c.get("nota"), lim["nota" + quatro][k])]
        for i, a in enumerate(c["itens"], 1):
            campos += [(f"linha {i}, {f}", a.get(f), lim[f][k]) for f in ("rotulo", "sub", "texto")]
    elif tpl == "cartoes.html":
        campos.append(("titulo", c["titulo"], lim["titulo"][k]))
        for i, a in enumerate(c["cartoes"], 1):
            campos += [(f"cartão {i}, {f}", a.get(f), lim[f][k]) for f in ("nome", "linha", "valor")]
    elif tpl == "cta.html":
        campos += [("titulo", c["titulo"], lim["titulo"][k]), ("texto", c.get("texto"), lim["texto"][k])]
    return campos


def conferir_limites(onde, tpl, c, reel):
    """Falha se algum campo do slide passa do limite de caracteres do ESPEC (seção 4)."""
    try:
        campos = _medir(tpl, c, reel)
    except fonte.ErroFonte as e:
        raise fonte.ErroFonte(f"{onde}: {e} (ESPEC-fase2.md, seção 4)") from None
    for campo, texto, teto in campos:
        if texto and len(texto) > teto:
            raise fonte.ErroFonte(f"{onde} ({tpl}): {campo} com {len(texto)} caracteres, limite {teto} no "
                                  f"{'reel' if reel else 'feed'} (ESPEC-fase2.md, seção 4); volta ao copywriter")


def conferir_legenda(nome, texto):
    if len(texto) > LEGENDA:
        raise fonte.ErroFonte(f"{nome}: legenda com {len(texto)} caracteres, limite {LEGENDA}")
    n = len(re.findall(r"(?<!\w)#\w", texto))
    if n > HASHTAGS:
        raise fonte.ErroFonte(f"{nome}: legenda com {n} hashtags, limite {HASHTAGS}")
    return texto


def contexto(tpl, campos, *, reel=None, onde=None, **extra):
    """Contexto do template. Com `onde` (nome da pauta e do slide), confere os limites do ESPEC."""
    c = {**OPCIONAIS.get(tpl, {}), **campos, **extra}
    if onde is not None:
        conferir_limites(onde, tpl, c, bool(reel))
    if tpl == "barras.html":
        c["x"] = escala([i["valor"] for i in c["itens"]])
    return c


def capa_reel(tpl, c, total, apagada):
    """Gancho em dois quadros: a pergunta sem marca-texto e, em corte seco, com ele."""
    return [(tpl, {**c, "marca_apagada": True}, apagada, False), (tpl, c, round(total - apagada, 2), False)]


def conferir_duracao(cenas, roteiro, nome):
    """O vídeo montado tem a duração do roteiro (do 0 ao fim da última cena)."""
    esperado = _intervalo(roteiro[-1]["tempo"])[1]
    total = sum(s for _, _, s, _ in cenas)
    if abs(total - esperado) > 0.05:
        raise fonte.ErroFonte(f"{nome}: cenas somam {total:.1f} s, o roteiro diz {esperado:.1f} s")
