#!/usr/bin/env python3
"""Junta referências visuais da internet num painel numerado (skill /criativo).

Abre a busca em cada fonte no Chromium headless (Playwright do cache do npx), rola, baixa as
imagens grandes e monta painel-1.png, painel-2.png... (15 por página, numeradas) + referencias.md
com o número, a fonte e o link de cada uma. A referência é pra estudar: nunca entra na peça.

Uso:
  python3 scripts/referencias.py --pasta <dir> --busca "planner digital" [--busca-en "digital planner"]
         [--fontes behance,dribbble,pinterest,meta] [--url https://... ...] [--por-fonte 8]

Fontes: behance e dribbble (design, buscar em inglês), pinterest (estética, foto, moodboard),
meta (Biblioteca de Anúncios da Meta, anúncios ativos no Brasil). --url abre páginas soltas
(landing page de concorrente, portfólio). Imprime pouco: a contagem por fonte e os painéis.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36")
POR_PAINEL = 15

FONTES = {
    "behance": lambda pt, en: "https://www.behance.net/search/projects?search=" + urllib.parse.quote(en),
    "dribbble": lambda pt, en: "https://dribbble.com/search/" + urllib.parse.quote(en.replace(" ", "-")),
    "pinterest": lambda pt, en: "https://br.pinterest.com/search/pins/?q=" + urllib.parse.quote(pt),
    "meta": lambda pt, en: ("https://www.facebook.com/ads/library/?active_status=active&ad_type=all"
                            "&country=BR&media_type=all&search_type=keyword_unordered&q="
                            + urllib.parse.quote(pt)),
}
# Imagem que não é referência: avatar e peça da própria plataforma (o tamanho mínimo tira o resto).
LIXO = re.compile(r"avatar|profile_pic|/users?/|sprite|emoji|/rsrc\.php|static\.xx\.fbcdn", re.I)


def sair(msg: str) -> None:
    print(msg, file=sys.stderr)
    sys.exit(1)


def node_e_playwright() -> tuple[str, str]:
    nodes = sorted((Path.home() / ".nvm" / "versions" / "node").glob("v*/bin/node"),
                   key=lambda p: [int(x) for x in p.parts[-3][1:].split(".")])
    node = str(nodes[-1]) if nodes else shutil.which("node")
    cores = list((Path.home() / ".npm" / "_npx").glob("*/node_modules/playwright-core"))
    if not node or not cores:
        sair("não achei o node ou o playwright-core (ver _memoria/ferramentas.md, linha do Playwright)")
    versao = lambda p: [int(x) for x in json.loads((p / "package.json").read_text())["version"].split(".")[:3]]
    return node, str(max(cores, key=versao))


def rodar_navegador(jobs: list[dict], pasta: Path) -> None:
    node, core = node_e_playwright()
    arq = pasta / ".jobs.json"
    arq.write_text(json.dumps(jobs))
    r = subprocess.run([node, str(AQUI / "referencias.mjs"), str(arq), str(pasta)],
                       env={**os.environ, "PLAYWRIGHT_CORE": core}, capture_output=True, text=True)
    arq.unlink(missing_ok=True)
    if r.returncode != 0:
        sair("o navegador falhou: " + (r.stderr.strip().splitlines() or ["sem detalhe"])[-1])
    if r.stdout.strip():
        print(r.stdout.strip())


def ampliar(src: str) -> str:
    """Pede a versão maior quando a plataforma deixa (Pinterest e Behance servem miniatura)."""
    src = re.sub(r"(i\.pinimg\.com)/(?:\d+x|\d+x\d+)/", r"\1/736x/", src)
    src = re.sub(r"(behance\.net/projects)/(?:202|230|404)/", r"\1/808/", src)
    src = re.sub(r"(cdn\.dribbble\.com/.*[?&]resize=)\d+x\d+", r"\g<1>1600x1200", src)
    return src


def baixar(url: str, destino: Path, referer: str) -> Path | None:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": referer})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            tipo = r.headers.get("Content-Type", "")
            dados = r.read()
    except Exception:
        return None
    ext = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp",
           "image/gif": ".gif", "image/avif": ".avif"}.get(tipo.split(";")[0].strip())
    if not ext or len(dados) < 8000:
        return None
    arq = destino.with_suffix(ext)
    arq.write_bytes(dados)
    return arq


def coletar(pasta: Path, nomes: list[str], por_fonte: int) -> list[dict]:
    refs, vistos = [], set()
    dir_refs = pasta / "refs"
    dir_refs.mkdir(exist_ok=True)
    for nome in nomes:
        arq = pasta / f"{nome}.json"
        if not arq.exists():
            continue
        dado = json.loads(arq.read_text())
        pegou = 0
        for img in dado.get("imagens", []):
            if pegou >= por_fonte:
                break
            src = img["src"]
            chave = urllib.parse.urlsplit(src).path
            if chave in vistos or LIXO.search(src):
                continue
            vistos.add(chave)
            destino = dir_refs / f"{nome}-{pegou + 1:02d}"
            salvo = baixar(ampliar(src), destino, dado["url"]) or baixar(src, destino, dado["url"])
            if not salvo:
                continue
            pegou += 1
            refs.append({"fonte": nome, "arquivo": salvo, "pagina": img.get("link") or dado.get("final") or dado["url"],
                         "alt": img.get("alt") or ""})
        dado_erro = dado.get("erro")
        print(f"  {nome}: {pegou} baixadas" + (f" ({dado_erro})" if dado_erro else ""))
    return refs


def montar_paineis(pasta: Path, refs: list[dict], titulo: str) -> list[Path]:
    jobs, saidas = [], []
    for p in range(0, len(refs), POR_PAINEL):
        bloco = refs[p:p + POR_PAINEL]
        celulas = "".join(
            f'<figure><div class="n">{p + i + 1}</div><img src="{r["arquivo"].resolve().as_uri()}">'
            f'<figcaption>{html.escape(r["fonte"])}</figcaption></figure>'
            for i, r in enumerate(bloco))
        pagina = f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;background:#F6F5F2;font:600 15px/1.2 -apple-system,Helvetica,sans-serif;color:#0B0B0B;width:1600px}}
h1{{font-size:20px;margin:24px 28px 8px;font-weight:800}}
main{{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;padding:16px 28px 28px}}
figure{{margin:0;position:relative;background:#E4E2DC}}
img{{display:block;width:100%;height:380px;object-fit:contain;background:#E9E7E1}}
.n{{position:absolute;top:8px;left:8px;background:#0B0B0B;color:#fff;font-weight:800;font-size:20px;
padding:4px 10px;border-radius:6px}}
figcaption{{padding:6px 8px;color:#52514E;font-size:13px;text-transform:uppercase;letter-spacing:.12em}}
</style><h1>{html.escape(titulo)} · {p + 1}–{p + len(bloco)}</h1><main>{celulas}</main>"""
        n = p // POR_PAINEL + 1
        arq_html = pasta / f".painel-{n}.html"
        arq_html.write_text(pagina)
        png = pasta / f"painel-{n}.png"
        jobs.append({"nome": f"painel-{n}", "html": str(arq_html), "png": str(png)})
        saidas.append(png)
    if jobs:
        rodar_navegador(jobs, pasta)
        for j in jobs:
            Path(j["html"]).unlink(missing_ok=True)
    return saidas


