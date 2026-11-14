#!/bin/bash
# O que este Mac tem e o que falta, ferramenta por ferramenta da tabela "O Mac" do _memoria/ferramentas.md,
# com o comando de instalar do que falta. Só olha: não instala nada.
# Uso: scripts/conferir-mac.sh

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BIN="$HOME/.local/bin"
faltam=0

tem() { command -v "$1" >/dev/null 2>&1 || [ -x "$BIN/$1" ]; }
ok() { printf '  ok     %s\n' "$1"; }
falta() { printf '  falta  %s · %s\n' "$1" "$2"; faltam=$((faltam + 1)); }

echo "O Mac ($(sw_vers -productVersion 2>/dev/null || echo '?'), $(uname -m))"

tem uv && ok "uv" || falta "uv" "curl -LsSf https://astral.sh/uv/install.sh | sh"

node=$(ls -d "$HOME"/.nvm/versions/node/v*/bin/node 2>/dev/null | tail -1)
[ -n "$node" ] || node=$(command -v node 2>/dev/null)
if [ -n "$node" ]; then ok "Node ($("$node" --version 2>/dev/null))"
else falta "Node (pelo nvm)" "curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash, abrir outro terminal, nvm install --lts"
fi
if ls -d "$HOME"/.npm/_npx/*/node_modules/playwright-core >/dev/null 2>&1 \
   && ls -d "$HOME"/Library/Caches/ms-playwright/chromium* >/dev/null 2>&1; then ok "Playwright + Chromium"
else falta "Playwright + Chromium" "npx playwright install chromium (depois do Node)"
fi

if tem ffmpeg && tem ffprobe; then ok "ffmpeg e ffprobe"
else falta "ffmpeg e ffprobe" "baixar os dois em ffmpeg.martin-riedl.de (macOS, arm64), descompactar em ~/.local/bin"
fi

tem mlx_whisper && ok "mlx-whisper" || falta "mlx-whisper" "uv tool install mlx-whisper"
tem mflux-generate-flux2 && ok "mflux" || falta "mflux" "uv tool install mflux"
tem yt-dlp && ok "yt-dlp" || falta "yt-dlp" "uv tool install yt-dlp"
tem auto-editor && ok "auto-editor" || falta "auto-editor" "uv tool install auto-editor"

if grep -q '"hyperframes@hyperframes"' "$HOME/.claude/plugins/installed_plugins.json" 2>/dev/null; then ok "HyperFrames"
else falta "HyperFrames" "claude plugin marketplace add heygen-com/hyperframes && claude plugin install hyperframes@hyperframes"
fi

if tem canal-visao; then ok "Visão do Mac (canal-visao)"
elif tem swiftc; then falta "Visão do Mac (canal-visao)" "swiftc -O \"$RAIZ/marketing/youtube/scripts/visao.swift\" -o ~/.local/bin/canal-visao"
else falta "Visão do Mac (canal-visao)" "xcode-select --install, depois: swiftc -O marketing/youtube/scripts/visao.swift -o ~/.local/bin/canal-visao"
fi

python3 -c "import fontTools" >/dev/null 2>&1 && ok "fonttools" || falta "fonttools" "pip3 install --user fonttools"

case ":$PATH:" in
  *":$BIN:"*) ;;
  *) echo "  aviso  ~/.local/bin fora do PATH: echo 'export PATH=\"\$HOME/.local/bin:\$PATH\"' >> ~/.zshrc" ;;
esac

if [ "$faltam" -eq 0 ]; then echo "Tudo instalado."
else echo "Faltam $faltam. Nada foi instalado: cada um só com o sim dele."
fi
