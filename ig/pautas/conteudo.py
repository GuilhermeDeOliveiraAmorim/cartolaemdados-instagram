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


def contexto(tpl, campos, **extra):
    c = {**OPCIONAIS.get(tpl, {}), **campos, **extra}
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
