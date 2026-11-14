#!/usr/bin/env python3
"""O banco de anúncios de um produto: os concorrentes e o assunto na Biblioteca de Anúncios da Meta.

Pesquisa os anúncios de um assunto (ex.: o nicho do produto, como "planner digital") e dos
concorrentes, tira a print de cada um, entender o que é deles na imagem, como funciona e por que
converte, e guarda pro criador de criativos. Lê `<BASE>/marketing/concorrentes.md` (os concorrentes e
os assuntos) e mantém `<BASE>/pesquisa/anuncios/`:
  banco.md          cada anúncio ativo, por concorrente, com os dias no ar (o melhor sinal de que vende),
                    a print e a ficha; os que saíram do ar ficam listados no fim (durou pouco = não deu certo)
  anunciantes.md    quem anuncia no assunto: candidatos a concorrente
  prints/<id>.png   o anúncio como aparece na Biblioteca (imagem, texto e página)
  fichas/<id>.md    os que valem estudo (há 14 dias ou mais no ar, ou os 3 mais antigos de cada um): o
                    "por que converte" o Claude escreve pelo marketing/referencias/COMO-LER.md
  coletas/<data>/   os painéis da coleta (as prints dos mais antigos)
Referência é estudo: nada daqui entra em peça.

Uso:  python3 scripts/concorrentes.py --base projetos/infoprodutos/<produto>
      python3 scripts/concorrentes.py --base ... --estado      # uma linha pro /abrir e o /semana
      python3 scripts/concorrentes.py --base ... --validados 40  # os anúncios há mais tempo no ar (imagem ou vídeo), pro lote de criativos
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import statistics
import subprocess
import unicodedata
from pathlib import Path

from referencias import baixar, node_e_playwright, rodar_navegador, sair

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
MESES = {"jan": 1, "fev": 2, "feb": 2, "mar": 3, "abr": 4, "apr": 4, "mai": 5, "may": 5, "jun": 6, "jul": 7,
         "ago": 8, "aug": 8, "set": 9, "sep": 9, "out": 10, "oct": 10, "nov": 11, "dez": 12, "dec": 12}
FIM_DO_TEXTO = re.compile(r"^(Saiba mais|Baixar|Cadastre-se|Comprar agora|Instalar agora|Enviar mensagem|Usar app|"
                          r"Learn more|Download|Sign up|Shop now|Install now|[A-Za-z0-9.-]+\.[a-z]{2,}(/\S*)?)$", re.I)
FICHAS_CONCORRENTE, DIAS_CONCORRENTE = 4, 7  # os 4 mais antigos de cada concorrente, com 7 dias ou mais no ar
FICHAS_ASSUNTO, DIAS_ASSUNTO = 2, 28          # os 2 mais antigos de cada assunto (de quem não está na lista), 28 dias ou mais


def norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", texto.lower()).strip()


def casa(alias: str, pagina: str) -> bool:
    """O nome da lista aparece como palavra inteira no nome da página ("noh" não casa com "nohana")."""
    return bool(alias) and f" {alias} " in f" {norm(pagina)} "


def slug(texto: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", norm(texto)).strip("-")


def ler_lista(arquivo: Path) -> tuple[list[dict], list[str]]:
    if not arquivo.exists():
        sair(f"não achei a lista: {arquivo} (os concorrentes numa tabela e os assuntos em \"## Assuntos\")")
    texto = arquivo.read_text()
    concorrentes = []
    for linha in texto.split("## Assuntos")[0].splitlines():
        c = [x.strip() for x in linha.strip().strip("|").split("|")]
        if not linha.startswith("|") or len(c) < 2 or c[0].lower() in ("concorrente", "") or set(c[0]) <= {"-", " "}:
            continue
        paginas = [norm(p) for p in (c[2] if len(c) > 2 and c[2] else c[0]).split(",") if p.strip()]
        concorrentes.append({"nome": c[0], "slug": slug(c[0]), "busca": c[1] or c[0], "paginas": paginas})
    assuntos = []
    if "## Assuntos" in texto:
        assuntos = [l[2:].strip() for l in texto.split("## Assuntos", 1)[1].splitlines() if l.startswith("- ")]
    return concorrentes, assuntos


def ler_cartao(texto: str) -> dict:
    linhas = [l.strip() for l in texto.splitlines() if l.strip() and l.strip() != "​"]
    inicio = None
    if m := re.search(r"Veiculação iniciada em (\d{1,2}) de (\w{3})\.? de (\d{4})", texto):
        inicio = dt.date(int(m[3]), MESES.get(m[2].lower(), 1), int(m[1]))
    elif m := re.search(r"Started running on (\w{3}) (\d{1,2}), (\d{4})", texto):
        inicio = dt.date(int(m[3]), MESES.get(m[1].lower(), 1), int(m[2]))
    i = next((n for n, l in enumerate(linhas) if l in ("Patrocinado", "Sponsored")), None)
    corpo = []
    for l in linhas[(i + 1) if i is not None else 0:]:
        if FIM_DO_TEXTO.match(l) or len(" ".join(corpo)) > 500:
            break
        corpo.append(l)
    versoes = re.search(r"(\d+) anúncios? usa", texto) or re.search(r"(\d+) ads use", texto)
    return {"inicio": inicio.isoformat() if inicio else None, "texto": " ".join(corpo)[:500],
            "versoes": int(versoes[1]) if versoes else 1}


def dias_no_ar(a: dict, hoje: dt.date) -> int:
    return (hoje - dt.date.fromisoformat(a["inicio"])).days if a.get("inicio") else 0


def ficha(dir_fichas: Path, a: dict, hoje: dt.date) -> None:
    arq = dir_fichas / f"{a['id']}.md"
    if arq.exists():
        return
    arq.write_text("\n".join([
        "<!-- anúncio de concorrente · estado: a analisar -->",
        f"# {a['pagina']} · no ar desde {dt.date.fromisoformat(a['inicio']):%d/%m/%Y}" if a.get("inicio") else f"# {a['pagina']}",
        "",
        f"- **Concorrente:** {a['quem']} · **página:** {a['pagina']} · **versões:** {a['versoes']} · "
        f"**formato:** {'vídeo' if a['video'] else 'imagem'}",
        f"- **Print:** `../prints/{a['id']}.png`" + (f" · **a arte grande:** `../prints/{Path(a['arte']).name}`" if a.get("arte") else "")
        + f" · **na Biblioteca:** https://www.facebook.com/ads/library/?id={a['id']}",
        f"- **O texto:** “{a['texto']}”",
        f"- **Dias no ar** em {hoje:%d/%m/%Y}: {dias_no_ar(a, hoje)} (o banco.md atualiza a cada coleta)",
        "",
        "## Por que converte",
        "",
        "_a analisar: o Claude preenche pelo `marketing/referencias/COMO-LER.md`, \"Anúncio de concorrente\"_",
        "",
    ]))


def estado_ficha(dir_fichas: Path, id_: str) -> str:
    arq = dir_fichas / f"{id_}.md"
    if not arq.exists():
        return ""
    texto = arq.read_text()
    if "estado: a analisar" in texto:
        return f"[a analisar](fichas/{id_}.md)"
    pega = re.search(r"\*\*O que pega:\*\*\s*(.+)", texto)
    return f"[{(pega[1].strip()[:80] if pega else 'analisada')}](fichas/{id_}.md)"


def painel(dir_coleta: Path, titulo: str, nome: str, anuncios: list[dict], hoje: dt.date) -> Path | None:
    celulas = [f'<figure><div class="d">{dias_no_ar(a, hoje)} dias</div><img src="{Path(a["print"]).resolve().as_uri()}">'
               f'<figcaption>{html.escape(a["pagina"][:40])} · {a["id"]}</figcaption></figure>'
               for a in anuncios[:10] if a.get("print") and Path(a["print"]).exists()]
    if not celulas:
        return None
    pagina = f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;background:#F6F5F2;font:500 14px/1.3 -apple-system,Helvetica,sans-serif;color:#0B0B0B;width:1600px}}
h1{{font-size:22px;margin:22px 24px 4px}}main{{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;padding:16px 24px 24px}}
figure{{margin:0;position:relative}}img{{width:100%;height:560px;object-fit:contain;object-position:top;background:#fff;display:block}}
.d{{position:absolute;top:6px;right:6px;background:#2F5BFF;color:#fff;font-weight:800;padding:3px 8px;border-radius:5px}}
figcaption{{padding-top:6px;color:#52514E;font-size:12px}}</style><h1>{html.escape(titulo)}</h1><main>{"".join(celulas)}</main>"""
    arq = dir_coleta / f".{nome}.html"
    arq.write_text(pagina)
    png = dir_coleta / f"{nome}.png"
    rodar_navegador([{"nome": nome, "html": str(arq), "png": str(png)}], dir_coleta)
    arq.unlink(missing_ok=True)
    return png


