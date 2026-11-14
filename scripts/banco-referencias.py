#!/usr/bin/env python3
"""O banco de referências (marketing/referencias/): o que ele manda no grupo do WhatsApp vira ficha.

Lê o que o radar classificou como referência (~/.local/share/radar/entrada.json): post e reel do
Instagram, perfil, vídeo e canal do YouTube, TikTok, Pinterest, Behance, Dribbble, e foto ou vídeo
mandado direto no grupo. Pra cada uma, baixa o que precisa e mede o que dá pra medir sem IA
(duração, proporção, ritmo de corte, os 3 primeiros segundos, a fala, as cores, curtidas e views),
abre a pasta com o ref.md e põe a linha no banco.md no estado "a analisar". A arquitetura (o que
faz ela chamar atenção) quem escreve é o Claude, pelo marketing/referencias/COMO-LER.md, no /semana.
Vídeo nunca fica no workspace: baixa em ~/Movies/<o @ dele>/_referencias/ (o @ sai da linha
"**@ principal:**" de marketing/estrategia-conteudo.md), mede e apaga.

Uso:
  python3 scripts/banco-referencias.py coletar [--limite 10]     # o que chegou no grupo (o robô da noite chama)
  python3 scripts/banco-referencias.py url <link> [--nota "..."]  # uma referência que ele mandou no chat
  python3 scripts/banco-referencias.py estado                    # quantas a analisar (pro /abrir e o /semana)
Imprime pouco: uma linha por referência.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import shutil
import statistics
import subprocess
import sys
import urllib.parse
from pathlib import Path

from referencias import baixar, rodar_navegador, sair

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
BANCO = RAIZ / "marketing" / "referencias"
INDICE = BANCO / "banco.md"
ESTADO = BANCO / ".estado.json"
ENTRADA = Path.home() / ".local" / "share" / "radar" / "entrada.json"
RADAR = RAIZ / "marketing" / "youtube" / "scripts" / "radar.py"

BIN = Path.home() / ".local" / "bin"
WHISPER = "mlx-community/whisper-large-v3-turbo"
TENTATIVAS = 3
IDIOMA = ["--extractor-args", "youtube:lang=pt", "--add-header", "Accept-Language:pt-BR,pt;q=0.9"]  # título original, não o traduzido

ROTULO = {"ig_reel": "reel", "ig_post": "post", "ig_story": "perfil", "ig_perfil": "perfil",
          "yt_video": "video", "yt_canal": "canal", "tiktok": "tiktok", "pinterest": "pin",
          "behance": "behance", "dribbble": "dribbble", "site": "pagina", "x": "pagina",
          "imagem": "imagem", "video": "video"}
LEGIVEL = {"ig_reel": "reel do Instagram", "ig_post": "post do Instagram", "ig_story": "perfil do Instagram",
           "ig_perfil": "perfil do Instagram", "yt_video": "vídeo do YouTube", "yt_canal": "canal do YouTube",
           "tiktok": "vídeo do TikTok", "pinterest": "pin do Pinterest", "behance": "projeto do Behance",
           "dribbble": "shot do Dribbble", "site": "página", "x": "página", "imagem": "imagem mandada no grupo",
           "video": "vídeo mandado no grupo"}
CABECALHO = """<!-- quem escreve: scripts/banco-referencias.py (a linha nova, "a analisar") e o Claude no /semana (o que pegar, marca, "analisada"). Quem lê: /semana, /branding, /criativo, /motion, /editar-episodio. -->
# Banco de referências

> Tudo que ele manda no grupo do WhatsApp do radar (o nome do grupo está em `marketing/youtube/radar.toml`)
> como referência (vídeo, criativo, perfil, canal, foto ou vídeo mandado direto) vira uma pasta aqui, com a ficha (`ref.md`):
> as medidas que o script tira e a arquitetura, o que faz ela chamar atenção, que o Claude escreve
> pelo `COMO-LER.md`. Referência é estudo: nenhuma imagem daqui entra em peça. Mensagem com `#ref`
> vira referência mesmo com link de site; com `#tema`, fica na pauta.

