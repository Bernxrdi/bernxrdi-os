#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["anthropic"]
# ///
"""Radar do canal da marca pessoal: o robô que lê o grupo do WhatsApp dele.

Uso: uv run marketing/youtube/scripts/radar.py <comando>   (rodar, instalar, desinstalar, gastos)

Lê o grupo do WhatsApp do radar.toml (só esse grupo, só leitura), puxa o texto de cada link,
busca notícias, newsletters e vídeos dos temas do canal e, quando tem coisa nova, abre um
pop-up com "Ver radar" e "Abrir no Claude". Escreve só o recado do dia em _memoria/recados/, as
duas pilhas do grupo (pilhas(), só acrescenta) e o que é dele em ~/.local/share/radar/. Robô não
usa IA: a análise por IA vem desligada no radar.toml ([ia]); se um dia ele ligar, usa só a chave
pessoal RADAR_ANTHROPIC_API_KEY do .env da raiz, nunca a conta de uma empresa.

O padrão é `so_grupo = true` no radar.toml: lê o grupo, separa por palavra (sem IA) o que é do
produto ([pilhas] produto) e o que é pra gravar no domingo, e para aí (sem notícia nem pop-up).
Roda só na sexta às 22h (`instalar`), pro domingo de produção já achar as pilhas prontas.
O nome do grupo e as palavras das pilhas a instalação dos extras (INSTALAR.md) preenche no radar.toml.
"""

from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import html
import json
import os
import plistlib
import re
import shutil
import sqlite3
import subprocess
import time
import tomllib
import unicodedata
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
CONFIG = RAIZ / "marketing/youtube/radar.toml"
RECADOS = RAIZ / "_memoria/recados"
DADOS = Path.home() / ".local/share/radar"
ESTADO = DADOS / "estado.json"
GASTOS = DADOS / "gastos.jsonl"
PAGINA = DADOS / "radar.html"
ENTRADA = DADOS / "entrada.json"  # tudo que chegou no grupo, classificado; o banco de referências lê daqui
# As duas pilhas do grupo: o que é do produto ([pilhas] produto no radar.toml) vai pros criativos dele,
# o resto vai pra gravação de domingo. O robô só acrescenta embaixo; quem transforma é a sessão.
RAJADA = dt.timedelta(minutes=10)  # foto sem legenda vai na pilha da mensagem mandada junto


def pilhas(cfg: dict) -> dict[str, tuple[Path, str]]:
    """As pilhas e o cabeçalho de cada arquivo. Sem produto no radar.toml, só a de gravar."""
    grupo = cfg.get("grupo_whatsapp", "").strip() or "o grupo do WhatsApp"
    produto = cfg.get("pilhas", {}).get("produto", "").strip().strip("/")
    saida = {"gravar": (RAIZ / "marketing/semanas/do-grupo.md", f"""\
<!-- quem escreve: marketing/youtube/scripts/radar.py (só acrescenta embaixo, toda sexta às 22h). Quem lê: o /semana, no domingo. -->
# Do grupo · pra gravar no domingo

> O que chega no grupo "{grupo}" e não é do produto: a linha pessoal (o que ele vive e mostra no
> canal), ideia, informação, roteiro. O robô só junta, sem IA; no domingo o `/semana` transforma em
> pauta e lista de gravação. A separação é por palavra (`marketing/youtube/radar.toml`, `[pilhas]`):
> `#produto` na mensagem manda pro produto, `#gravar` traz pra cá. Foto ou vídeo solto, sem legenda,
> vai pro produto (quando tem um); no domingo a sessão traz pra cá o que for da linha pessoal.

""")}
    if produto:
        saida["produto"] = (RAIZ / "projetos/infoprodutos" / produto / "marketing/do-grupo.md", f"""\
<!-- quem escreve: marketing/youtube/scripts/radar.py (só acrescenta embaixo, toda sexta às 22h). Quem lê: o agente criativos e o /criativo antes de cada rodada, e o /semana no domingo. -->
# Do grupo · pros criativos do produto

> O que chega no grupo "{grupo}" e é do produto: print de anúncio, vídeo e referência de quem vende
> parecido e já funciona (pra criar parecido), dor, frase ouvida, ideia de ângulo. O robô só junta,
> sem IA; quem transforma em criativo é a sessão (`marketing/criativos-ativos.md` do produto). A
> separação é por palavra (`marketing/youtube/radar.toml` da raiz, `[pilhas]`): `#produto` na mensagem
> garante que vem pra cá, e foto ou vídeo solto, sem legenda, cai aqui.

""")
    return saida
WHATSAPP = Path.home() / "Library/Group Containers/group.net.whatsapp.WhatsApp.shared/ChatStorage.sqlite"
EPOCA_APPLE = dt.datetime(2001, 1, 1, tzinfo=dt.timezone.utc)
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Safari/605.1.15")
ROTULO = "com.sistema.radar"
PLIST = Path.home() / f"Library/LaunchAgents/{ROTULO}.plist"
# US$ por milhão de tokens (entrada, saída), tabela da API em 06/10/2026.
PRECOS = {"claude-opus-5-5": (4.0, 20.0), "claude-sonnet-5-5": (2.0, 10.0), "claude-haiku-5-5": (0.10, 0.50)}
COM_FALLBACK = {"claude-opus-5-5", "claude-sonnet-5-5"}

RE_URL = re.compile(r"https?://[^\s<>\"']+")
RE_X = re.compile(r"https?://(?:www\.|mobile\.)?(?:x|twitter)\.com/([^/?#]+)/status/(\d+)")
RE_YT = re.compile(r"https?://(?:www\.|m\.)?(?:youtube\.com/(?:watch|shorts/)|youtu\.be/)")  # canal cai nas meta tags

