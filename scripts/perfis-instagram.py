#!/usr/bin/env python3
"""Estuda os perfis do Instagram que ele escolheu como referência (/branding REFERÊNCIAS, /criativo).

Entra em cada perfil numa sessão própria do Instagram (navegador separado, guardado em
~/.local/share/instagram-referencias, fora do workspace e do iCloud), puxa os últimos posts com
legenda, data, curtidas e comentários, baixa as imagens e monta, por perfil:
  painel-<perfil>.png      a grade numerada (tipo, data, interações; ★ nos que mais renderam)
  destaques-<perfil>.png   os 3 carrosséis que mais renderam, slide a slide
  <perfil>/dados.md        ritmo, mix de formato, o que rende, e a tabela dos posts
e o perfis.md com a comparação entre eles. A referência é pra estudar: nunca entra na peça.

Uso:
  python3 scripts/perfis-instagram.py --entrar        # uma vez: abre a janela e ele entra na conta
  python3 scripts/perfis-instagram.py --checar        # a sessão ainda vale?
  python3 scripts/perfis-instagram.py --lista identidade/perfis-referencia.md --pasta <dir> [--posts 24]
  python3 scripts/perfis-instagram.py --perfis fulano,@ciclano --pasta <dir>
  python3 scripts/perfis-instagram.py --post <código do post ou reel> --pasta <dir>   # escreve <dir>/post.json

Sem sessão ainda funciona, mas só com os posts que o perfil mostra de cara (uns 12) e o Instagram
limita mais rápido. Imprime pouco: uma linha por perfil e os painéis.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import plistlib
import re
import statistics
import subprocess
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

from referencias import baixar, node_e_playwright, rodar_navegador, sair

AQUI = Path(__file__).resolve().parent
SESSAO = Path.home() / ".local" / "share" / "instagram-referencias" / "navegador"
CHROME = Path("/Applications/Google Chrome.app/Contents/Info.plist")
MAX_POSTS = 48
COLUNAS = 6
CARROSSEIS_EM_DESTAQUE = 3
NOME_OK = re.compile(r"^[A-Za-z0-9._]{1,30}$")


def navegador() -> dict:
    """O Chrome do Mac quando existe (com o user agent dele, sem o 'Headless'); senão, o Chromium."""
    try:
        versao = plistlib.loads(CHROME.read_bytes())["CFBundleShortVersionString"].split(".")[0]
    except Exception:
        return {"canal": None, "ua": None}
    ua = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
          f"(KHTML, like Gecko) Chrome/{versao}.0.0.0 Safari/537.36")
    return {"canal": "chrome", "ua": ua}


def rodar(args: dict, pasta: Path) -> None:
    node, core = node_e_playwright()
    arq = pasta / ".perfis.json"
    arq.write_text(json.dumps({**args, **navegador(), "sessao": str(SESSAO)}))
    r = subprocess.run([node, str(AQUI / "perfis-instagram.mjs"), str(arq)],
                       env={**os.environ, "PLAYWRIGHT_CORE": core}, capture_output=True, text=True)
    arq.unlink(missing_ok=True)
    if r.stdout.strip():
        print(r.stdout.strip())
    if r.returncode != 0:
        if not r.stderr.strip():
            sys.exit(1)
        sair("o navegador falhou: " + r.stderr.strip().splitlines()[-1])


def ler_lista(arquivo: Path) -> list[str]:
    """Os @ da primeira coluna das tabelas da lista (linhas que começam com '| @')."""
    if not arquivo.exists():
        sair(f"não achei a lista: {arquivo}")
    return [m.group(1) for m in re.finditer(r"^\|\s*@([A-Za-z0-9._]+)", arquivo.read_text(), re.M)]


# ---------- números ----------

def interacoes(p: dict) -> int | None:
    if p["curtidas"] is None and p["comentarios"] is None:
        return None
    return (p["curtidas"] or 0) + (p["comentarios"] or 0)


def curto(n: float | int | None) -> str:
    if n is None:
        return "—"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f} mi".replace(".", ",")
    if n >= 10_000:
        return f"{n / 1000:.0f} mil"
    if n >= 1000:
        return f"{n / 1000:.1f} mil".replace(".", ",")
    return f"{n:.0f}"


def proporcao(p: dict) -> str:
    if not p["largura"] or not p["altura"]:
        return "?"
    r = p["largura"] / p["altura"]
    for nome, alvo in (("1:1", 1.0), ("4:5", 0.8), ("3:4", 0.75), ("9:16", 0.5625), ("16:9", 1.778)):
        if abs(r - alvo) < 0.03:
            return nome
    return f"{r:.2f}"


def analisar(posts: list[dict]) -> dict:
    """Marca os destaques (o quinto de cima em interações, no mínimo 3) e resume o perfil."""
    com_nota = sorted((p for p in posts if interacoes(p) is not None), key=interacoes, reverse=True)
    corte = max(3, round(len(com_nota) * 0.2)) if com_nota else 0
    for p in com_nota[:corte]:
        p["destaque"] = True

    datas = sorted(p["data"] for p in posts if not p["fixado"] and p["data"])
    semanas = (datas[-1] - datas[0]) / 604800 if len(datas) > 1 else 0
    tipos = Counter(p["tipo"] for p in posts)
    rende = {}
    for t in tipos:
        valores = [interacoes(p) for p in posts if p["tipo"] == t and interacoes(p) is not None]
        if valores:
            rende[t] = statistics.median(valores)
    todas = [interacoes(p) for p in posts if interacoes(p) is not None]
    return {
        "de": datas[0] if datas else None,
        "ate": datas[-1] if datas else None,
        "por_semana": (len(datas) - 1) / semanas if semanas else None,
        "tipos": tipos,
        "rende": dict(sorted(rende.items(), key=lambda kv: kv[1], reverse=True)),
        "mediana": statistics.median(todas) if todas else None,
        "proporcoes": Counter(proporcao(p) for p in posts if p["tipo"] in ("foto", "carrossel")),
        "legenda": statistics.median([len(p["legenda"]) for p in posts]) if posts else 0,
        "hashtags": statistics.median([len(re.findall(r"#\w+", p["legenda"])) for p in posts]) if posts else 0,
    }


def dia(ts: int | None, fmt: str = "%d/%m/%Y") -> str:
    return datetime.fromtimestamp(ts).strftime(fmt) if ts else "—"


def gancho(legenda: str) -> str:
    linha = next((l.strip() for l in legenda.splitlines() if l.strip()), "")
    linha = linha.replace("|", "/")
    return linha[:110] + ("…" if len(linha) > 110 else "")


def pct(tipos: Counter, total: int) -> str:
    return " · ".join(f"{t} {round(100 * n / total)}%" for t, n in tipos.most_common()) if total else "—"


# ---------- imagens ----------

def baixar_imagens(dir_perfil: Path, posts: list[dict]) -> None:
    (dir_perfil / "posts").mkdir(exist_ok=True)
    for i, p in enumerate(posts, 1):
        p["arquivo"] = None
        if p["imagens"]:
            salvo = baixar(p["imagens"][0], dir_perfil / "posts" / f"{i:02d}", "https://www.instagram.com/")
            p["arquivo"] = str(salvo) if salvo else None
    carrosseis = [p for p in posts if p["tipo"] == "carrossel" and interacoes(p) is not None]
    carrosseis = sorted(carrosseis, key=interacoes, reverse=True)[:CARROSSEIS_EM_DESTAQUE]
    if carrosseis:
        (dir_perfil / "slides").mkdir(exist_ok=True)
    for p in carrosseis:
        n = posts.index(p) + 1
        p["slides"] = [str(s) for j, url in enumerate(p["imagens"], 1)
                       if (s := baixar(url, dir_perfil / "slides" / f"{n:02d}-{j:02d}", "https://www.instagram.com/"))]


# ---------- painéis ----------

ESTILO = """body{margin:0;background:#F6F5F2;font:600 14px/1.25 -apple-system,Helvetica,sans-serif;color:#0B0B0B;width:1600px}
header{padding:22px 24px 6px}h1{font-size:22px;margin:0 0 4px;font-weight:800}
p{margin:0;color:#52514E;font-size:14px;font-weight:500}
img{display:block;width:100%;object-fit:cover;background:#E4E2DC}
.n{position:absolute;top:6px;left:6px;background:#0B0B0B;color:#fff;font-weight:800;font-size:17px;padding:3px 8px;border-radius:5px}
.s{position:absolute;top:6px;right:6px;background:#2F5BFF;color:#fff;font-weight:800;font-size:15px;padding:3px 8px;border-radius:5px}
figure{margin:0;position:relative}figure.d img{outline:4px solid #2F5BFF;outline-offset:-4px}
figcaption{padding:5px 2px 0;color:#52514E;font-size:12px;text-transform:uppercase;letter-spacing:.06em}"""


def uri(caminho: str | None) -> str:
    return Path(caminho).resolve().as_uri() if caminho else ""


def painel_grade(perfil: dict, posts: list[dict], resumo: dict) -> str:
    celulas = []
    for i, p in enumerate(posts, 1):
        marca = '<div class="s">★</div>' if p.get("destaque") else ""
        partes = [p["tipo"], dia(p["data"], "%d/%m") if p["data"] else None, "fixado" if p["fixado"] else None,
                  curto(interacoes(p)) if interacoes(p) is not None else None,
                  f"{curto(p['plays'])} plays" if p["tipo"] == "reel" and p["plays"] else None]
        celulas.append(
            f'<figure class="{"d" if p.get("destaque") else ""}"><div class="n">{i}</div>{marca}'
            f'<img src="{uri(p.get("arquivo"))}" style="height:310px">'
            f'<figcaption>{" · ".join(x for x in partes if x)}</figcaption></figure>')
    rende = " · ".join(f"{t} {curto(v)}" for t, v in resumo["rende"].items()) or "—"
    por_semana = f"{resumo['por_semana']:.1f}".replace(".", ",") if resumo["por_semana"] else "—"
    return (f'<!doctype html><meta charset="utf-8"><style>{ESTILO}'
            f'main{{display:grid;grid-template-columns:repeat({COLUNAS},1fr);gap:12px 12px;padding:14px 24px 24px}}</style>'
            f'<header><h1>@{html.escape(perfil["usuario"])} · {curto(perfil["seguidores"])} seguidores · '
            f'{por_semana} posts por semana</h1><p>{pct(resumo["tipos"], len(posts))} · mediana de interações por '
            f'formato: {rende} · ★ = os que mais renderam (curtidas + comentários)</p></header>'
            f'<main>{"".join(celulas)}</main>')


def painel_destaques(perfil: dict, posts: list[dict]) -> str | None:
    linhas = []
    for i, p in enumerate(posts, 1):
        if not p.get("slides"):
            continue
        fotos = "".join(f'<figure><div class="n">{j}</div><img src="{uri(s)}" style="height:185px"></figure>'
                        for j, s in enumerate(p["slides"], 1))
        linhas.append(f'<section><p><b>#{i}</b> · carrossel de {len(p["imagens"])} · {dia(p["data"], "%d/%m")} · '
                      f'{curto(interacoes(p))} interações · “{html.escape(gancho(p["legenda"]))}”</p>'
                      f'<div class="fila">{fotos}</div></section>')
    if not linhas:
        return None
    return (f'<!doctype html><meta charset="utf-8"><style>{ESTILO}'
            'section{padding:10px 24px 8px}.fila{display:grid;grid-template-columns:repeat(10,1fr);gap:8px;margin-top:8px}'
            f'</style><header><h1>@{html.escape(perfil["usuario"])} · os carrosséis que mais renderam, slide a slide</h1></header>'
            f'{"".join(linhas)}<div style="height:16px"></div>')


# ---------- textos ----------

def dados_md(perfil: dict, posts: list[dict], resumo: dict, aviso: str | None) -> str:
    rende = " · ".join(f"{t} {curto(v)}" for t, v in resumo["rende"].items()) or "—"
    taxa = (f"{100 * resumo['mediana'] / perfil['seguidores']:.1f}%".replace(".", ",")
            if resumo["mediana"] and perfil["seguidores"] else "—")
    por_semana = f"{resumo['por_semana']:.1f}".replace(".", ",") if resumo["por_semana"] else "—"
    prop = " · ".join(f"{k} em {v}" for k, v in resumo["proporcoes"].most_common()) or "—"
    bio = perfil["bio"].replace("\n", " / ")
    linhas = [
        f"# @{perfil['usuario']} · {perfil['nome']}", "",
        f"> Coletado em {datetime.now():%d/%m/%Y}: {len(posts)} posts, de {dia(resumo['de'])} a {dia(resumo['ate'])}."
        " É estudo: nenhuma imagem daqui entra na peça. Os números são do perfil dele, não viram meta nem promessa.",
        *([f"> Aviso: {aviso}"] if aviso else []), "",
        f"- **Bio:** {bio or '—'}" + (f" · link: {perfil['link']}" if perfil["link"] else ""),
        f"- **Tamanho:** {curto(perfil['seguidores'])} seguidores · {curto(perfil['total_posts'])} posts no perfil"
        + (f" · {perfil['categoria']}" if perfil["categoria"] else ""),
        f"- **Ritmo:** {por_semana} posts por semana · o mais novo em {dia(resumo['ate'])}",
        f"- **Formatos:** {pct(resumo['tipos'], len(posts))}",
        f"- **Proporção no feed (foto e carrossel):** {prop}",
        f"- **O que rende** (mediana de curtidas + comentários por formato): {rende}",
        f"- **Taxa** (mediana ÷ seguidores): {taxa}",
        f"- **Legenda:** mediana de {resumo['legenda']:.0f} caracteres · {resumo['hashtags']:.0f} hashtags",
        "- **★** = o quinto de cima em interações (no mínimo 3). Painéis: "
        f"`painel-{perfil['usuario']}.png`, `destaques-{perfil['usuario']}.png` (os 3 carrosséis que mais renderam, slide a slide), `tela.png`", "",
        "| # | data | tipo | curt. | coment. | plays | ★ | começo da legenda | link |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for i, p in enumerate(posts, 1):
        tipo = p["tipo"] + (f" {len(p['imagens'])}" if p["tipo"] == "carrossel" else "") + (" (fixado)" if p["fixado"] else "")
        linhas.append(f"| {i} | {dia(p['data'], '%d/%m/%y')} | {tipo} | {curto(p['curtidas'])} | {curto(p['comentarios'])} "
                      f"| {curto(p['plays'])} | {'★' if p.get('destaque') else ''} | {gancho(p['legenda'] or p.get('alt', ''))} "
                      f"| instagram.com/p/{p['codigo']} |")
    return "\n".join(linhas) + "\n"


def perfis_md(linhas: list[dict], pasta: Path) -> None:
    out = [f"# Perfis de referência · {datetime.now():%d/%m/%Y}", "",
           "> A comparação entre os perfis. O detalhe de cada um está em `<perfil>/dados.md` e nos painéis.", "",
           "| perfil | seguidores | posts/semana | formatos | rende mais | taxa | aviso |",
           "|---|---|---|---|---|---|---|"]
    for l in linhas:
        out.append(f"| @{l['perfil']} | {l['seguidores']} | {l['por_semana']} | {l['formatos']} | {l['rende']} | "
                   f"{l['taxa']} | {l['aviso']} |")
    (pasta / "perfis.md").write_text("\n".join(out) + "\n")


# ---------- main ----------

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--entrar", action="store_true", help="abre a janela pra ele entrar na conta (uma vez)")
    ap.add_argument("--checar", action="store_true", help="diz se a sessão ainda vale")
    ap.add_argument("--lista", help="arquivo com a tabela dos perfis (| @perfil | ...)")
    ap.add_argument("--perfis", help="perfis separados por vírgula (com ou sem @)")
    ap.add_argument("--pasta", help="onde guardar (ex.: identidade/referencias/instagram-AAAA-MM-DD)")
    ap.add_argument("--posts", type=int, default=24, help=f"posts por perfil (até {MAX_POSTS})")
    ap.add_argument("--janela", action="store_true", help="coletar com a janela aberta (se o Instagram reclamar)")
    ap.add_argument("--post", help="código de um post ou reel solto (instagram.com/p/<código>)")
    a = ap.parse_args()

    if a.post:
        if not re.match(r"^[A-Za-z0-9_-]{5,40}$", a.post) or not a.pasta:
            sair("passe --post <código> e --pasta")
        pasta = Path(a.pasta).expanduser().resolve()
        pasta.mkdir(parents=True, exist_ok=True)
        rodar({"modo": "post", "codigo": a.post, "saida": str(pasta / "post.json"), "janela": a.janela}, pasta)
        return

    if a.entrar or a.checar:
        SESSAO.mkdir(parents=True, exist_ok=True)
        if a.entrar:
            print("abrindo a janela do Instagram: entre na conta; ela fecha sozinha (espera até 10 min)")
        rodar({"modo": "entrar" if a.entrar else "checar"}, SESSAO.parent)
        return

    perfis = []
    if a.lista:
        perfis += ler_lista(Path(a.lista).expanduser())
    if a.perfis:
        perfis += [x.strip().lstrip("@") for x in a.perfis.split(",") if x.strip()]
    perfis = list(dict.fromkeys(p.lower() for p in perfis))
    if not perfis:
        sair("a lista não tem nenhum @perfil ainda" if a.lista else "nenhum perfil: passe --lista ou --perfis")
    if errados := [p for p in perfis if not NOME_OK.match(p)]:
        sair("nome de perfil inválido: " + ", ".join(errados))
    if not a.pasta:
        sair("passe --pasta")
    pasta = Path(a.pasta).expanduser().resolve()
    pasta.mkdir(parents=True, exist_ok=True)

    print("abrindo:", ", ".join("@" + p for p in perfis))
    rodar({"modo": "coletar", "perfis": perfis, "posts": max(1, min(a.posts, MAX_POSTS)),
           "pasta": str(pasta), "janela": a.janela}, pasta)

    jobs, comparacao, paineis = [], [], []
    for nome in perfis:
        arq = pasta / nome / "dados.json"
        if not arq.exists():
            continue
        dado = json.loads(arq.read_text())
        if dado.get("erro") or not dado.get("perfil"):
            comparacao.append({"perfil": nome, "seguidores": "—", "por_semana": "—", "formatos": "—", "rende": "—",
                               "taxa": "—", "aviso": dado.get("erro") or "sem dados"})
            continue
        perfil, posts = dado["perfil"], dado["posts"]
        resumo = analisar(posts)
        baixar_imagens(pasta / nome, posts)
        (pasta / nome / "dados.md").write_text(dados_md(perfil, posts, resumo, dado.get("aviso")))
        for tipo, conteudo in (("painel", painel_grade(perfil, posts, resumo) if posts else None),
                               ("destaques", painel_destaques(perfil, posts))):
            if conteudo:
                arq_html = pasta / f".{tipo}-{nome}.html"
                arq_html.write_text(conteudo)
                jobs.append({"nome": f"{tipo}-{nome}", "html": str(arq_html), "png": str(pasta / f"{tipo}-{nome}.png")})
        rende = next(iter(resumo["rende"]), "—")
        comparacao.append({
            "perfil": nome, "seguidores": curto(perfil["seguidores"]),
            "por_semana": f"{resumo['por_semana']:.1f}".replace(".", ",") if resumo["por_semana"] else "—",
            "formatos": pct(resumo["tipos"], len(posts)), "rende": rende,
            "taxa": (f"{100 * resumo['mediana'] / perfil['seguidores']:.1f}%".replace(".", ",")
                     if resumo["mediana"] and perfil["seguidores"] else "—"),
            "aviso": dado.get("aviso") or ""})
    if jobs:
        rodar_navegador(jobs, pasta)
        for j in jobs:
            Path(j["html"]).unlink(missing_ok=True)
            paineis.append(j["png"])
    if not comparacao:
        sair("nenhum perfil coletado")
    perfis_md(comparacao, pasta)
    print(pasta / "perfis.md")
    for png in paineis:
        print(png)


if __name__ == "__main__":
    main()