| # | chegou | tipo | de | o que pegar | marca | estado | ficha |
|---|---|---|---|---|---|---|---|
"""


def pasta_de_video() -> Path:
    """~/Movies/<o @ dele>/. O @ sai da linha "**@ principal:**" de marketing/estrategia-conteudo.md
    (ou do _memoria/empresa.md, se ele pôs lá). Só lê."""
    for arq in (RAIZ / "marketing/estrategia-conteudo.md", RAIZ / "_memoria/empresa.md"):
        try:
            if m := re.search(r"\*\*@ principal:\*\*[ \t]*@?([A-Za-z0-9._]+)", arq.read_text()):
                return Path.home() / "Movies" / m[1]
        except FileNotFoundError:
            pass
    sair('falta o @ dele na linha "**@ principal:**" de marketing/estrategia-conteudo.md: é por ele que a '
         "pasta de vídeo ~/Movies/<o @>/ se acha")


def temp() -> Path:
    """Onde o vídeo é baixado, medido e apagado: ~/Movies/<o @ dele>/_referencias."""
    return pasta_de_video() / "_referencias"


def ferramenta(nome: str) -> str:
    return shutil.which(nome) or str(BIN / nome)


def rodar(cmd: list, **kw) -> subprocess.CompletedProcess:
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)


def ler_json(caminho: Path, padrao):
    try:
        return json.loads(caminho.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return padrao


def slug(texto: str, n: int = 28) -> str:
    texto = re.sub(r"[^A-Za-z0-9._-]+", "-", texto or "").strip("-._").lower()
    return texto[:n] or "ref"


def curto(n) -> str:
    if n is None:
        return "—"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f} mi".replace(".", ",")
    if n >= 10_000:
        return f"{n / 1000:.0f} mil"
    if n >= 1000:
        return f"{n / 1000:.1f} mil".replace(".", ",")
    return str(int(n))


def proporcao(w: int, h: int) -> str:
    if not w or not h:
        return "?"
    r = w / h
    for nome, alvo in (("1:1", 1.0), ("4:5", 0.8), ("3:4", 0.75), ("9:16", 0.5625), ("16:9", 1.778), ("4:3", 1.333)):
        if abs(r - alvo) < 0.03:
            return nome
    return f"{r:.2f}"


# ---------------------------------------------------------------- medidas

def medir_imagem(arquivo: Path) -> str:
    """Tamanho, proporção e as 5 cores que mais aparecem."""
    try:
        from PIL import Image
        img = Image.open(arquivo).convert("RGB")
    except Exception:
        return ""
    w, h = img.size
    pequena = img.resize((120, max(1, round(120 * h / w))))
    q = pequena.quantize(colors=6)
    paleta, contagem = q.getpalette(), sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in contagem)
    cores = [f"#{paleta[i * 3]:02X}{paleta[i * 3 + 1]:02X}{paleta[i * 3 + 2]:02X} {round(100 * c / total)}%"
             for c, i in contagem[:5]]
    return f"{w}×{h} ({proporcao(w, h)}) · cores: {', '.join(cores)}"


def medir_video(arquivo: Path, pasta: Path) -> list[str]:
    """Duração, proporção, planos, os 3 primeiros segundos, o vídeo em 12 quadros e a fala (até 90 s)."""
    ffmpeg, ffprobe = ferramenta("ffmpeg"), ferramenta("ffprobe")
    info = json.loads(rodar([ffprobe, "-v", "error", "-show_entries",
                             "format=duration:stream=codec_type,width,height:stream_side_data=rotation",
                             "-of", "json", arquivo]).stdout or "{}")
    dur = float(info.get("format", {}).get("duration") or 0)
    video = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), {})
    w, h = video.get("width", 0), video.get("height", 0)
    if any(abs(int(d.get("rotation", 0) or 0)) == 90 for d in video.get("side_data_list", [])):
        w, h = h, w
    tem_audio = any(s.get("codec_type") == "audio" for s in info.get("streams", []))
    cenas = rodar([ffmpeg, "-hide_banner", "-i", arquivo, "-an", "-vf", "scale=320:-2,select='gt(scene,0.3)',showinfo",
                   "-f", "null", "-"])
    planos = len(re.findall(r"pts_time:", cenas.stderr)) + 1
    vertical = h > w
    altura, grade = (360, "6x2") if vertical else (220, "4x3")
    rodar([ffmpeg, "-v", "error", "-y", "-t", "3", "-i", arquivo, "-vf",
           f"fps=2,scale=-2:{altura},tile=6x1:padding=6:color=white", "-frames:v", "1", pasta / "gancho.jpg"])
    rodar([ffmpeg, "-v", "error", "-y", "-i", arquivo, "-vf",
           f"fps={12.5 / max(dur, 1):.5f},scale=-2:{altura - 60},tile={grade}:padding=6:color=white",
           "-frames:v", "1", pasta / "quadros.jpg"])
    por_plano = f"{dur / planos:.1f}".replace(".", ",")
    linhas = [f"{dur:.0f} s · {w}×{h} ({proporcao(w, h)}) · {planos} planos, {por_plano} s por plano"
              + ("" if tem_audio else " · sem áudio")]
    if tem_audio:
        trab = temp() / f"whisper-{pasta.name}"
        trab.mkdir(parents=True, exist_ok=True)
        try:
            wav = trab / "audio.wav"
            rodar([ffmpeg, "-v", "error", "-y", "-t", "90", "-i", arquivo, "-vn", "-ac", "1", "-ar", "16000", wav])
            rodar([ferramenta("mlx_whisper"), wav, "--model", WHISPER, "--output-format", "txt",
                   "--output-dir", trab, "--output-name", "fala", "--condition-on-previous-text", "False",
                   "--hallucination-silence-threshold", "2", "--verbose", "False"], timeout=900)
            fala = (trab / "fala.txt").read_text().strip() if (trab / "fala.txt").exists() else ""
            if fala:
                (pasta / "fala.txt").write_text(fala + "\n")
                linhas.append(f"fala ({'os primeiros 90 s' if dur > 92 else 'inteira'}): `fala.txt`, "
                              f"começa com \"{fala.split(chr(10))[0][:120]}\"")
            else:
                linhas.append("fala: nenhuma (música ou silêncio)")
        except subprocess.TimeoutExpired:
            linhas.append("fala: o Whisper demorou demais")
        finally:
            shutil.rmtree(trab, ignore_errors=True)
    linhas.append("`gancho.jpg` (os 3 primeiros segundos, meio em meio segundo) · `quadros.jpg` (o vídeo em 12 quadros)")
    return linhas


def baixar_video(url: str, destino: Path, referer: str = "") -> Path | None:
    import urllib.request
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", **({"Referer": referer} if referer else {})})
    try:
        with urllib.request.urlopen(pedido, timeout=60) as r, destino.open("wb") as f:
            shutil.copyfileobj(r, f)
        return destino if destino.stat().st_size > 20000 else None
    except Exception:
        return None


def yt_dlp_video(url: str, trab: Path, duracao: float | None) -> Path | None:
    cmd = [ferramenta("yt-dlp"), "-q", "--no-warnings", "--no-playlist", "-f",
           "bv*[height<=720][ext=mp4]+ba[ext=m4a]/b[height<=720]/b", "--merge-output-format", "mp4",
           "--ffmpeg-location", ferramenta("ffmpeg"), "-o", str(trab / "video.%(ext)s")]
    if duracao and duracao > 300:
        cmd += ["--download-sections", "*0-180"]  # vídeo longo: os 3 primeiros minutos bastam pro gancho e o ritmo
    rodar(cmd + [url], timeout=1800)
    return next(iter(sorted(trab.glob("video.*"))), None)


# ---------------------------------------------------------------- por tipo

def de_instagram(classe: str, url: str, pasta: Path, trab: Path) -> dict:
    if classe in ("ig_perfil", "ig_story"):
        nome = re.search(r"instagram\.com/(?:stories/)?([A-Za-z0-9._]+)", url)[1].lower()
        r = rodar([sys.executable, AQUI / "perfis-instagram.py", "--perfis", nome, "--pasta", pasta, "--posts", "24"],
                  timeout=900)
        dados = pasta / nome / "dados.md"
        if not dados.exists():
            raise RuntimeError((r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else "o perfil não abriu")
        resumo = [l[2:] for l in dados.read_text().splitlines() if l.startswith("- **") and any(
            k in l for k in ("Tamanho", "Ritmo", "Formatos", "O que rende"))]
        return {"de": f"@{nome}", "titulo": f"@{nome}", "medidas": resumo + [
            f"`painel-{nome}.png` (a grade, ★ nos que mais renderam) · `destaques-{nome}.png` · `{nome}/dados.md` · `{nome}/tela.png`"]}

    codigo = re.search(r"/(?:p|reels?|tv)/([A-Za-z0-9_-]+)", url)[1]
    rodar([sys.executable, AQUI / "perfis-instagram.py", "--post", codigo, "--pasta", trab], timeout=300)
    dado = ler_json(trab / "post.json", {})
    post = dado.get("post")
    if not post:
        raise RuntimeError(dado.get("erro") or "o post não abriu")
    medidas = []
    numeros = [f"{curto(post.get('curtidas'))} curtidas" if post.get("curtidas") is not None else "",
               f"{curto(post.get('comentarios'))} comentários" if post.get("comentarios") is not None else "",
               f"{curto(post.get('plays'))} plays" if post.get("plays") else "",
               dt.datetime.fromtimestamp(post["data"]).strftime("postado em %d/%m/%Y") if post.get("data") else ""]
    if any(numeros):
        medidas.append(" · ".join(x for x in numeros if x))
    imagens = post.get("imagens") or []
    salvas = []
    for i, src in enumerate(imagens[:10], 1):
        nome = "capa" if len(imagens) == 1 or post.get("videos") else f"slide-{i:02d}"
        if s := baixar(src, pasta / nome, "https://www.instagram.com/"):
            salvas.append(s)
    if salvas:
        medidas.append(f"{'carrossel de ' + str(len(imagens)) + ' slides' if len(imagens) > 1 else 'capa'}: "
                       + medir_imagem(salvas[0]) + f" · `{salvas[0].name}`" + (" e os outros slides" if len(salvas) > 1 else ""))
    if post.get("videos"):
        if arq := baixar_video(post["videos"][0], trab / "video.mp4", "https://www.instagram.com/"):
            medidas += medir_video(arq, pasta)
    legenda = (post.get("legenda") or "").strip()
    if legenda:
        (pasta / "legenda.txt").write_text(legenda + "\n")
        medidas.append(f"legenda: {len(legenda)} caracteres, começa com \"{legenda.splitlines()[0][:120]}\" (`legenda.txt`)")
    de = f"@{post['usuario']}" if post.get("usuario") else "—"
    return {"de": de, "titulo": f"{ROTULO[classe]} de {de}", "medidas": medidas, "aviso": dado.get("aviso")}


def de_video_web(classe: str, url: str, pasta: Path, trab: Path) -> dict:
    r = rodar([ferramenta("yt-dlp"), "-J", "--no-warnings", "--no-playlist", url], timeout=300)
    info = json.loads(r.stdout) if r.stdout.strip().startswith("{") else {}
    if info and "youtu" in url:
        em_pt = rodar([ferramenta("yt-dlp"), "-J", "--no-warnings", "--no-playlist", "--skip-download", *IDIOMA, url], timeout=300)
        if em_pt.stdout.strip().startswith("{"):
            info["title"] = json.loads(em_pt.stdout).get("title") or info.get("title")
    if not info:
        raise RuntimeError((r.stderr.strip().splitlines() or ["o yt-dlp não abriu o vídeo"])[-1][:160])
    medidas = []
    canal = info.get("channel") or info.get("uploader") or ""
    numeros = [f"{curto(info.get('view_count'))} views" if info.get("view_count") is not None else "",
               f"{curto(info.get('like_count'))} curtidas" if info.get("like_count") is not None else "",
               f"{curto(info.get('comment_count'))} comentários" if info.get("comment_count") is not None else "",
               f"canal com {curto(info.get('channel_follower_count'))} inscritos" if info.get("channel_follower_count") else "",
               dt.datetime.strptime(info["upload_date"], "%Y%m%d").strftime("postado em %d/%m/%Y") if info.get("upload_date") else ""]
    medidas.append(" · ".join(x for x in numeros if x) or "sem números públicos")
    if info.get("thumbnail") and (t := baixar(info["thumbnail"], pasta / "thumb", url)):
        medidas.append(f"thumb: {medir_imagem(t)} · `{t.name}`")
    if arq := yt_dlp_video(url, trab, info.get("duration")):
        medidas += medir_video(arq, pasta)
        if info.get("duration") and info["duration"] > 300:
            medidas.append(f"vídeo de {info['duration'] / 60:.0f} min: medidas dos 3 primeiros minutos")
    titulo = info.get("title") or url
    return {"de": canal, "titulo": titulo, "medidas": [f"título: \"{titulo}\""] + medidas}


def de_canal(url: str, pasta: Path) -> dict:
    base = re.sub(r"/(videos|shorts|streams|featured)/?$", "", url.split("?")[0].rstrip("/"))
    lista = lambda extra: rodar([ferramenta("yt-dlp"), "--flat-playlist", "-J", "--no-warnings", "--playlist-items",
                                 "1-30", *extra, base + "/videos"], timeout=300)
    r = lista([])  # os números (em português o yt-dlp lê "224 mil" como 224)
    info = json.loads(r.stdout) if r.stdout.strip().startswith("{") else {}
    videos = [e for e in info.get("entries") or [] if e.get("id")]
    em_pt = lista(IDIOMA)  # os títulos originais, sem a tradução automática
    if em_pt.stdout.strip().startswith("{"):
        titulos = {e.get("id"): e.get("title") for e in json.loads(em_pt.stdout).get("entries") or []}
        for v in videos:
            v["title"] = titulos.get(v["id"]) or v.get("title")
    if not videos:
        raise RuntimeError((r.stderr.strip().splitlines() or ["o canal não abriu"])[-1][:160])
    nome = info.get("channel") or info.get("uploader") or base.rsplit("/", 1)[-1]
    com_view = [v for v in videos if v.get("view_count") is not None]
    mediana = statistics.median([v["view_count"] for v in com_view]) if com_view else None
    top = sorted(com_view, key=lambda v: v["view_count"], reverse=True)[:8]
    novos = [v for v in videos[:8] if v not in top][:4]
    duracoes = [v["duration"] for v in videos if v.get("duration")]
    linhas_md = ["| # | título | views | duração |", "|---|---|---|---|"]
    for i, v in enumerate(videos, 1):
        d = f"{v['duration'] // 60:.0f}:{v['duration'] % 60:02.0f}" if v.get("duration") else "—"
        linhas_md.append(f"| {i} | {v.get('title', '').replace('|', '/')} | {curto(v.get('view_count'))} | {d} |")
    (pasta / "videos.md").write_text(f"# {nome} · os últimos {len(videos)} vídeos\n\n" + "\n".join(linhas_md) + "\n")
    celulas = []
    for grupo, lista in (("os que mais deram view", top), ("os mais novos", novos)):
        for v in lista:
            arq = baixar(f"https://i.ytimg.com/vi/{v['id']}/mqdefault.jpg", pasta / f"thumb-{v['id']}", "https://www.youtube.com/")
            if arq:
                celulas.append(f'<figure><img src="{arq.resolve().as_uri()}"><figcaption><b>{curto(v.get("view_count"))}</b> · '
                               f'{html.escape(grupo)}<br>{html.escape((v.get("title") or "")[:90])}</figcaption></figure>')
    if celulas:
        pagina = ('<!doctype html><meta charset="utf-8"><style>body{margin:0;background:#F6F5F2;width:1600px;'
                  'font:500 14px/1.3 -apple-system,Helvetica,sans-serif;color:#0B0B0B}h1{font-size:22px;margin:22px 24px 4px}'
                  'p{margin:0 24px;color:#52514E}main{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;padding:16px 24px 24px}'
                  'figure{margin:0}img{width:100%;display:block}figcaption{padding-top:6px}</style>'
                  f'<h1>{html.escape(nome)} · thumbs</h1><p>{curto(info.get("channel_follower_count"))} inscritos · '
                  f'mediana de {curto(mediana)} views nos últimos {len(videos)}</p><main>{"".join(celulas)}</main>')
        arq_html = pasta / ".painel.html"
        arq_html.write_text(pagina)
        rodar_navegador([{"nome": "painel", "html": str(arq_html), "png": str(pasta / "painel.png")}], pasta)
        arq_html.unlink(missing_ok=True)
        for t in pasta.glob("thumb-*"):
            t.unlink()
    medidas = [f"{curto(info.get('channel_follower_count'))} inscritos · mediana de {curto(mediana)} views nos últimos {len(videos)} vídeos"
               + (f" · duração típica {statistics.median(duracoes) / 60:.0f} min" if duracoes else ""),
               "os que estouraram: " + " · ".join(f"\"{v.get('title', '')[:70]}\" ({curto(v['view_count'])})" for v in top[:3]),
               "`painel.png` (as thumbs dos que mais deram view e dos mais novos) · `videos.md` (os 30 últimos)"]
    return {"de": nome, "titulo": f"canal {nome}", "medidas": medidas}


def de_pagina(url: str, pasta: Path) -> dict:
    rodar([sys.executable, AQUI / "referencias.py", "--pasta", pasta, "--url", url, "--por-fonte", "8"], timeout=600)
    paineis = sorted(p.name for p in pasta.glob("painel-*.png"))
    host = urllib.parse.urlsplit(url).netloc.replace("www.", "")
    medidas = [f"`pagina1-tela.png` (a página como abriu)" + (f" · {', '.join(f'`{p}`' for p in paineis)} (as imagens dela)" if paineis else "")]
    return {"de": host, "titulo": host, "medidas": medidas}


def de_midia(item: dict, pasta: Path, trab: Path) -> dict:
    origem = Path(item["arquivo"])
    if not origem.is_file():
        raise RuntimeError("o WhatsApp do Mac não baixou o arquivo (abrir o grupo no Mac e tocar na mídia)")
    if item["origem"] == "imagem":
        destino = pasta / f"imagem{origem.suffix.lower() or '.jpg'}"
        shutil.copy2(origem, destino)
        return {"de": "grupo", "titulo": "imagem do grupo", "medidas": [medir_imagem(destino) + f" · `{destino.name}`"]}
    copia = trab / f"video{origem.suffix.lower() or '.mp4'}"
    shutil.copy2(origem, copia)
    return {"de": "grupo", "titulo": "vídeo do grupo", "medidas": medir_video(copia, pasta)}


# ---------------------------------------------------------------- ficha e índice

def proximo_numero() -> int:
    if not INDICE.exists():
        return 1
    numeros = [int(m[1]) for m in re.finditer(r"^\|\s*(\d+)\s*\|", INDICE.read_text(), re.M)]
    return max(numeros, default=0) + 1


def gravar_ficha(pasta: Path, classe: str, url: str, item: dict, r: dict) -> None:
    quando = dt.datetime.fromisoformat(item["quando"]).strftime("%d/%m/%Y") if item.get("quando") else dt.date.today().strftime("%d/%m/%Y")
    nota = re.sub(r"https?://\S+", "", item.get("texto") or "").strip()
    linhas = [
        "<!-- referência do banco · estado: a analisar -->",
        f"# {r['titulo']}", "",
        f"- **Tipo:** {LEGIVEL.get(classe, classe)} · **de:** {r['de']} · **chegou:** {quando}"
        + (" no grupo" if item.get("id") else " no chat"),
        *([f"- **Link:** {url}"] if url else []),
        f"- **O que ele escreveu junto:** {('“' + nota[:400] + '”') if nota else '—'}",
        "- **Marca:** a definir · **Pra quê:** a definir (layout, gancho, edição, motion, thumb, tema)", "",
        "## Medidas (o script, sem IA)", "",
        *[f"- {m}" for m in r["medidas"] if m],
        *([f"- Aviso: {r['aviso']}"] if r.get("aviso") else []), "",
        "## A arquitetura (o que faz chamar atenção)", "",
        "_a analisar: o Claude preenche pelo `../COMO-LER.md`_", "",
    ]
    (pasta / "ref.md").write_text("\n".join(linhas))
    if not INDICE.exists():
        INDICE.write_text(CABECALHO)
    data = dt.datetime.fromisoformat(item["quando"]).strftime("%d/%m") if item.get("quando") else dt.date.today().strftime("%d/%m")
    linha = (f"| {proximo_numero()} | {data} | {LEGIVEL.get(classe, classe)} | {r['de'].replace('|', '/')} | "
             f"_a analisar_ | a definir | a analisar | [{pasta.name}]({pasta.name}/ref.md) |\n")
    with INDICE.open("a") as f:
        f.write(linha)


def processar(classe: str, url: str, item: dict, estado: dict) -> str:
    """Uma referência inteira. Devolve a linha que o terminal mostra."""
    data = (item.get("quando") or dt.date.today().isoformat())[:10]
    if classe in ("imagem", "video"):
        nome = f"{data}-{ROTULO[classe]}-{item['id']}"
    else:
        alvo = re.search(r"(?:instagram\.com/(?:stories/)?|youtube\.com/|/(?:p|reels?|tv|shorts)/|v=|youtu\.be/)([@A-Za-z0-9._-]+)", url)
        nome = f"{data}-{ROTULO.get(classe, 'ref')}-{slug(alvo[1] if alvo else urllib.parse.urlsplit(url).netloc)}"
    pasta = BANCO / nome
    trab = temp() / nome
    pasta.mkdir(parents=True, exist_ok=True)
    trab.mkdir(parents=True, exist_ok=True)
    try:
        if classe in ("imagem", "video"):
            r = de_midia(item, pasta, trab)
        elif classe.startswith("ig_"):
            r = de_instagram(classe, url, pasta, trab)
        elif classe in ("yt_video", "tiktok"):
            r = de_video_web(classe, url, pasta, trab)
        elif classe == "yt_canal":
            r = de_canal(url, pasta)
        else:
            r = de_pagina(url, pasta)
        gravar_ficha(pasta, classe, url, item, r)
        return f"#{proximo_numero() - 1} {LEGIVEL.get(classe, classe)} · {r['de']} → {pasta.relative_to(RAIZ)}"
    except Exception:
        if not any(pasta.iterdir()):
            pasta.rmdir()
        raise
    finally:
        shutil.rmtree(trab, ignore_errors=True)


def pendentes(entrada: dict, estado: dict) -> list[tuple[str, str, str, dict]]:
    """(chave, classe, url, item) de cada referência que ainda não entrou no banco."""
    feitos, saida = estado.setdefault("feitos", {}), []
    for item in entrada.get("itens", []):
        if not item.get("referencia"):
            continue
        if item["origem"] in ("imagem", "video"):
            saida.append((f"midia:{item['id']}", item["origem"], "", item))
            continue
        forcado = "#ref" in (item.get("texto") or "").casefold()
        for link in item.get("links", []):
            classe = link["classe"]
            if classe in ROTULO and (classe not in ("site", "x") or forcado):
                saida.append((link["url"].split("?igsh=")[0].rstrip("/"), classe, link["url"], item))
    return [p for p in saida if p[0] not in feitos]


def coletar(a: argparse.Namespace) -> None:
    uv = ferramenta("uv")
    r = rodar([uv, "run", "--quiet", "--script", RADAR, "rodar", "--so-entrada"], timeout=600)
    if r.returncode != 0:
        print("radar: " + ((r.stderr or r.stdout).strip().splitlines() or ["falhou"])[-1])
    entrada = ler_json(ENTRADA, {})
    estado = ler_json(ESTADO, {})
    lista = pendentes(entrada, estado)
    if not lista:
        print("banco: nada novo no grupo")
        return
    falhas = estado.setdefault("falhas", {})
    for chave, classe, url, item in lista[:a.limite]:
        try:
            print(processar(classe, url, item, estado))
            estado["feitos"][chave] = dt.datetime.now().isoformat(timespec="minutes")
            falhas.pop(chave, None)
        except Exception as erro:
            n = falhas.get(chave, 0) + 1
            falhas[chave] = n
            motivo = str(erro).splitlines()[0][:160] if str(erro) else type(erro).__name__
            print(f"não entrou ({n}/{TENTATIVAS}): {url or chave} · {motivo}")
            if n >= TENTATIVAS:
                estado["feitos"][chave] = f"desistiu: {motivo}"
        ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=1))
    if len(lista) > a.limite:
        print(f"ficaram {len(lista) - a.limite} pra próxima rodada")


def url_na_mao(a: argparse.Namespace) -> None:
    import importlib.util
    spec = importlib.util.spec_from_file_location("radar", RADAR)
    if sys.version_info < (3, 11):  # o radar usa tomllib: aqui só preciso da classificação
        classe = next((nome for nome, padrao in [
            ("ig_reel", r"instagram\.com/(?:[^/?#]+/)?(?:reel|reels|tv)/"), ("ig_post", r"instagram\.com/(?:[^/?#]+/)?p/"),
            ("ig_story", r"instagram\.com/stories/"), ("ig_perfil", r"instagram\.com/[A-Za-z0-9._]+/?(?:[?#]|$)"),
            ("yt_video", r"youtube\.com/(?:watch|shorts/|live/)|youtu\.be/"), ("yt_canal", r"youtube\.com/(?:@|channel/|c/|user/)"),
            ("tiktok", r"tiktok\.com/"), ("pinterest", r"pin\.it/|pinterest\.[a-z.]+/pin/"), ("behance", r"behance\.net/"),
            ("dribbble", r"dribbble\.com/")] if re.search(padrao, a.link)), "site")
    else:
        radar = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(radar)
        classe = radar.classificar(a.link)
    estado = ler_json(ESTADO, {})
    item = {"quando": dt.datetime.now().astimezone().isoformat(), "texto": a.nota or "", "origem": "texto"}
    print(processar(classe, a.link, item, estado))
    estado.setdefault("feitos", {})[a.link.split("?igsh=")[0].rstrip("/")] = dt.datetime.now().isoformat(timespec="minutes")
    ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=1))


def mostrar_estado(_: argparse.Namespace) -> None:
    if not INDICE.exists():
        print("banco: vazio")
        return
    linhas = [l for l in INDICE.read_text().splitlines() if re.match(r"^\|\s*\d+\s*\|", l)]
    a_analisar = sum(1 for l in linhas if "| a analisar |" in l)
    pendente = len(pendentes(ler_json(ENTRADA, {}), ler_json(ESTADO, {})))
    print(f"banco: {len(linhas)} referências · {a_analisar} a analisar"
          + (f" · {pendente} no grupo esperando a coleta" if pendente else ""))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="comando", required=True)
    c = sub.add_parser("coletar", help="o que chegou no grupo")
    c.add_argument("--limite", type=int, default=10)
    c.set_defaults(funcao=coletar)
    u = sub.add_parser("url", help="uma referência na mão")
    u.add_argument("link")
    u.add_argument("--nota", help="o que ele disse que gostou")
    u.set_defaults(funcao=url_na_mao)
    sub.add_parser("estado", help="quantas a analisar").set_defaults(funcao=mostrar_estado)
    a = ap.parse_args()
    BANCO.mkdir(parents=True, exist_ok=True)
    a.funcao(a)


if __name__ == "__main__":
    main()