# O que é referência (vai pro banco, marketing/referencias/) e o que é tema ou notícia (fica na pauta).
# A mensagem com "#ref" vira referência mesmo com link de site; com "#tema", fica na pauta.
CLASSES = [
    ("ig_reel", re.compile(r"instagram\.com/(?:[^/?#]+/)?(?:reel|reels|tv)/([A-Za-z0-9_-]+)")),
    ("ig_post", re.compile(r"instagram\.com/(?:[^/?#]+/)?p/([A-Za-z0-9_-]+)")),
    ("ig_story", re.compile(r"instagram\.com/stories/([A-Za-z0-9._]+)")),
    ("ig_perfil", re.compile(r"instagram\.com/(?!explore|accounts|direct|about|legal|developer)([A-Za-z0-9._]{2,30})/?(?:[?#]|$)")),
    ("yt_video", re.compile(r"(?:youtube\.com/(?:watch\?(?:.*&)?v=|shorts/|live/)|youtu\.be/)([A-Za-z0-9_-]{6,})")),
    ("yt_canal", re.compile(r"youtube\.com/(@[^/?#]+|channel/[^/?#]+|c/[^/?#]+|user/[^/?#]+)")),
    ("tiktok", re.compile(r"tiktok\.com/")),
    ("pinterest", re.compile(r"pin\.it/|pinterest\.[a-z.]+/pin/")),
    ("behance", re.compile(r"behance\.net/")),
    ("dribbble", re.compile(r"dribbble\.com/")),
]
REFERENCIA = {nome for nome, _ in CLASSES}


def classificar(url: str) -> str:
    for nome, padrao in CLASSES:
        if padrao.search(url):
            return nome
    return "x" if RE_X.match(url) else "site"


def agora() -> dt.datetime:
    return dt.datetime.now().astimezone()


def ler_json(caminho: Path, padrao):
    try:
        return json.loads(caminho.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return padrao


def gravar_json(caminho: Path, dados) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=1))


def baixar(url: str, limite: int = 400_000, timeout: int = 12) -> bytes:
    pedido = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "pt-BR,pt;q=0.9"})
    with urllib.request.urlopen(pedido, timeout=timeout) as resposta:
        return resposta.read(limite)


def texto_de(dados: bytes) -> str:
    return dados.decode("utf-8", "ignore")


def curto(texto: str, n: int = 300) -> str:
    texto = re.sub(r"\s+", " ", texto or "").strip()
    return texto if len(texto) <= n else texto[: n - 1].rstrip() + "…"


def normalizar(nome: str) -> str:
    nome = unicodedata.normalize("NFC", nome).casefold()
    return re.sub(r"\s+", " ", re.sub(r"[‐-―−]", "-", nome)).strip()


# ---------------------------------------------------------------- WhatsApp

def achar_grupo(con: sqlite3.Connection, nome: str) -> int:
    grupos = con.execute(
        "SELECT Z_PK, ZPARTNERNAME FROM ZWACHATSESSION WHERE ZCONTACTJID LIKE '%@g.us' AND ZPARTNERNAME IS NOT NULL"
    ).fetchall()
    achados = [pk for pk, nome_grupo in grupos if normalizar(nome_grupo) == normalizar(nome)]
    if not achados:
        raise LookupError(f'grupo "{nome}" não achado no WhatsApp do Mac')
    if len(achados) > 1:
        raise LookupError(f'mais de um grupo chamado "{nome}"; renomeia um deles')
    return achados[0]


def mensagens_do_grupo(nome: str, desde: dt.datetime) -> list[dict]:
    """Só o grupo com este nome, só leitura. Devolve [{id, quando, texto}]."""
    con = sqlite3.connect(f"{WHATSAPP.as_uri()}?mode=ro", uri=True, timeout=10)
    try:
        pk_grupo = achar_grupo(con, nome)
        segundos = (desde - EPOCA_APPLE).total_seconds()
        linhas = con.execute(
            "SELECT Z_PK, ZMESSAGEDATE, ZTEXT FROM ZWAMESSAGE WHERE ZCHATSESSION = ? AND ZMESSAGEDATE >= ? "
            "AND ZMESSAGETYPE NOT IN (6, 10) "  # fora: avisos do grupo (criação, entrou alguém); ZGROUPEVENTTYPE vem até em texto
            "AND ZTEXT IS NOT NULL AND trim(ZTEXT) != '' ORDER BY ZMESSAGEDATE",
            (pk_grupo, segundos),
        ).fetchall()
    finally:
        con.close()
    return [
        {"id": pk, "quando": (EPOCA_APPLE + dt.timedelta(seconds=data)).astimezone().isoformat(), "texto": texto}
        for pk, data, texto in linhas
    ]