def escrever_banco(pasta: Path, banco: dict, concorrentes: list[dict], hoje: dt.date) -> None:
    fichas = pasta / "fichas"
    linhas = [
        "<!-- quem escreve: scripts/concorrentes.py (a coleta) e o Claude nas fichas. Quem lê: o agente criativos, o /criativo, a rodada de criativos e o /semana. -->",
        f"# Banco de anúncios · atualizado em {hoje:%d/%m/%Y}", "",
        "> Os anúncios ativos dos concorrentes e do assunto, na Biblioteca de Anúncios da Meta (Brasil).",
        "> **Dias no ar** é o melhor sinal de que o anúncio vende. A ficha diz o que é deles na imagem, como",
        "> funciona e por que converte. Referência é estudo: nada daqui entra em peça.", ""]
    ativos = [a for a in banco.values() if a.get("ultimo_visto") == hoje.isoformat()]
    grupos = {c["nome"]: [] for c in concorrentes}
    for a in ativos:
        grupos.setdefault(a["quem"], []).append(a)
    linhas += ["| quem | anúncios ativos | o mais antigo (dias) | mediana (dias) | em vídeo |", "|---|---|---|---|---|"]
    for quem, lista in grupos.items():
        d = [dias_no_ar(a, hoje) for a in lista]
        linhas.append(f"| {quem} | {len(lista)} | {max(d) if d else '—'} | {statistics.median(d) if d else '—'} | "
                      f"{sum(1 for a in lista if a['video'])} |")
    for quem, lista in grupos.items():
        linhas += ["", f"## {quem}", ""]
        if not lista:
            linhas.append("Nenhum anúncio ativo da página dele nesta coleta.")
            continue
        linhas += ["| dias no ar | começou | versões | formato | página | o texto (começo) | print | ficha |",
                   "|---|---|---|---|---|---|---|---|"]
        for a in sorted(lista, key=lambda x: dias_no_ar(x, hoje), reverse=True):
            comecou = dt.date.fromisoformat(a["inicio"]).strftime("%d/%m/%y") if a.get("inicio") else "?"
            print_ = f"[print](prints/{a['id']}.png)" if a.get("print") else "—"
            linhas.append(f"| {dias_no_ar(a, hoje)} | {comecou} | {a['versoes']} | {'vídeo' if a['video'] else 'imagem'} | "
                          f"{a['pagina'].replace('|', '/')} | {a['texto'][:140].replace('|', '/')} | {print_} | "
                          f"{estado_ficha(fichas, a['id'])} |")
    sairam = [a for a in banco.values() if a.get("ultimo_visto") != hoje.isoformat()]
    if sairam:
        linhas += ["", "## Saíram do ar (durou pouco = não deu certo)", ""]
        for a in sorted(sairam, key=lambda x: x.get("ultimo_visto", ""), reverse=True)[:40]:
            durou = ((dt.date.fromisoformat(a["ultimo_visto"]) - dt.date.fromisoformat(a["inicio"])).days
                     if a.get("inicio") else "?")
            linhas.append(f"- {a['quem']} · {a['pagina']} · uns {durou} dias (visto até {a['ultimo_visto'][8:10]}/"
                          f"{a['ultimo_visto'][5:7]}) · “{a['texto'][:90]}”")
    (pasta / "banco.md").write_text("\n".join(linhas) + "\n")