def indice(pasta: Path, refs: list[dict], titulo: str) -> None:
    linhas = [f"# Referências · {titulo}", "",
              "> Pra estudar o que funciona. Nenhuma destas imagens entra na peça.", "",
              "| # | fonte | arquivo | onde está |", "|---|---|---|---|"]
    for i, r in enumerate(refs, 1):
        linhas.append(f"| {i} | {r['fonte']} | `refs/{r['arquivo'].name}` | {r['pagina']} |")
    (pasta / "referencias.md").write_text("\n".join(linhas) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pasta", required=True, help="onde guardar (ex.: <peça>/referencias)")
    ap.add_argument("--busca", help="termo em português (Pinterest, Meta)")
    ap.add_argument("--busca-en", help="termo em inglês (Behance, Dribbble); sem ele, usa --busca")
    ap.add_argument("--fontes", default="behance,pinterest,meta", help=",".join(FONTES))
    ap.add_argument("--url", action="append", default=[], help="página solta pra abrir (repete)")
    ap.add_argument("--por-fonte", type=int, default=8)
    ap.add_argument("--rolagens", type=int, default=4)
    a = ap.parse_args()

    if not a.busca and not a.url:
        sair("passe --busca ou --url")
    pasta = Path(a.pasta).expanduser().resolve()
    pasta.mkdir(parents=True, exist_ok=True)

    jobs = []
    if a.busca:
        en = a.busca_en or a.busca
        for f in [x.strip() for x in a.fontes.split(",") if x.strip()]:
            if f not in FONTES:
                sair(f"fonte desconhecida: {f} (tem: {', '.join(FONTES)})")
            jobs.append({"nome": f, "url": FONTES[f](a.busca, en), "rolagens": a.rolagens})
    for i, u in enumerate(a.url, 1):
        jobs.append({"nome": f"pagina{i}", "url": u, "rolagens": a.rolagens})

    print("abrindo:", ", ".join(j["nome"] for j in jobs))
    rodar_navegador(jobs, pasta)
    refs = coletar(pasta, [j["nome"] for j in jobs], a.por_fonte)
    if not refs:
        sair("nenhuma imagem baixada; olhe os prints *-tela.png pra ver o que a página mostrou")
    titulo = a.busca or "páginas"
    indice(pasta, refs, titulo)
    for png in montar_paineis(pasta, refs, titulo):
        print(png)


if __name__ == "__main__":
    main()