def midias_do_grupo(nome: str, desde: dt.datetime) -> list[dict]:
    """Foto, vídeo e arquivo mandados direto no grupo (print de criativo, vídeo salvo), só leitura.
    Devolve [{id, quando, origem, texto, arquivo}]; arquivo vazio = o WhatsApp do Mac não baixou."""
    con = sqlite3.connect(f"{WHATSAPP.as_uri()}?mode=ro", uri=True, timeout=10)
    try:
        pk_grupo = achar_grupo(con, nome)
        msg = {c[1] for c in con.execute("PRAGMA table_info(ZWAMESSAGE)")}
        item = {c[1] for c in con.execute("PRAGMA table_info(ZWAMEDIAITEM)")}
        if "ZMEDIALOCALPATH" not in item:
            return []
        if "ZMEDIAITEM" in msg:
            juncao = "JOIN ZWAMEDIAITEM i ON i.Z_PK = m.ZMEDIAITEM"
        elif "ZMESSAGE" in item:
            juncao = "JOIN ZWAMEDIAITEM i ON i.ZMESSAGE = m.Z_PK"
        else:
            return []
        legenda = "i.ZTITLE" if "ZTITLE" in item else "NULL"
        linhas = con.execute(
            f"SELECT m.Z_PK, m.ZMESSAGEDATE, m.ZMESSAGETYPE, i.ZMEDIALOCALPATH, {legenda} FROM ZWAMESSAGE m {juncao} "
            "WHERE m.ZCHATSESSION = ? AND m.ZMESSAGEDATE >= ? AND m.ZMESSAGETYPE IN (1, 2, 8, 11) ORDER BY m.ZMESSAGEDATE",
            (pk_grupo, (desde - EPOCA_APPLE).total_seconds()),
        ).fetchall()
    finally:
        con.close()
    saida = []
    for pk, data, tipo, caminho, titulo in linhas:
        arquivo = ""
        for base in (WHATSAPP.parent / "Message", WHATSAPP.parent):
            if caminho and (base / caminho).is_file():
                arquivo = str(base / caminho)
                break
        origem = {1: "imagem", 2: "video", 11: "video"}.get(tipo, "arquivo")
        saida.append({"id": pk, "quando": (EPOCA_APPLE + dt.timedelta(seconds=data)).astimezone().isoformat(),
                      "origem": origem, "texto": titulo or "", "arquivo": arquivo})
    return saida


def sem_acento(texto: str) -> str:
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().casefold()


def pilha_de(texto: str, palavras: list[str], tem_produto: bool) -> str:
    """"produto" quando a mensagem (ou o título do link) fala do produto; senão "gravar".
    Sem IA: vale o começo da palavra, sem acento ("financ" pega finanças e financeiro)."""
    limpo = sem_acento(texto)
    if not tem_produto or "#gravar" in limpo:
        return "gravar"
    if "#produto" in limpo or any(re.search(rf"(?<![a-z0-9]){re.escape(sem_acento(p))}", limpo) for p in palavras):
        return "produto"
    return "gravar"


def sem_legenda(item: dict) -> bool:
    return item["origem"] != "texto" and not (item["texto"] or "").strip()


def pilha_da_rajada(item: dict, itens: list[dict], tem_produto: bool) -> str:
    """Foto ou vídeo sem legenda vai na pilha da mensagem mais perto, se veio na mesma rajada (ele
    manda os prints e depois o link). Sem rajada, "produto" (quando tem um): print e vídeo solto no
    grupo é referência de anúncio; o que for da linha pessoal leva #gravar."""
    quando = dt.datetime.fromisoformat(item["quando"])
    perto = [(abs(dt.datetime.fromisoformat(i["quando"]) - quando), i["pilha"]) for i in itens if not sem_legenda(i)]
    perto = [p for p in perto if p[0] <= RAJADA]
    return min(perto)[1] if perto else ("produto" if tem_produto else "gravar")


def gravar_entrada(grupo: list[dict], midias: list[dict], palavras: list[str], tem_produto: bool) -> list[dict]:
    """Escreve o entrada.json (o que chegou no grupo, classificado e com a pilha). Devolve os itens."""
    itens = []
    for m in grupo:
        links = [{"url": l["url"], "classe": classificar(l["url"]), "titulo": l.get("titulo", ""),
                  "resumo": curto(l.get("texto", ""))} for l in m["links"]]
        texto = m["texto"].casefold()
        forcado = "ref" if "#ref" in texto else "tema" if "#tema" in texto else ""
        ref = forcado == "ref" or (forcado != "tema" and any(l["classe"] in REFERENCIA for l in links))
        tudo = " ".join([m["texto"], *(f"{l['titulo']} {l['resumo']}" for l in links)])
        itens.append({"id": m["id"], "quando": m["quando"], "origem": "texto", "texto": m["texto"],
                      "arquivo": "", "links": links, "referencia": ref and bool(links),
                      "pilha": pilha_de(tudo, palavras, tem_produto)})
    for m in midias:
        forcado_tema = "#tema" in m["texto"].casefold()
        itens.append({**m, "links": [], "referencia": not forcado_tema and m["origem"] in ("imagem", "video"),
                      "pilha": pilha_de(m["texto"], palavras, tem_produto)})
    itens.sort(key=lambda i: i["quando"])
    for item in itens:
        if sem_legenda(item):
            item["pilha"] = pilha_da_rajada(item, itens, tem_produto)
    gravar_json(ENTRADA, {"gerado": agora().isoformat(), "itens": itens})
    return itens


def item_md(item: dict) -> str:
    """Uma mensagem do grupo em markdown: data, texto (com as quebras), links com título e mídia."""
    quando = dt.datetime.fromisoformat(item["quando"])
    linhas = [l.strip() for l in (item["texto"] or "").strip().splitlines() if l.strip()]
    nome = {"imagem": "foto", "video": "vídeo"}.get(item["origem"], item["origem"])
    if item["origem"] != "texto" and not linhas:
        linhas = [f"({nome} sem legenda)"]
    saida = [f"- **{quando:%d/%m/%Y %H:%M}** · {linhas[0] if linhas else ''}"]
    saida += [f"  {l}" for l in linhas[1:]]
    for l in item.get("links", []):
        resumo = "" if l["classe"].startswith("ig_") else l.get("resumo", "")  # no Instagram o título já traz a legenda
        if partes := [curto(p, 220) for p in (l.get("titulo"), resumo) if p]:
            saida.append(f"  - link: {' · '.join(partes)}")
    if item["origem"] != "texto":
        saida.append(f"  - {nome}: `{item['arquivo']}`" if item["arquivo"]
                     else f"  - {nome}: o WhatsApp do Mac ainda não tinha baixado (abrir o grupo no Mac)")
    return "\n".join(saida) + "\n"


