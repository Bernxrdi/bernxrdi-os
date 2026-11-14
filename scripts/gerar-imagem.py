#!/usr/bin/env python3
"""Gera imagem no próprio Mac (mflux, na GPU do Apple Silicon): sem chave, sem conta, sem custo por imagem.
Com --modelo gpt, gera na OpenAI (GPT-6 Astra chamando o GPT Image): precisa de chave e cobra por imagem.

Serve o /criativo, o /carrossel (foto IA), o /slide e a thumb do canal. Só a imagem: o texto da
peça entra depois, em HTML, na fonte da marca.

Uso:
  python3 scripts/gerar-imagem.py --prompt "..." --saida <pasta>/imagens/cena.png
         [--formato feed|story|thumb|quadrado|retrato|paisagem] [--n 3] [--seed 7 --seed 42]
         [--ref print.png --ref foto.jpg] [--modelo klein|zimage|gpt|codex] [--rascunho] [--prompt-arquivo p.txt]
  python3 scripts/gerar-imagem.py --checar     # mflux instalado? modelo baixado? memória?

Modelos (os dois Apache 2.0, uso comercial livre, baixados uma vez do Hugging Face sem login):
  klein   FLUX.2 klein 4B, 4 bits (4,6 GB). Padrão. Também edita a partir de imagem (--ref)
  zimage  Z-Image Turbo 6B, 4 bits (5,9 GB). Foto mais realista; não edita

Na nuvem (só quando pedido; robô não usa):
  gpt     GPT-6 Astra + GPT Image, com a OPENAI_API_KEY do .env da raiz (conta pessoal dele). Também edita
          (--ref). --rascunho aqui baixa a qualidade, não o tamanho. Sem seed: salva <saida>-1.png, -2...
  codex   GPT-6 Astra + gerador de imagem do Codex, pelo login do ChatGPT (sem chave, gasta o limite do
          plano). Se o login do Codex é de uma empresa, só pra trabalho dela (_memoria/ferramentas.md diz
          de quem é). Também edita (--ref). Tamanho
          aproximado (o HTML recorta); --rascunho não muda nada. Sem seed: salva <saida>-1.png, -2...

Com --n, gera as variações numa rodada só (o modelo carrega uma vez) e salva <saida>-<seed>.png.
Cada rodada deixa um <saida>.json ao lado (prompt, modelo, tamanho, seeds), pra refazer igual.
Uma geração por vez: um Mac de 8 GB trava se dividir com outra coisa pesada (voz clonada, render).
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import fcntl
import json
import mimetypes
import random
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
GPT_URL = "https://api.openai.com/v1/responses"
GPT_TEXTO = "gpt-6-astra"
GPT_IMAGEM = "gpt-image-2.5-sunburst"
BIN = Path.home() / ".local" / "bin"
CACHE = Path.home() / ".cache" / "huggingface" / "hub"
TRAVA = Path.home() / ".local" / "share" / "gerar-imagem" / "trava"

MODELOS = {
    "klein": {"cmd": "mflux-generate-flux2", "edit": "mflux-generate-flux2-edit",
              "repo": "mflux-community/flux2-klein-4b-mflux-q4", "base": "flux2-klein-4b", "passos": 4,
              "gb": 4.6},
    "zimage": {"cmd": "mflux-generate-z-image-turbo", "edit": None,
               "repo": "mflux-community/z-image-turbo-mflux-q4", "base": "z-image-turbo", "passos": 9,
               "gb": 5.9},
}
# Tamanho final e de rascunho por formato (lados múltiplos de 16). O HTML recorta pro tamanho exato.
FORMATOS = {
    "feed": ((1088, 1360), (704, 880)),        # 4:5, feed e carrossel
    "story": ((1088, 1936), (720, 1280)),      # 9:16, story e capa de reels
    "thumb": ((1280, 720), (896, 512)),        # 16:9, thumb do YouTube
    "quadrado": ((1088, 1088), (768, 768)),
    "retrato": ((1024, 1536), (704, 1056)),
    "paisagem": ((1536, 1024), (1056, 704)),
}


def sair(msg: str, codigo: int = 1) -> None:
    print(msg, file=sys.stderr)
    sys.exit(codigo)


def baixado(repo: str) -> bool:
    return any((CACHE / f"models--{repo.replace('/', '--')}" / "snapshots").glob("*/*"))


def achar(saida: Path, seed: int, destino: Path) -> Path | None:
    """Acha o que o mflux salvou pra essa seed e deixa no nome combinado."""
    if destino.exists():
        return destino
    for f in saida.parent.glob(f"{saida.stem}*_seed_{seed}{saida.suffix or '.png'}"):
        return f.rename(destino)
    return None


def ram_gb() -> float:
    try:
        return int(subprocess.check_output(["sysctl", "-n", "hw.memsize"])) / 2**30
    except Exception:
        return 8.0


def checar() -> None:
    print("mflux:", "ok" if (BIN / "mflux-generate-flux2").exists() else "falta (uv tool install mflux)")
    for nome, m in MODELOS.items():
        print(f"{nome}: " + ("baixado" if baixado(m["repo"]) else f"baixa sozinho no primeiro uso ({m['gb']} GB)"))
    livre = shutil.disk_usage(Path.home()).free / 1e9
    print(f"memória: {ram_gb():.0f} GB · disco livre: {livre:.0f} GB")
    print("gpt:", "chave ok" if chave_openai() else "falta a OPENAI_API_KEY no .env da raiz")
    codex = achar_codex()
    if codex:
        r = subprocess.run([codex, "login", "status"], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        print("codex:", (r.stdout or r.stderr).strip() or "sem resposta")
    else:
        print("codex: não instalado (extensão do Codex no VS Code)")


def chave_openai() -> str | None:
    env = RAIZ / ".env"
    if env.exists():
        for linha in env.read_text().splitlines():
            if linha.startswith("OPENAI_API_KEY="):
                return linha.split("=", 1)[1].strip().strip("'\"") or None
    return None


def medidas(a: argparse.Namespace, rascunho: bool) -> tuple[int, int]:
    if a.tamanho:
        w, h = (int(x) for x in a.tamanho.lower().split("x"))
    else:
        w, h = FORMATOS[a.formato][1 if rascunho else 0]
    if w % 16 or h % 16:
        sair("largura e altura têm que ser múltiplos de 16")
    return w, h


def pedir_gpt(chave: str, corpo: bytes) -> tuple[bytes, str | None]:
    req = urllib.request.Request(GPT_URL, data=corpo, method="POST", headers={
        "Authorization": f"Bearer {chave}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            resposta = json.load(r)
    except urllib.error.HTTPError as e:
        try:
            motivo = json.load(e)["error"]["message"]
        except Exception:
            motivo = e.reason
        sair(f"a OpenAI recusou ({e.code}): {motivo}")
    except (urllib.error.URLError, TimeoutError) as e:
        sair(f"não consegui falar com a OpenAI: {e}")
    for item in resposta.get("output", []):
        if item.get("type") == "image_generation_call" and item.get("result"):
            return base64.b64decode(item["result"]), item.get("revised_prompt")
    sair("a OpenAI respondeu sem imagem")


def gerar_gpt(a: argparse.Namespace, prompt: str) -> None:
    chave = chave_openai()
    if not chave:
        sair("falta a OPENAI_API_KEY no .env da raiz (chave da conta pessoal)")
    # O tamanho de rascunho do mflux fica abaixo do mínimo da OpenAI: aqui o rascunho é só qualidade baixa.
    w, h = medidas(a, False)
    qualidade = "low" if a.rascunho else "high"
    conteudo = [{"type": "input_text", "text": prompt}]
    for r in a.ref:
        tipo = mimetypes.guess_type(r.name)[0] or "image/png"
        dados = base64.b64encode(r.read_bytes()).decode()
        conteudo.append({"type": "input_image", "image_url": f"data:{tipo};base64,{dados}", "detail": "auto"})
    corpo = json.dumps({
        "model": GPT_TEXTO, "reasoning": {"effort": "low"},
        "input": [{"role": "user", "content": conteudo}],
        "tools": [{"type": "image_generation", "model": GPT_IMAGEM, "size": f"{w}x{h}", "quality": qualidade}],
        "tool_choice": {"type": "image_generation"},
    }).encode()

    saida = a.saida.expanduser().resolve().with_suffix(".png")
    saida.parent.mkdir(parents=True, exist_ok=True)
    n = max(1, a.n)
    destinos = [saida] if n == 1 else [saida.with_name(f"{saida.stem}-{i}.png") for i in range(1, n + 1)]
    print(f"gpt · {GPT_IMAGEM} · {w}x{h} · {qualidade} · {n} imagem(ns)", flush=True)
    inicio = time.time()
    arquivos = []
    for d in destinos:
        imagem, revisado = pedir_gpt(chave, corpo)
        d.write_bytes(imagem)
        arquivos.append({"arquivo": d.name, "prompt_revisado": revisado})
        print(d, flush=True)
    seg = time.time() - inicio
    saida.with_suffix(".json").write_text(json.dumps({
        "data": dt.datetime.now().isoformat(timespec="seconds"), "modelo": "gpt", "texto": GPT_TEXTO,
        "imagem": GPT_IMAGEM, "tamanho": f"{w}x{h}", "formato": a.formato, "rascunho": a.rascunho,
        "qualidade": qualidade, "refs": [str(r) for r in a.ref], "prompt": prompt,
        "arquivos": arquivos, "segundos": round(seg),
    }, ensure_ascii=False, indent=1))
    print(f"pronto em {seg / 60:.1f} min")


def achar_codex() -> str | None:
    # Vem dentro da extensão do VS Code, que deixa versões antigas na pasta: vale a última instalada.
    extensoes = Path.home().glob(".vscode/extensions/openai.chatgpt-*/bin/macos-aarch64/codex")
    achados = sorted(extensoes, key=lambda p: p.stat().st_mtime)
    return shutil.which("codex") or (str(achados[-1]) if achados else None)


def pedir_codex(codex: str, prompt: str, refs: list[Path], destino: Path) -> None:
    with tempfile.TemporaryDirectory() as pasta:
        pedido = (f"Use the built-in image generation tool to create this image: {prompt}\n\n"
                  "Then copy the generated image file to ./saida.png in the current directory. Do nothing else.")
        args = [codex, "exec", "-C", str(Path(pasta).resolve()), "--skip-git-repo-check", "--ephemeral",
                "-s", "workspace-write", "-m", GPT_TEXTO, "-c", 'model_reasoning_effort="low"', pedido]
        for r in refs:
            args += ["-i", str(r.resolve())]
        try:
            r = subprocess.run(args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                               text=True, timeout=600)
        except subprocess.TimeoutExpired:
            sair("o Codex passou de 10 min sem terminar")
        if r.returncode != 0:
            fim = [l for l in r.stdout.splitlines() if l.strip()][-3:]
            sair("o Codex falhou: " + " | ".join(fim))
        gerada = Path(pasta) / "saida.png"
        if not gerada.exists():
            sair("o Codex terminou sem salvar a imagem")
        shutil.move(str(gerada), destino)


def gerar_codex(a: argparse.Namespace, prompt: str) -> None:
    codex = achar_codex()
    if not codex:
        sair("não achei o Codex: instalar a extensão dele no VS Code e entrar com a conta")
    w, h = medidas(a, False)
    pedido = f"{prompt}\n\nTarget size: {w}x{h} pixels, keeping this aspect ratio."
    saida = a.saida.expanduser().resolve().with_suffix(".png")
    saida.parent.mkdir(parents=True, exist_ok=True)
    n = max(1, a.n)
    destinos = [saida] if n == 1 else [saida.with_name(f"{saida.stem}-{i}.png") for i in range(1, n + 1)]
    print(f"codex · {GPT_TEXTO} · {w}x{h} · {n} imagem(ns)", flush=True)
    inicio = time.time()
    for d in destinos:
        pedir_codex(codex, pedido, a.ref, d)
        print(d, flush=True)
    seg = time.time() - inicio
    saida.with_suffix(".json").write_text(json.dumps({
        "data": dt.datetime.now().isoformat(timespec="seconds"), "modelo": "codex", "texto": GPT_TEXTO,
        "tamanho": f"{w}x{h}", "formato": a.formato, "refs": [str(r) for r in a.ref], "prompt": prompt,
        "arquivos": [{"arquivo": d.name} for d in destinos], "segundos": round(seg),
    }, ensure_ascii=False, indent=1))
    print(f"pronto em {seg / 60:.1f} min")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--prompt")
    ap.add_argument("--prompt-arquivo", type=Path)
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--formato", choices=FORMATOS, default="feed")
    ap.add_argument("--tamanho", help="WxH explícito, lados múltiplos de 16 (passa por cima do --formato)")
    ap.add_argument("--rascunho", action="store_true", help="tamanho menor, sai mais rápido")
    ap.add_argument("--n", type=int, default=1)
    ap.add_argument("--seed", type=int, action="append", default=[])
    ap.add_argument("--modelo", choices=[*MODELOS, "gpt", "codex"], default="klein")
    ap.add_argument("--passos", type=int)
    ap.add_argument("--ref", type=Path, action="append", default=[], help="imagem de partida (repete; klein, gpt ou codex)")
    ap.add_argument("--checar", action="store_true")
    a = ap.parse_args()

    if a.checar:
        return checar()
    prompt = a.prompt or (a.prompt_arquivo.read_text().strip() if a.prompt_arquivo else None)
    if not prompt or not a.saida:
        sair("passe --prompt (ou --prompt-arquivo) e --saida")
    for r in a.ref:
        if not r.exists():
            sair(f"não achei a referência {r}")
    if a.modelo == "gpt":
        return gerar_gpt(a, prompt)
    if a.modelo == "codex":
        return gerar_codex(a, prompt)
    m = MODELOS[a.modelo]
    if a.ref and not m["edit"]:
        sair("só o klein edita a partir de imagem: use --modelo klein")
    cmd = BIN / (m["edit"] if a.ref else m["cmd"])
    if not cmd.exists():
        sair(f"falta o mflux ({cmd.name}): uv tool install mflux")

    w, h = medidas(a, a.rascunho)
    seeds = a.seed or [random.randint(1, 999_999) for _ in range(max(1, a.n))]
    saida = a.saida.expanduser().resolve()
    saida.parent.mkdir(parents=True, exist_ok=True)
    ext = saida.suffix or ".png"
    # Com várias seeds, o mflux salva <nome>_seed_<seed>.png; depois renomeia pra <nome>-<seed>.png.
    destinos = [saida] if len(seeds) == 1 else [saida.with_name(f"{saida.stem}-{s}{ext}") for s in seeds]

    TRAVA.parent.mkdir(parents=True, exist_ok=True)
    trava = TRAVA.open("w")
    try:
        fcntl.flock(trava, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sair("já tem uma imagem sendo gerada neste Mac; esperar terminar (8 GB não aguenta duas)")

    args = [str(cmd), "--model", m["repo"], "--base-model", m["base"], "--prompt", prompt,
            "--width", str(w), "--height", str(h), "--steps", str(a.passos or m["passos"]),
            "--output", str(saida), "--seed", *map(str, seeds)]
    if a.ref:
        args += ["--image-paths", *map(str, a.ref)]
    if ram_gb() <= 16:
        args.append("--low-ram")

    aviso = "" if baixado(m["repo"]) else f" · primeiro uso: baixa o modelo ({m['gb']} GB)"
    print(f"{a.modelo} · {w}x{h} · {len(seeds)} imagem(ns) · seeds {', '.join(map(str, seeds))}{aviso}",
          flush=True)
    inicio = time.time()
    with tempfile.TemporaryFile("w+") as log:
        r = subprocess.run(args, stdout=log, stderr=subprocess.STDOUT)
        if r.returncode != 0:
            log.seek(0)
            fim = [l for l in log.read().replace("\r", "\n").splitlines() if l.strip()][-3:]
            sair("o mflux falhou: " + " | ".join(fim))
    seg = time.time() - inicio

    arquivos = [achar(saida, s, d) for s, d in zip(seeds, destinos)]
    if None in arquivos:
        sair("o mflux terminou sem salvar a imagem (memória cheia? ver --checar e fechar o que pesa)")
    saida.with_suffix(".json").write_text(json.dumps({
        "data": dt.datetime.now().isoformat(timespec="seconds"), "modelo": a.modelo, "repo": m["repo"],
        "tamanho": f"{w}x{h}", "formato": a.formato, "rascunho": a.rascunho, "passos": a.passos or m["passos"],
        "refs": [str(r) for r in a.ref], "prompt": prompt,
        "arquivos": [{"arquivo": f.name, "seed": s} for f, s in zip(arquivos, seeds)],
        "segundos": round(seg),
    }, ensure_ascii=False, indent=1))
    for f in arquivos:
        print(f)
    print(f"pronto em {seg / 60:.1f} min")


if __name__ == "__main__":
    main()
