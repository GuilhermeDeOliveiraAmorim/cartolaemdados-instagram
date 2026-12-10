"""Caminhos e constantes. Tudo pode ser trocado por variável de ambiente."""
import os
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parent.parent
FILA = Path(os.environ.get("FILA", RAIZ / "fila"))  # FILA=/tmp/x gera sem tocar na fila versionada (teste de arte)
METRICAS = RAIZ / "metricas"
TEMPLATES = RAIZ / "templates"

CARTOLA_DADOS = Path(os.environ.get("CARTOLA_DADOS", RAIZ.parent / "cartola-dados"))
SITE = Path(os.environ.get("CARTOLA_SITE", RAIZ.parent / "cartola"))
CHROME = os.environ.get("CHROME", "google-chrome")
FFMPEG = os.environ.get("FFMPEG", "ffmpeg")

FUSO = ZoneInfo("America/Sao_Paulo")
DOMINIO = "cartolaemdados.com.br"
PERFIL = "@cartolaemdados"

# "unificado": login unificado da Meta (padrão desde out/2026). Token de sistema do portfólio
#   empresarial, API em graph.facebook.com.
# "instagram": API com login do Instagram (legado), token de usuário em graph.instagram.com.
# Sem IG_LOGIN, decide pelo token: os do login do Instagram começam com "IG", os da Meta com "EA".
IG_LOGIN = os.environ.get("IG_LOGIN") or ("instagram" if os.environ.get("IG_TOKEN", "").startswith("IG") else "unificado")
IG_HOST = "https://graph.facebook.com" if IG_LOGIN == "unificado" else "https://graph.instagram.com"
IG_VERSAO = os.environ.get("IG_VERSAO", "v27.0")
IG_USER_ID = os.environ.get("IG_USER_ID")  # opcional; sem ele, descobre pela API

LARGURA, ALTURA = 1080, 1350  # 4:5, o maior formato vertical do feed
ALTURA_VERTICAL = 1920        # 9:16, stories e reels
# Faixas de interface no 9:16 (topo: barra de progresso e perfil; base: legenda, resposta e botões).
# Suposição a verificar no aparelho: 240 no topo e 400 na base. Dentro delas, MARGEM_VERTICAL de respiro em cima
# e embaixo, então o conteúdo fica entre y 288 e 1472 (1184 px), que também cabe no recorte 3:4 (y 240 a 1680)
# da grade do perfil. As laterais são as do feed (108): a margem já cobre a coluna de botões do reel (cerca de
# 100 px, a verificar), então o reel não desloca mais a peça.
FAIXA_TOPO, FAIXA_BASE = 240, 400
MARGEM_VERTICAL = 48
# Margens do feed (design-system.md, seção 2.5): topo 96, laterais 108, base 88.
MARGEM_FEED = (96, 108, 88)
FPS = 30

HASHTAGS = "#CartolaFC #Cartola #Brasileirao #FantasyFootball #DataScience"
