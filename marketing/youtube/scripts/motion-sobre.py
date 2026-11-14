#!/usr/bin/env python3
"""Um motion do motor próprio por cima de um trecho do vídeo dele, como cartela do plano (ex.: a abertura
do canal, irmã do fim). Generaliza o scripts/inscreva.py.

Renderiza templates/motion/<modelo>.html com fundo transparente (render.mjs --alfa), pega o trecho do bruto, desfoca
aos poucos, aplica a cor do plano ("acabamento"), cola o motion e os sons (<modelo>.sons.json) e grava
~/Movies/<o @ dele>/<ep>/trabalho/cartelas/<nome>.mov. No plano: {"cartela": "<nome>"}.
O __NOME__ e o __ARROBA__ do modelo são os do canal.py (a linha "**@ principal:**" de
marketing/estrategia-conteudo.md, ou do _memoria/empresa.md).

Uso: python3 marketing/youtube/scripts/motion-sobre.py <ep> <modelo> <nome> <clipe do bruto> <início em s>
        [--arquivo origem:destino ...]   (origem a partir de marketing/youtube/; ex.: ../../identidade/fotos/perfil.png:assets/perfil.png)
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
CANAL = RAIZ / "marketing" / "youtube"
MOTION = CANAL / "templates" / "motion"
BIN = Path.home() / ".local" / "bin"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import canal  # noqa: E402  (a pasta dos vídeos e o node vêm de lá)

NODE = Path(canal.node_e_playwright()[0]).parent


def rodar(cmd, **kw):
    r = subprocess.run([str(x) for x in cmd], capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.exit(f"falhou: {' '.join(str(x) for x in cmd[:6])}\n{(r.stdout + r.stderr)[-2000:]}")
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep"); ap.add_argument("modelo"); ap.add_argument("nome"); ap.add_argument("clipe"); ap.add_argument("ini", type=float)
    ap.add_argument("--arquivo", action="append", default=[])
    a = ap.parse_args()
    plano = json.loads((CANAL / "episodios" / a.ep / "plano-de-edicao.json").read_text())
    W, H, fps = plano["saida"]["largura"], plano["saida"]["altura"], plano["saida"].get("fps", 30)
    pasta = canal.videos() / a.ep / "trabalho" / "cartelas"
    proj = pasta / a.nome
    (proj / "fontes").mkdir(parents=True, exist_ok=True)
    (proj / "index.html").write_text((MOTION / f"{a.modelo}.html").read_text()
                                     .replace("__NOME__", canal.NOME).replace("__ARROBA__", f"@{canal.ARROBA}"))
    shutil.copy(MOTION / "motor" / "motion.js", proj / "motion.js")
    for f in (CANAL / "templates" / "fontes").glob("Manrope-*.ttf"):
        shutil.copy(f, proj / "fontes" / f.name)
    for par in a.arquivo:
        origem, destino = par.split(":", 1)
        (proj / destino).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(CANAL / origem, proj / destino)
    pw = sorted(Path.home().glob(".npm/_npx/*/node_modules/playwright-core"))[0]
    env = {**os.environ, "PATH": f"{NODE}:{BIN}:{os.environ.get('PATH', '')}", "PLAYWRIGHT_CORE": str(pw)}
    rodar([NODE / "node", MOTION / "motor" / "render.mjs", "--formato", "16x9-4k" if W >= 3840 else "16x9",
           "--fps", fps, "--sub", "1", "--alfa", "--out", proj / "motion.mov"], cwd=proj, env=env)
    dur = float(rodar([BIN / "ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                       proj / "motion.mov"]).stdout.strip())
    sons = MOTION / f"{a.modelo}.sons.json"
    if sons.exists():
        rodar([NODE / "node", MOTION / "motor" / "sfx.mjs", sons, proj / "sfx.wav"], cwd=proj, env=env)
        audio = ["-i", proj / "sfx.wav"]
    else:
        audio = ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
    cor = plano.get("acabamento") or "null"
    k = "min(T/0.45,1)"
    fc = (f"[0:v]fps={fps},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,{cor},"
          f"split[a][b];[b]gblur=sigma={24 * W / 1920:.0f}[bb];[a][bb]blend=all_expr='A*(1-{k})+B*{k}'[f];"
          f"[1:v]format=yuva444p10le[m];[f][m]overlay=format=auto,fade=t=in:st=0:d=0.2,format=yuv420p[v];"
          f"[2:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{dur}[s]")
    rodar([BIN / "ffmpeg", "-v", "error", "-y", "-ss", a.ini, "-t", dur, "-i",
           canal.videos() / a.ep / "bruto" / a.clipe, "-i", proj / "motion.mov", *audio,
           "-filter_complex", fc, "-map", "[v]", "-map", "[s]", "-c:v", "hevc_videotoolbox",
           "-b:v", "20M" if W >= 3840 else "8M", "-tag:v", "hvc1", "-c:a", "pcm_s16le", "-t", dur, pasta / f"{a.nome}.mov"])
    shutil.rmtree(proj, ignore_errors=True)
    print(pasta / f"{a.nome}.mov", f"({dur:.1f} s)")


if __name__ == "__main__":
    main()
