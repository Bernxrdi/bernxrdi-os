#!/usr/bin/env python3
"""Renderiza as peças de um HTML em PNG, cada uma no tamanho dela (Playwright do cache do npx).

Uso:
  python3 scripts/render.py <peca.html> [--seletor "[data-peca]"] [--saida <pasta>] [--prefixo slide]

No HTML, cada peça é um elemento com tamanho fixo e nome:
  <section data-peca="feed" style="width:1080px;height:1350px">...</section>
  <section data-peca="story" style="width:1080px;height:1920px">...</section>
vira feed.png e story.png. Sem data-peca, o nome é <prefixo>-01.png, -02... (ex.: --seletor .slide).
Saída padrão: a pasta do HTML.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(AQUI))
from referencias import node_e_playwright, sair  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html", type=Path)
    ap.add_argument("--seletor", default="[data-peca]")
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--prefixo", default="peca")
    a = ap.parse_args()

    html = a.html.expanduser().resolve()
    if not html.exists():
        sair(f"não achei {html}")
    saida = (a.saida or html.parent).expanduser().resolve()
    saida.mkdir(parents=True, exist_ok=True)
    node, core = node_e_playwright()
    r = subprocess.run([node, str(AQUI / "render.mjs"), str(html), a.seletor, str(saida), a.prefixo],
                       env={**os.environ, "PLAYWRIGHT_CORE": core}, capture_output=True, text=True)
    if r.returncode != 0:
        sair("o render falhou: " + (r.stderr.strip().splitlines() or ["sem detalhe"])[-1])
    print(r.stdout.strip())


if __name__ == "__main__":
    main()