def escolher_fichas(pasta: Path, banco: dict, hoje: dt.date) -> None:
    """Ficha só pros que valem estudo: os mais antigos no ar de cada concorrente e de cada assunto. Ficha
    ainda "a analisar" que saiu da escolha é apagada (não tinha trabalho nela); a analisada fica."""
    ativos = [a for a in banco.values() if a.get("ultimo_visto") == hoje.isoformat() and a.get("print")]
    grupos: dict[str, list] = {}
    for a in ativos:
        grupos.setdefault(a["quem"], []).append(a)
    escolhidos = set()
    for quem, lista in grupos.items():
        assunto = quem.startswith("assunto:")
        n, minimo = (FICHAS_ASSUNTO, DIAS_ASSUNTO) if assunto else (FICHAS_CONCORRENTE, DIAS_CONCORRENTE)
        for a in sorted(lista, key=lambda x: dias_no_ar(x, hoje), reverse=True)[:n]:
            if dias_no_ar(a, hoje) >= minimo:
                escolhidos.add(a["id"])
                ficha(pasta / "fichas", a, hoje)
    for f in (pasta / "fichas").glob("*.md"):
        if f.stem not in escolhidos and "estado: a analisar" in f.read_text():
            f.unlink()


def mostrar_estado(pasta: Path) -> None:
    banco = json.loads((pasta / "banco.json").read_text()) if (pasta / "banco.json").exists() else {}
    if not banco:
        print("anúncios: banco vazio")
        return
    ultimo = max(a.get("ultimo_visto", "") for a in banco.values())
    ativos = sum(1 for a in banco.values() if a.get("ultimo_visto") == ultimo)
    a_analisar = sum(1 for f in (pasta / "fichas").glob("*.md") if "estado: a analisar" in f.read_text())
    print(f"anúncios: {ativos} ativos na coleta de {ultimo[8:10]}/{ultimo[5:7]} · {a_analisar} fichas a analisar")