def guardar_pilhas(itens: list[dict], estado: dict, momento: dt.datetime, destinos: dict) -> dict[str, int]:
    """Acrescenta nas duas pilhas o que ainda não entrou. Foto sem legenda espera a rajada fechar
    (a mensagem que diz do que ela é pode vir logo depois). Devolve quantas entraram em cada."""
    feitos = set(estado.get("pilhas_feitas", []))
    contagem = {pilha: 0 for pilha in destinos}
    for item in itens:
        if item["id"] in feitos:
            continue
        if sem_legenda(item) and momento - dt.datetime.fromisoformat(item["quando"]) < RAJADA:
            continue
        caminho, cabecalho = destinos[item["pilha"]]
        caminho.parent.mkdir(parents=True, exist_ok=True)
        if not caminho.exists():
            caminho.write_text(cabecalho)
        with caminho.open("a") as arquivo:
            arquivo.write(item_md(item))
        contagem[item["pilha"]] += 1
        feitos.add(item["id"])
    if itens:  # o que saiu da janela do grupo não volta mais: sai do estado
        menor = min(i["id"] for i in itens)
        feitos = {i for i in feitos if i >= menor}
    estado["pilhas_feitas"] = sorted(feitos)
    return contagem


# ---------------------------------------------------------------- links

def meta(pagina: str, nome: str) -> str:
    nome = re.escape(nome)
    for padrao in (rf'<meta[^>]+(?:property|name)=["\']{nome}["\'][^>]*content=["\']([^"\']*)',
                   rf'<meta[^>]+content=["\']([^"\']*)["\'][^>]*(?:property|name)=["\']{nome}["\']'):
        if achado := re.search(padrao, pagina, re.I):
            return html.unescape(achado[1]).strip()
    return ""


