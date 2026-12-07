"""Tokens do design system (templates/tokens.json) e o check contra o site.

A fonte dos tokens é o site (`design/tokens.json` do ../cartola, ver docs/design-system.md do cartola-hub, seção 7).
templates/tokens.json é uma cópia versionada, porque o CI de publicação não tem o clone do site.
O check roda em gerar.py, nunca no publicar.py: compara a cópia com `git show <ref>:design/tokens.json`
do clone do site, como a leitura de content/rodadas/ do origin/master (ig/fonte.py).

  python -m ig.tokens                          # confere contra origin/master
  TOKENS_REF=feat/tokens-placar python -m ig.tokens
"""
import json
import os
import subprocess
import sys

from . import config, fonte

ARQUIVO = config.TEMPLATES / "tokens.json"
NO_SITE = "design/tokens.json"
VERSAO = 1


class ErroTokens(fonte.ErroFonte):
    pass


def carregar():
    d = json.loads(ARQUIVO.read_text(encoding="utf-8"))
    if d.get("versao") != VERSAO:
        raise ErroTokens(f"templates/tokens.json é da versão {d.get('versao')}; o código lê a versão {VERSAO}")
    return d


def _lum(hex_):
    c = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def razao(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def precisa_contorno(fundo_clube, d):
    """Pílula com razão de luminância abaixo de 3:1 contra o cartão ou o fundo ganha contorno neutro (decisão de 07/12/2026)."""
    cor = d["cor"]["escuro"]
    return min(razao(fundo_clube, cor["cartao"]), razao(fundo_clube, cor["fundo"])) < 3


def css(d=None):
    """O :root do Instagram (tema escuro e escala do feed) e a cor de cada clube, nas variáveis `--{grupo}-{chave}`."""
    d = d or carregar()
    v = {}
    for k, x in d["cor"]["escuro"].items():
        v[f"--cor-{k}"] = x
    for grupo in ("fonte", "largura", "tracking"):
        for k, x in d[grupo].items():
            v[f"--{grupo}-{k}"] = x
    for k, x in d["tam"]["feed"].items():
        v[f"--tam-{k}"] = f"{x}px"
    for i, x in enumerate(d["esp"]["feed"], 1):
        v[f"--esp-{i}"] = f"{x}px"
    for grupo in ("raio", "fio"):
        for k, x in d[grupo]["feed"].items():
            v[f"--{grupo}-{k}"] = f"{x}px"
    for sigla, c in d["clubes"].items():
        v[f"--clube-{sigla.lower()}-fundo"] = c["fundo"]
        v[f"--clube-{sigla.lower()}-texto"] = c["texto"]
    raiz = ":root {\n" + "".join(f"  {k}: {x};\n" for k, x in v.items()) + "}\n"
    clubes = "".join(f'.pilula[data-clube="{s}"] {{ background: var(--clube-{s.lower()}-fundo); color: var(--clube-{s.lower()}-texto);'
                     + (" outline: var(--fio-linha) solid var(--cor-texto-2); outline-offset: calc(-1 * var(--fio-linha));" if precisa_contorno(c["fundo"], d) else "") + " }\n"
                     for s, c in d["clubes"].items())
    return raiz + clubes


def checar(ref=None):
    """Falha (ErroTokens) se a cópia diverge do JSON do site no ref. Sem clone do site, avisa e segue."""
    ref = ref or os.environ.get("TOKENS_REF") or "origin/master"
    if not (config.SITE / ".git").exists():
        print(f"  aviso: sem o clone do site em {config.SITE}; tokens não conferidos")
        return
    r = subprocess.run(["git", "-C", str(config.SITE), "show", f"{ref}:{NO_SITE}"], capture_output=True, text=True)
    if r.returncode != 0:
        raise ErroTokens(f"{NO_SITE} não existe em {ref} do site ({r.stderr.strip()}). Se o PR dos tokens do site ainda não "
                         "entrou em master, rode com TOKENS_REF=<branch do PR>")
    if json.loads(r.stdout) != json.loads(ARQUIVO.read_text(encoding="utf-8")):
        raise ErroTokens(f"templates/tokens.json diverge de {NO_SITE} em {ref} do site: copie a versão do site "
                         f"(git -C {config.SITE} show {ref}:{NO_SITE} > templates/tokens.json) e rode gerar.py de novo")


if __name__ == "__main__":
    try:
        checar()
    except ErroTokens as e:
        sys.exit(str(e))
    print("tokens conferidos")
