<!-- quem alimenta: a instalação dos extras semeia; o /atualizar quando chega ferramenta, acesso ou "não alcanço isso". Ler antes de dizer "não consigo". -->
# Ferramentas

> O que ele usa e como o Claude alcança cada uma. Conta da empresa e conta pessoal não se misturam:
> a linha diz de quem é. Estado "a conferir" até o `scripts/conferir-mac.sh` olhar.

**De quem é este Claude e os conectores:** (a instalação dos extras pergunta: pessoal ou da empresa)

| ferramenta | pra que serve | como o Claude alcança | estado | última checagem |
|---|---|---|---|---|
| GitHub (pessoal) | só código do site de cada produto (o workspace não sobe) | CLI (`git`, `gh`) | a conferir | |

## O Mac (o que as skills e os robôs usam)

| ferramenta | quem usa | como instala | estado |
|---|---|---|---|
| uv | todos os scripts (`uv run --script`) | `curl -LsSf https://astral.sh/uv/install.sh \| sh` | a conferir |
| Node (pelo nvm) + Playwright + Chromium | `/carrossel`, `/slide`, `/criativo`, render de peça | nvm, depois `npx playwright install chromium` | a conferir |
| ffmpeg e ffprobe | vídeo: `/editar-episodio`, `/multiplicar`, `/motion`, `/voz` | build estático pra Apple Silicon em `~/.local/bin` | a conferir |
| mlx-whisper | transcrição dos vídeos | `uv tool install mlx-whisper` | a conferir |
| mflux | imagem gerada no Mac (`scripts/gerar-imagem.py`), sem chave e sem custo | `uv tool install mflux` | a conferir |
| yt-dlp e auto-editor | baixar referência, cortar silêncio | `uv tool install yt-dlp` · `uv tool install auto-editor` | a conferir |
| HyperFrames | `/motion` (vídeo com animação) | plugin do Claude Code `hyperframes@hyperframes` | a conferir |
| Visão do Mac (`canal-visao`) | escolher quadro, ler texto na tela | `swiftc` de `marketing/youtube/scripts/visao.swift` pra `~/.local/bin` | a conferir |
| fonttools | logo em SVG com a letra em contorno | `pip3 install --user fonttools` | a conferir |

## Os sete assuntos

| assunto | onde mora | o Claude alcança? |
|---|---|---|
| mensagem com cliente | | |
| tarefa e prazo | | |
| email | | |
| agenda | | |
| dinheiro entrando e saindo | | |
| ficha do cliente | | |
| reunião | | |