def resolver_link(url: str, cache: dict) -> dict:
    """Título e texto do link: X pelo fxtwitter (post público sem login), YouTube pelo oEmbed,
    o resto pelas meta tags da página. Erro não vai pro cache, pra tentar de novo na próxima."""
    if url in cache:
        return cache[url]
    info = {"url": url}
    try:
        if achado := RE_X.match(url):
            dados = json.loads(baixar(f"https://api.fxtwitter.com/{achado[1]}/status/{achado[2]}"))
            post = dados.get("tweet") or {}
            autor = post.get("author") or {}
            info.update(tipo="x", titulo=f"{autor.get('name', '')} (@{autor.get('screen_name', achado[1])})",
                        texto=post.get("text", ""), curtidas=post.get("likes"))
        elif RE_YT.match(url):
            dados = json.loads(baixar("https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(url, safe="")))
            info.update(tipo="youtube", titulo=dados.get("title", ""), texto=f"canal {dados.get('author_name', '')}")
        else:
            pagina = texto_de(baixar(url))
            titulo = meta(pagina, "og:title")
            if not titulo and (achado := re.search(r"<title[^>]*>(.*?)</title>", pagina, re.I | re.S)):
                titulo = html.unescape(achado[1]).strip()
            info.update(tipo="site", titulo=titulo, texto=meta(pagina, "og:description") or meta(pagina, "description"))
        cache[url] = info
    except Exception as erro:  # link fora do ar, bloqueado ou lento: fica só o endereço
        info["erro"] = curto(str(erro), 120)
    return info


# ---------------------------------------------------------------- notícias

def quando_de(texto: str | None) -> dt.datetime | None:
    if not texto:
        return None
    try:
        data = email.utils.parsedate_to_datetime(texto)
    except (TypeError, ValueError):
        try:
            data = dt.datetime.fromisoformat(texto.strip().replace("Z", "+00:00"))
        except ValueError:
            return None
    return data if data.tzinfo else data.replace(tzinfo=dt.timezone.utc)


def ler_feed(url: str, dias: int, maximo: int) -> list[dict]:
    raiz = ET.fromstring(baixar(url, limite=6_000_000, timeout=20))
    atom = "{http://www.w3.org/2005/Atom}"
    limite = agora() - dt.timedelta(days=dias)
    itens = []
    for no in raiz.iter():
        if no.tag == "item":
            titulo, link = no.findtext("title"), no.findtext("link")
            quando, fonte = quando_de(no.findtext("pubDate")), no.findtext("source") or ""
        elif no.tag == atom + "entry":
            elo = no.find(atom + "link")
            titulo, link = no.findtext(atom + "title"), elo.get("href") if elo is not None else ""
            quando, fonte = quando_de(no.findtext(atom + "published") or no.findtext(atom + "updated")), ""
        else:
            continue
        if quando and quando < limite:
            continue
        itens.append({"titulo": curto(html.unescape(titulo or ""), 200), "link": (link or "").strip(),
                      "quando": quando.astimezone().isoformat() if quando else "", "fonte": fonte})
        if len(itens) >= maximo:
            break
    return itens


def buscar_youtube(busca: str, maximo: int) -> list[dict]:
    ytdlp = shutil.which("yt-dlp") or str(Path.home() / ".local/bin/yt-dlp")
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote_plus(busca)}&sp=CAI%253D"  # mais novos
    saida = subprocess.run([ytdlp, "--flat-playlist", "-J", "--no-warnings", "--playlist-items", f"1-{maximo}", url],
                           capture_output=True, text=True, timeout=120, check=True).stdout
    return [{"titulo": e.get("title", ""), "link": e.get("url") or f"https://www.youtube.com/watch?v={e.get('id')}",
             "fonte": e.get("channel") or e.get("uploader") or "", "views": e.get("view_count")}
            for e in json.loads(saida).get("entries", [])]


def link_curto(item: dict) -> str:
    """O link do Google Notícias é um redirecionamento de 300 letras: fica só na página, não no texto."""
    return "" if "news.google.com" in item["link"] else item["link"]


def bloco(nome: str, funcao, *args) -> dict:
    try:
        return {"nome": nome, "itens": funcao(*args)}
    except Exception as erro:
        return {"nome": nome, "itens": [], "erro": curto(str(erro), 120)}


def buscar_noticias(cfg: dict) -> list[dict]:
    n = cfg.get("noticias", {})
    dias, por = n.get("dias", 2), n.get("por_fonte", 5)
    blocos = []
    for busca in n.get("google_news", []):
        url = ("https://news.google.com/rss/search?q=" + urllib.parse.quote(busca)
               + f"+when:{dias}d&hl=pt-BR&gl=BR&ceid=BR:pt-419")
        blocos.append(bloco(f"Google Notícias · {busca}", ler_feed, url, dias, por))
    for feed in n.get("feeds", []):
        blocos.append(bloco(feed["nome"], ler_feed, feed["url"], n.get("dias_newsletters", 7), por))
    for canal in n.get("canais_youtube", []):
        url = f"https://www.youtube.com/feeds/videos.xml?channel_id={canal['id']}"
        blocos.append(bloco(f"Canal que ele segue · {canal['nome']}", ler_feed, url, n.get("dias_canais", 14), 3))
    for busca in n.get("youtube", []):
        blocos.append(bloco(f"YouTube, mais novos · {busca}", buscar_youtube, busca, por))
    return blocos


# ---------------------------------------------------------------- IA (chave pessoal)

SISTEMA = """Você ajuda o dono deste workspace a escolher assunto pro canal do YouTube e pro Instagram \
da marca pessoal dele: o que ele vive e mostra (rotina, trabalho, os projetos e produtos que ele cria). \
Ele grava sem roteiro, falando pra câmera sobre o que está vivendo: você só sugere assunto, nunca roteiro.

Você recebe o que ele mesmo mandou no grupo do WhatsApp durante a semana (pesa mais: é o que ele achou \
bom) e as notícias, newsletters e vídeos recentes nos temas dele.

Responda em português, em markdown, só com estas duas seções:
## Pra gravar essa semana
De 3 a 5 itens em lista: o assunto em negrito, por que agora e o link da fonte.
## Vale guardar
Até 5 itens em lista, uma linha cada, com o link.

Regras: só o que está nas fontes, sem inventar número, data ou fato. Ligue o assunto à vida dele \
quando der. Nada de dado de cliente. Sem travessão. Direto, sem introdução nem fechamento."""


def chave_pessoal() -> str:
    if chave := os.environ.get("RADAR_ANTHROPIC_API_KEY"):
        return chave
    try:
        for linha in (RAIZ / ".env").read_text().splitlines():
            nome, _, valor = linha.partition("=")
            if nome.strip() == "RADAR_ANTHROPIC_API_KEY":
                return valor.strip().strip("\"'")
    except FileNotFoundError:
        pass
    return ""


def entrada_da_ia(grupo: list[dict], noticias: list[dict]) -> str:
    partes = ["# O que ele mandou no grupo"]
    for m in grupo:
        partes.append(f"- [{m['quando'][:10]}] {curto(m['texto'], 400)}")
        for link in m["links"]:
            if link.get("titulo") or link.get("texto"):
                partes.append(f"  - {link['url']}: {link.get('titulo', '')}. {curto(link.get('texto', ''))}")
    partes.append("\n# Notícias, newsletters e vídeos")
    for b in noticias:
        if b["itens"]:
            partes.append(f"## {b['nome']}")
            partes += [f"- {i['titulo']} ({i['fonte']}) {link_curto(i)}".rstrip() for i in b["itens"]]
    return "\n".join(partes)


def analisar(cfg: dict, grupo: list[dict], noticias: list[dict], chave: str) -> str | None:
    import anthropic

    ia = cfg["ia"]
    pedido = dict(model=ia["modelo"], max_tokens=8000, system=SISTEMA,
                  output_config={"effort": ia.get("esforco", "low")},
                  messages=[{"role": "user", "content": entrada_da_ia(grupo, noticias)}])
    cliente = anthropic.Anthropic(api_key=chave)
    try:
        if ia["modelo"] in COM_FALLBACK:  # recusa por engano cai em outro modelo, na mesma chamada
            resposta = cliente.beta.messages.create(**pedido, betas=["server-side-fallback-2026-07-01"],
                                                    fallbacks="default")
        else:
            resposta = cliente.messages.create(**pedido)
    except anthropic.AuthenticationError:
        print("IA: a chave RADAR_ANTHROPIC_API_KEY foi recusada")
        return None
    except anthropic.RateLimitError:
        print("IA: limite da conta, fica pra próxima rodada")
        return None
    except anthropic.APIStatusError as erro:
        print(f"IA: erro {erro.status_code}: {erro.message}")
        return None
    except anthropic.APIConnectionError:
        print("IA: sem internet")
        return None
    uso = resposta.usage
    entrada_mtok, saida_mtok = PRECOS.get(ia["modelo"], (0, 0))
    custo = (uso.input_tokens * entrada_mtok + uso.output_tokens * saida_mtok) / 1_000_000
    with GASTOS.open("a") as arquivo:
        arquivo.write(json.dumps({"quando": agora().isoformat(), "modelo": ia["modelo"], "entrada": uso.input_tokens,
                                  "saida": uso.output_tokens, "usd": round(custo, 5)}) + "\n")
    if resposta.stop_reason == "refusal":
        return None
    return "\n".join(b.text for b in resposta.content if b.type == "text").strip() or None


def gasto_da_semana() -> tuple[int, float]:
    desde = agora() - dt.timedelta(days=7)
    chamadas, total = 0, 0.0
    if GASTOS.exists():
        for linha in GASTOS.read_text().splitlines():
            registro = json.loads(linha)
            if dt.datetime.fromisoformat(registro["quando"]) >= desde:
                chamadas, total = chamadas + 1, total + registro["usd"]
    return chamadas, total


# ---------------------------------------------------------------- saídas

def data_curta(iso: str) -> str:
    return dt.datetime.fromisoformat(iso).strftime("%d/%m %H:%M") if iso else ""


def recado_md(momento: dt.datetime, grupo: list[dict], novos: set[int], noticias: list[dict],
              analise: str | None, aviso: str, refs: int = 0) -> str:
    linhas = [
        "de: robô do radar do canal (marketing/youtube/scripts/radar.py)",
        f"quando: {momento.strftime('%Y-%m-%d %H:%M')}",
        "precisa de ação: não (é pauta; ele escolhe se vira vídeo)",
        "",
        f"# Radar do canal · {momento.strftime('%d/%m/%Y')}",
        "",
        f"Página pra ler: `{PAGINA}`. Assunto que ele escolher vai pro `marketing/youtube/ideias/inbox.md`"
        " pelo /planejar-episodio.",
    ]
    if aviso:
        linhas += ["", f"**Aviso:** {aviso}"]
    if analise:
        linhas += ["", analise]
    if refs:
        linhas += ["", f"**Referências no grupo:** {refs} (vídeo, criativo, perfil, canal). O robô da noite guarda cada uma"
                   " no banco (`marketing/referencias/banco.md`) e o /semana lê a arquitetura delas."]
    linhas += ["", f"## Do grupo, últimos dias ({len(grupo)} mensagens, {len(novos)} novas)"]
    for m in grupo:
        marca = " (nova)" if m["id"] in novos else ""
        linhas.append(f"- {data_curta(m['quando'])}{marca}: {curto(m['texto'], 400)}")
        for link in m["links"]:
            if link.get("titulo") or link.get("texto"):
                linhas.append(f"  - [{link.get('titulo') or link['url']}]({link['url']}): {curto(link.get('texto', ''), 280)}")
    linhas += ["", "## Notícias, newsletters e vídeos"]
    for b in noticias:
        linhas += ["", f"### {b['nome']}"]
        if b.get("erro"):
            linhas.append(f"- (não respondeu: {b['erro']})")
        linhas += [(f"- [{i['titulo']}]({link_curto(i)})" if link_curto(i) else f"- {i['titulo']}")
                   + (f" · {i['fonte']}" if i["fonte"] and i["fonte"] not in i["titulo"] else "") for i in b["itens"]]
    return "\n".join(linhas) + "\n"


def md_simples(texto: str) -> str:
    """O markdown da análise em HTML: títulos, listas, negrito e links."""
    saida, em_lista = [], False
    for linha in texto.splitlines():
        conteudo = html.escape(linha.strip())
        conteudo = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", conteudo)
        conteudo = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', conteudo)
        conteudo = re.sub(r"(?<![\"'>])(https?://[^\s<]+)", r'<a href="\1">\1</a>', conteudo)
        eh_item = conteudo.startswith(("- ", "* "))
        if em_lista and not eh_item:
            saida.append("</ul>")
            em_lista = False
        if conteudo.startswith("## "):
            saida.append(f"<h2>{conteudo[3:]}</h2>")
        elif eh_item:
            if not em_lista:
                saida.append("<ul>")
                em_lista = True
            saida.append(f"<li>{conteudo[2:]}</li>")
        elif conteudo:
            saida.append(f"<p>{conteudo}</p>")
    if em_lista:
        saida.append("</ul>")
    return "\n".join(saida)


def pagina_html(momento: dt.datetime, grupo: list[dict], novos: set[int], noticias: list[dict],
                analise: str | None, aviso: str, gasto: tuple[int, float]) -> str:
    e = html.escape
    corpo = [f"<h1>Radar do canal</h1><p class='sub'>{momento.strftime('%d/%m/%Y, %H:%M')}</p>"]
    if aviso:
        corpo.append(f"<p class='aviso'>{e(aviso)}</p>")
    if analise:
        corpo.append(f"<section class='ia'>{md_simples(analise)}</section>")
    corpo.append(f"<h2>Do seu grupo <span>{len(grupo)} mensagens, {len(novos)} novas</span></h2>")
    if not grupo:
        corpo.append("<p class='vazio'>Nada no grupo nos últimos dias.</p>")
    for m in reversed(grupo):
        nova = "<b class='nova'>nova</b>" if m["id"] in novos else ""
        cartoes = "".join(
            f"<a class='link' href='{e(l['url'])}'><strong>{e(l.get('titulo') or l['url'])}</strong>"
            f"<span>{e(curto(l.get('texto', ''), 280))}</span></a>" for l in m["links"])
        corpo.append(f"<div class='msg'><small>{data_curta(m['quando'])} {nova}</small>"
                     f"<p>{e(curto(m['texto'], 600))}</p>{cartoes}</div>")
    corpo.append("<h2>Notícias, newsletters e vídeos</h2>")
    for b in noticias:
        itens = "".join(f"<li><a href='{e(i['link'])}'>{e(i['titulo'])}</a>"
                        f"{' <small>' + e(i['fonte']) + '</small>' if i['fonte'] else ''}</li>" for i in b["itens"])
        erro = f"<p class='vazio'>não respondeu: {e(b['erro'])}</p>" if b.get("erro") else ""
        vazio = "" if itens or erro else "<p class='vazio'>nada novo</p>"
        corpo.append(f"<h3>{e(b['nome'])}</h3>{erro}{vazio}<ul>{itens}</ul>")
    chamadas, total = gasto
    corpo.append(f"<p class='sub'>IA nos últimos 7 dias: {chamadas} chamadas, US$ {total:.2f}.</p>")
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Radar do canal</title>
<style>
:root {{ --fundo:#fafaf7; --texto:#1c1c1a; --suave:#6b6b66; --linha:#e4e2dc; --cartao:#fff; --destaque:#2f5d50; }}
@media (prefers-color-scheme: dark) {{ :root {{ --fundo:#141413; --texto:#ecebe6; --suave:#9a9890; --linha:#2c2b28; --cartao:#1c1c1a; --destaque:#8cc5b3; }} }}
body {{ background:var(--fundo); color:var(--texto); font:16px/1.55 -apple-system, system-ui, sans-serif; margin:0; }}
main {{ max-width:760px; margin:0 auto; padding:32px 16px 64px; }}
h1 {{ margin:0; font-size:28px; }} h2 {{ margin-top:40px; font-size:20px; }} h2 span {{ font-weight:400; color:var(--suave); font-size:14px; }}
h3 {{ margin:24px 0 6px; font-size:15px; color:var(--suave); }}
a {{ color:var(--destaque); }} ul {{ padding-left:20px; }} li {{ margin:4px 0; }} small, .sub, .vazio {{ color:var(--suave); }}
.ia {{ background:var(--cartao); border:1px solid var(--linha); border-left:4px solid var(--destaque); border-radius:10px; padding:4px 20px 12px; margin-top:24px; }}
.msg {{ border-bottom:1px solid var(--linha); padding:14px 0; }} .msg p {{ margin:4px 0 8px; white-space:pre-wrap; overflow-wrap:anywhere; }}
.link {{ display:block; background:var(--cartao); border:1px solid var(--linha); border-radius:8px; padding:10px 12px; margin-top:6px; text-decoration:none; color:var(--texto); }}
.link strong {{ display:block; }} .link span {{ color:var(--suave); font-size:14px; }}
.nova {{ background:var(--destaque); color:var(--fundo); border-radius:4px; padding:1px 6px; font-size:11px; }}
.aviso {{ background:#fff3cd; color:#5c4400; padding:10px 12px; border-radius:8px; }}
</style></head><body><main>{''.join(corpo)}</main></body></html>"""


def popup(resumo: str, recado: Path) -> str:
    """Pop-up com botões. Devolve o botão, ou "" se ele não respondeu em 15 min."""
    script = (f'display dialog {json.dumps(resumo, ensure_ascii=False)} with title "Radar do canal" '
              'buttons {"Depois", "Abrir no Claude", "Ver radar"} default button "Ver radar" giving up after 900')
    feito = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    saida = feito.stdout
    if "gave up:true" in saida or "button returned:" not in saida:
        print(f"pop-up sem resposta: {curto(feito.stderr or saida, 200)}")
        return ""
    botao = saida.split("button returned:")[1].split(",")[0].strip()
    if botao == "Ver radar":
        subprocess.run(["open", str(PAGINA)])
    elif botao == "Abrir no Claude":
        pedido = (f"Radar do canal de hoje ({recado.relative_to(RAIZ)}): lê e me diz o que vale virar vídeo "
                  "essa semana. Se eu escolher, guarda no inbox pelo /planejar-episodio.")
        subprocess.run(["open", "-a", "Visual Studio Code", str(RAIZ)])
        time.sleep(4)
        subprocess.run(["open", "vscode://anthropic.claude-code/open?prompt=" + urllib.parse.quote(pedido)])
    return botao


# ---------------------------------------------------------------- comandos

def ler_grupo(cfg: dict, cache: dict, momento: dt.datetime) -> tuple[list[dict], str, list[dict]]:
    """As mensagens do grupo com os links resolvidos, e o entrada.json escrito (texto e mídia)."""
    nome = cfg.get("grupo_whatsapp", "").strip()
    if not nome:
        return [], ("grupo do WhatsApp não configurado: pôr o nome exato dele em `grupo_whatsapp`, no "
                    "marketing/youtube/radar.toml (a instalação dos extras pergunta)"), []
    desde = momento - dt.timedelta(days=cfg.get("dias_grupo", 7))
    try:
        grupo = mensagens_do_grupo(nome, desde)
        for m in grupo:
            m["links"] = [resolver_link(url.rstrip(".,;:!?)]"), cache) for url in RE_URL.findall(m["texto"])]
    except (LookupError, sqlite3.Error) as erro:
        return [], f"WhatsApp: {erro}", []
    try:
        midias = midias_do_grupo(nome, desde)
        aviso = ""
    except sqlite3.Error as erro:  # mídia é extra: sem ela, o texto segue
        midias, aviso = [], f"WhatsApp (fotos e vídeos): {erro}"
    tem_produto = bool(cfg.get("pilhas", {}).get("produto", "").strip())
    return grupo, aviso, gravar_entrada(grupo, midias, cfg.get("pilhas", {}).get("palavras_produto", []), tem_produto)


def rodar(args: argparse.Namespace) -> None:
    cfg = tomllib.loads(CONFIG.read_text())
    estado = ler_json(ESTADO, {})
    momento = agora()
    hoje = momento.date().isoformat()
    cache = estado.setdefault("links", {})

    grupo, aviso, itens = ler_grupo(cfg, cache, momento)
    refs = sum(i["referencia"] for i in itens)
    contagem = guardar_pilhas(itens, estado, momento, pilhas(cfg))
    novos = {m["id"] for m in grupo if m["id"] > estado.get("ultimo_id_grupo", 0)}
    if args.so_entrada or cfg.get("so_grupo"):
        gravar_json(ESTADO, estado)
        print(f"{momento:%H:%M} " + (aviso or f"{len(itens)} no grupo · novas: {contagem['gravar']} pra gravar, "
                                     f"{contagem.get('produto', 0)} do produto · {refs} referências em {ENTRADA}"))
        return

    coleta = DADOS / "noticias" / f"{hoje}.json"
    noticias = ler_json(coleta, None)
    if noticias is None or args.forcar or any(b.get("erro") for b in noticias):  # fonte que falhou tenta de novo
        noticias = buscar_noticias(cfg)
        gravar_json(coleta, noticias)

    p = cfg.get("popup", {})
    inicio, fim = p.get("silencio", [23, 7])
    silencio = momento.hour >= inicio or momento.hour < fim
    ultimo = estado.get("ultimo_popup")
    passou_intervalo = not ultimo or momento - dt.datetime.fromisoformat(ultimo) >= dt.timedelta(
        hours=p.get("intervalo_horas", 3))
    aparecer = args.forcar or (not silencio and (estado.get("dia_popup") != hoje or (novos and passou_intervalo)))
    if not aparecer:
        gravar_json(ESTADO, estado)
        print(f"{momento:%H:%M} sem pop-up ({len(novos)} novas no grupo)")
        return

    # A análise só roda com coisa nova; a mesma rodada reaproveita a última.
    analise, ia = None, cfg.get("ia", {})
    chave_rodada = f"{hoje}:{max((m['id'] for m in grupo), default=0)}"
    if ia.get("ligada") and not args.sem_ia:
        guardada = estado.get("analise", {})
        uso = estado.get("ia_uso", {})
        chamadas_hoje = uso.get("chamadas", 0) if uso.get("dia") == hoje else 0
        if guardada.get("chave") == chave_rodada:
            analise = guardada.get("texto")
        elif (chave := chave_pessoal()) and chamadas_hoje < ia.get("max_por_dia", 6):
            analise = analisar(cfg, grupo, noticias, chave)
            estado["ia_uso"] = {"dia": hoje, "chamadas": chamadas_hoje + 1}
            if analise:
                estado["analise"] = {"chave": chave_rodada, "texto": analise}
        elif not chave_pessoal():
            aviso = (aviso + " · " if aviso else "") + "análise por IA desligada até ter a chave pessoal no .env"
        else:
            analise = guardada.get("texto")

    recado = RECADOS / f"{hoje}-radar.md"
    recado.parent.mkdir(parents=True, exist_ok=True)
    recado.write_text(recado_md(momento, grupo, novos, noticias, analise, aviso, refs))
    PAGINA.write_text(pagina_html(momento, grupo, novos, noticias, analise, aviso, gasto_da_semana()))
    total = sum(len(b["itens"]) for b in noticias)
    resumo = (f"{len(novos)} novidade(s) no seu grupo · {total} notícias, newsletters e vídeos nos seus temas"
              + (" · com a análise do que gravar" if analise else ""))
    print(f"{momento:%H:%M} {resumo}")
    gravar_json(ESTADO, estado)
    if args.sem_popup:
        return
    if popup(resumo, recado):
        estado.update(dia_popup=hoje, ultimo_popup=agora().isoformat(),
                      ultimo_id_grupo=max([estado.get("ultimo_id_grupo", 0), *novos]))
    gravar_json(ESTADO, estado)


def instalar(_: argparse.Namespace) -> None:
    """Liga o robô: roda toda sexta às 22h. Mac dormindo às 22h: roda quando acordar."""
    uv = shutil.which("uv") or str(Path.home() / ".local/bin/uv")
    DADOS.mkdir(parents=True, exist_ok=True)
    PLIST.parent.mkdir(parents=True, exist_ok=True)
    with PLIST.open("wb") as arquivo:
        plistlib.dump({
            "Label": ROTULO,
            "ProgramArguments": [uv, "run", "--quiet", "--script", str(Path(__file__).resolve()), "rodar"],
            "RunAtLoad": False,
            "StartCalendarInterval": {"Weekday": 5, "Hour": 22, "Minute": 0},
            "EnvironmentVariables": {"PATH": f"{Path.home()}/.local/bin:/usr/bin:/bin:/usr/sbin:/sbin",
                                     "HOME": str(Path.home())},
            "StandardOutPath": str(DADOS / "radar.log"),
            "StandardErrorPath": str(DADOS / "radar.log"),
        }, arquivo)
    dominio = f"gui/{os.getuid()}"
    subprocess.run(["launchctl", "bootout", f"{dominio}/{ROTULO}"], capture_output=True)
    subprocess.run(["launchctl", "bootstrap", dominio, str(PLIST)], check=True)
    print(f"ligado: {PLIST}")


def desinstalar(_: argparse.Namespace) -> None:
    subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/{ROTULO}"], capture_output=True)
    PLIST.unlink(missing_ok=True)
    print("desligado")


def gastos(_: argparse.Namespace) -> None:
    chamadas, total = gasto_da_semana()
    print(f"IA nos últimos 7 dias: {chamadas} chamadas, US$ {total:.4f}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="comando", required=True)
    r = sub.add_parser("rodar", help="uma rodada (é o que o login chama)")
    r.add_argument("--forcar", action="store_true", help="busca as notícias de novo e abre o pop-up")
    r.add_argument("--sem-popup", action="store_true", help="só gera o recado e a página")
    r.add_argument("--sem-ia", action="store_true", help="não chama a IA nesta rodada")
    r.add_argument("--so-entrada", action="store_true", help="só lê o grupo e escreve o entrada.json (sem notícia nem pop-up)")
    r.set_defaults(funcao=rodar)
    sub.add_parser("instalar", help="liga o robô no login").set_defaults(funcao=instalar)
    sub.add_parser("desinstalar", help="desliga o robô").set_defaults(funcao=desinstalar)
    sub.add_parser("gastos", help="quanto a IA gastou na semana").set_defaults(funcao=gastos)
    args = parser.parse_args()
    args.funcao(args)


if __name__ == "__main__":
    main()