def mostrar_validados(pasta: Path, n: int) -> None:
    """Os anúncios ativos há mais tempo no ar, imagem ou vídeo, o mais antigo primeiro: as estruturas que o lote de
    criativos segue. Do vídeo, a arte é a capa."""
    banco = json.loads((pasta / "banco.json").read_text())
    ultimo = max(a.get("ultimo_visto", "") for a in banco.values())
    hoje = dt.date.fromisoformat(ultimo)
    lista = [a for a in banco.values() if a.get("ultimo_visto") == ultimo and a.get("print")
             and dias_no_ar(a, hoje) >= DIAS_ASSUNTO]
    print(f"coleta de {ultimo[8:10]}/{ultimo[5:7]} · {len(lista)} anúncios com {DIAS_ASSUNTO} dias ou mais no ar "
          f"({sum(1 for a in lista if a['video'])} em vídeo)")
    for a in sorted(lista, key=lambda x: (dias_no_ar(x, hoje), x["versoes"]), reverse=True)[:n]:
        arte = Path(a.get("arte") or a["print"])
        print(f"{dias_no_ar(a, hoje)}d · {a['versoes']}v · {'vídeo' if a['video'] else 'imagem'} · {a['quem']} · "
              f"{a['pagina'][:30]} · {a['id']} · {arte.relative_to(RAIZ)} · {a['texto'][:70]}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True, help="a pasta do produto (ex.: projetos/infoprodutos/<produto>)")
    ap.add_argument("--rolagens", type=int, default=6)
    ap.add_argument("--estado", action="store_true")
    ap.add_argument("--validados", type=int, metavar="N", help="lista os N anúncios há mais tempo no ar, sem coletar")
    ap.add_argument("--refazer-fichas", action="store_true", help="escolhe as fichas de novo, sem coletar")
    a = ap.parse_args()
    base = Path(a.base).expanduser()
    base = (base if base.is_absolute() else RAIZ / base).resolve()
    pasta = base / "pesquisa" / "anuncios"
    if a.estado:
        mostrar_estado(pasta)
        return
    if a.validados:
        mostrar_validados(pasta, a.validados)
        return
    if a.refazer_fichas:  # escolhe as fichas de novo pelo banco que já existe, sem coletar
        banco = json.loads((pasta / "banco.json").read_text())
        hoje = dt.date.fromisoformat(max(x.get("ultimo_visto", "") for x in banco.values()))
        escolher_fichas(pasta, banco, hoje)
        escrever_banco(pasta, banco, ler_lista(base / "marketing" / "concorrentes.md")[0], hoje)
        mostrar_estado(pasta)
        return
    concorrentes, assuntos = ler_lista(base / "marketing" / "concorrentes.md")
    if not concorrentes and not assuntos:
        sair("a lista não tem concorrente nem assunto")
    hoje = dt.date.today()
    for d in ("prints", "fichas"):
        (pasta / d).mkdir(parents=True, exist_ok=True)
    dir_coleta = pasta / "coletas" / hoje.isoformat()
    dir_coleta.mkdir(parents=True, exist_ok=True)
    banco = json.loads((pasta / "banco.json").read_text()) if (pasta / "banco.json").exists() else {}

    com_print = [i for i, x in banco.items() if x.get("print")]  # quem entrou no banco sem print ainda pode ganhar a dele
    jobs = [{"nome": c["slug"], "busca": c["busca"], "paginas": c["paginas"], "rolagens": a.rolagens,
             "prints": str(pasta / "prints"), "max_prints": 15, "ja_tem": com_print} for c in concorrentes]
    jobs += [{"nome": "assunto-" + slug(s), "busca": s, "paginas": [], "rolagens": a.rolagens,
              "prints": str(pasta / "prints"), "max_prints": 12, "ja_tem": com_print} for s in assuntos]
    node, core = node_e_playwright()
    arq_jobs = dir_coleta / ".jobs.json"
    arq_jobs.write_text(json.dumps(jobs))
    r = subprocess.run([node, str(AQUI / "concorrentes.mjs"), str(arq_jobs), str(dir_coleta)],
                       env={**os.environ, "PLAYWRIGHT_CORE": core}, capture_output=True, text=True)
    arq_jobs.unlink(missing_ok=True)
    if r.returncode != 0:
        sair("o navegador falhou: " + (r.stderr.strip().splitlines() or ["sem detalhe"])[-1])

    nomes_lista = {p for c in concorrentes for p in c["paginas"]}
    anunciantes: dict[str, dict] = {}
    paineis = []
    for job in jobs:
        arq = dir_coleta / f"{job['nome']}.json"
        dado = json.loads(arq.read_text()) if arq.exists() else {"anuncios": [], "erro": "não rodou"}
        arq.unlink(missing_ok=True)
        eh_assunto = job["nome"].startswith("assunto-")
        quem_job = next((c["nome"] for c in concorrentes if c["slug"] == job["nome"]), None)
        vistos = []
        for bruto in dado.get("anuncios", []):
            cartao = ler_cartao(bruto["texto"])
            dono = next((c["nome"] for c in concorrentes if any(casa(p, bruto["pagina"]) for p in c["paginas"])), None)
            quem = quem_job or dono or f"assunto: {job['busca']}"
            if eh_assunto:
                info = anunciantes.setdefault(bruto["pagina"], {"anuncios": 0, "mais_antigo": 0, "assuntos": set()})
                info["anuncios"] += 1
                info["assuntos"].add(job["busca"])
                if cartao["inicio"]:
                    info["mais_antigo"] = max(info["mais_antigo"], dias_no_ar(cartao, hoje))
            anterior = banco.get(bruto["id"], {})
            registro = {**anterior, **cartao, "id": bruto["id"], "pagina": bruto["pagina"], "video": bruto.get("video"),
                        "quem": anterior.get("quem") if anterior.get("quem") and not anterior["quem"].startswith("assunto:") else quem,
                        "primeiro_visto": anterior.get("primeiro_visto", hoje.isoformat()), "ultimo_visto": hoje.isoformat()}
            if bruto.get("print"):
                registro["print"] = bruto["print"]
            if registro.get("print") and bruto.get("imagem") and not registro.get("arte"):  # a arte grande, pra ler a imagem
                if arte := baixar(bruto["imagem"], pasta / "prints" / f"{bruto['id']}-arte", "https://www.facebook.com/"):
                    registro["arte"] = str(arte)
            banco[bruto["id"]] = registro
            vistos.append(registro)
        vistos.sort(key=lambda x: dias_no_ar(x, hoje), reverse=True)
        titulo = (f"assunto \"{job['busca']}\"" if eh_assunto else quem_job) + " · os anúncios há mais tempo no ar"
        if p := painel(dir_coleta, titulo, job["nome"], vistos, hoje):
            paineis.append(p)
        aviso = f" ({dado['erro']})" if dado.get("erro") else ""
        print(f"{'assunto ' + job['busca'] if eh_assunto else quem_job}: {len(vistos)} anúncios"
              + (f", o mais antigo há {dias_no_ar(vistos[0], hoje)} dias" if vistos and vistos[0].get('inicio') else "") + aviso)

    (pasta / "banco.json").write_text(json.dumps(banco, ensure_ascii=False, indent=1))
    escolher_fichas(pasta, banco, hoje)
    escrever_banco(pasta, banco, concorrentes, hoje)
    if anunciantes:
        linhas = ["<!-- quem escreve: scripts/concorrentes.py. Quem anuncia nos assuntos da lista: candidatos a concorrente. -->",
                  f"# Quem anuncia no assunto · {hoje:%d/%m/%Y}", "",
                  "> Página que já está na lista de concorrentes aparece como \"na lista\". As outras são candidatas: o que",
                  "> vende parecido entra em `marketing/concorrentes.md` (com o ok dele).", "",
                  "| página | anúncios ativos | o mais antigo (dias) | assuntos | |", "|---|---|---|---|---|"]
        for pagina, info in sorted(anunciantes.items(), key=lambda kv: (kv[1]["anuncios"], kv[1]["mais_antigo"]), reverse=True):
            na_lista = "na lista" if any(casa(p, pagina) for p in nomes_lista) else "candidata"
            linhas.append(f"| {pagina.replace('|', '/')} | {info['anuncios']} | {info['mais_antigo']} | "
                          f"{', '.join(sorted(info['assuntos']))} | {na_lista} |")
        (pasta / "anunciantes.md").write_text("\n".join(linhas) + "\n")
    a_analisar = sum(1 for f in (pasta / "fichas").glob("*.md") if "estado: a analisar" in f.read_text())
    for p in paineis:
        print(p.relative_to(RAIZ))
    print(f"banco: {pasta.relative_to(RAIZ)}/banco.md · {a_analisar} fichas a analisar")  # por último: a esteira lê o fim da saída


if __name__ == "__main__":
    main()
