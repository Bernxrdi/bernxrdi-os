"""A semana em poucas linhas, pra pauta do /semana: os temas que ele jogou no grupo, o radar, as
ideias guardadas, o que espera a triagem de ensinar (marketing/ensinar.md) e os vídeos que chegaram
pelo AirDrop. O tema vem do grupo.

Só lê. Uso: python3 -I scripts/semana-conteudo.py [AAAA-MM-DD]   (padrão: hoje; olha os 7 dias até lá)
"""
import json
import re
import sys
import time
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RECADOS = RAIZ / "_memoria" / "recados"
INBOX = RAIZ / "marketing" / "youtube" / "ideias" / "inbox.md"
ENSINAR = RAIZ / "marketing" / "ensinar.md"
ENTRADA = Path.home() / ".local" / "share" / "radar" / "entrada.json"
DOWNLOADS = Path.home() / "Downloads"
EXT_VIDEO = {".mov", ".mp4", ".m4v", ".hevc"}


def carregar(caminho, padrao):
    try:
        return json.loads(caminho.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return padrao


def radar():
    arquivos = sorted(RECADOS.glob("*-radar.md"))
    if not arquivos:
        return ["Radar: nenhum ainda"]
    texto = arquivos[-1].read_text(encoding="utf-8")
    grupo = next((l for l in texto.splitlines() if l.startswith("## Do grupo")), "")
    return [f"Radar: {arquivos[-1].relative_to(RAIZ)} · {grupo.removeprefix('## ').strip()}"]


def temas(desde):
    """O que ele jogou no grupo pra gravar que não é referência: os temas da semana (o radar classifica
    e separa; o que é da pilha de um produto só entra na conta, vai pros criativos dele)."""
    itens = carregar(ENTRADA, {}).get("itens", [])
    semana = [i for i in itens if i["quando"][:10] >= desde.isoformat()]
    de_produto = lambda i: i.get("pilha") not in (None, "gravar")  # toda pilha que não é a de gravar é de um produto
    produto = sum(1 for i in semana if de_produto(i))
    linhas = [f"Produto no grupo: {produto} nesta semana, pros criativos "
              "(projetos/infoprodutos/<produto>/marketing/do-grupo.md)"] if produto else []
    lista = [i for i in semana if not i.get("referencia") and i.get("origem") == "texto" and not de_produto(i)]
    if not lista:
        return linhas + ["Temas do grupo: nenhum nesta semana (a pilha inteira: marketing/semanas/do-grupo.md)"]
    linhas.append(f"Temas do grupo ({len(lista)}; a pilha inteira: marketing/semanas/do-grupo.md):")
    for i in lista[-10:]:
        texto = " ".join(i["texto"].split())
        titulos = "; ".join(l["titulo"] for l in i.get("links", []) if l.get("titulo"))[:100]
        linhas.append(f"  {i['quando'][8:10]}/{i['quando'][5:7]}: {texto[:140]}" + (f" [{titulos}]" if titulos else ""))
    refs = sum(1 for i in semana if i.get("referencia") and not de_produto(i))
    if refs:
        linhas.append(f"  + {refs} referência(s) no grupo: vão pro banco (marketing/referencias/banco.md)")
    return linhas


def ideias():
    if not INBOX.exists():
        return ["Ideias: inbox vazio"]
    itens = [l for l in INBOX.read_text(encoding="utf-8").splitlines() if l.startswith("- ")]
    ultimas = [[p.strip(" ·") for p in l[2:].split(" · ")[0:2]] for l in itens[-3:]]
    return [f"Ideias no inbox: {len(itens)}" + ("; últimas: " + " | ".join(" ".join(u) for u in ultimas) if ultimas else "")]


def ensinar():
    """O que a gente construiu e dá pra ensinar: o que espera a triagem de domingo (na triagem e guardadas)."""
    if not ENSINAR.exists():
        return []
    linhas = [[c.strip() for c in l.strip().strip("|").split("|")] for l in ENSINAR.read_text(encoding="utf-8").splitlines()
              if re.match(r"^\|\s*\d+\s*\|", l)]
    novas = [c[2] for c in linhas if len(c) >= 5 and c[4].startswith("na triagem")]
    guardadas = sum(1 for c in linhas if len(c) >= 5 and c[4].startswith("guardada"))
    if not novas and not guardadas:
        return ["Pra ensinar: nada esperando a triagem"]
    nomes = "; ".join(n[:50] for n in novas[-3:])
    return [f"Pra ensinar: {len(novas)} na triagem" + (f", {guardadas} guardada(s)" if guardadas else "")
            + (f" (últimas: {nomes})" if nomes else "")]


def semana_aberta():
    """A pasta da semana mais recente e onde parou (a linha "Onde parou" da pauta)."""
    pautas = sorted((RAIZ / "marketing" / "semanas").glob("*/pauta.md"))
    if not pautas:
        return []
    parou = next((l for l in pautas[-1].read_text(encoding="utf-8").splitlines() if l.startswith("**Onde parou:**")), "")
    return [f"Semana aberta: {pautas[-1].parent.relative_to(RAIZ)} · {parou.removeprefix('**Onde parou:**').strip()}"]


def airdrop(desde):
    limite = time.mktime(desde.timetuple())
    videos = [p for p in DOWNLOADS.iterdir() if p.suffix.lower() in EXT_VIDEO and p.stat().st_mtime >= limite] \
        if DOWNLOADS.exists() else []
    if not videos:
        return ["AirDrop: nenhum vídeo novo em ~/Downloads"]
    gb = sum(p.stat().st_size for p in videos) / 1e9
    return [f"AirDrop: {len(videos)} vídeos em ~/Downloads desde {desde:%d/%m} ({gb:.1f} GB)"]


def main():
    datas = [a for a in sys.argv[1:] if not a.startswith("--")]
    fim = date.fromisoformat(datas[0]) if datas else date.today()
    dias = [fim - timedelta(n) for n in range(6, -1, -1)]
    print(f"Semana de {dias[0]:%d/%m} a {fim:%d/%m}")
    for linha in semana_aberta() + temas(dias[0]) + radar() + ideias() + ensinar() + airdrop(dias[0]):
        print(linha)


if __name__ == "__main__":
    main()
