# Contexto · canal do YouTube

> O que foi combinado sobre o canal. Em branco até a primeira conversa sobre ele (a instalação dos extras, `INSTALAR.md`,
> semeia o escopo; cada combinado novo entra datado em "O que foi combinado").

## Escopo
Canal da marca pessoal (o @ dele na linha `**@ principal:**` de `marketing/estrategia-conteudo.md`): *(o que ele mostra: rotina, trabalho,
treino, as ideias dele...)*. **Um vídeo por semana, no máximo.** Cada vídeo longo vira a semana do
Instagram (cortes, carrossel, story). Se a semana não comportar, o canal fica quinzenal e o fluxo
não muda.

## O que ele tem
- **Grava com:** *(o celular ou a câmera)*
- **Edita em:** *(o Mac: chip, memória, espaço livre)*. O que falta instalar: `scripts/conferir-mac.sh`
- **Redes:** *(YouTube, Instagram; seguidores só se ele souber)*
- **Paga:** *(o que ele já assina e serve pro canal)*
- **Tom de voz:** `_memoria/preferencias.md`; a fala no vídeo, em "Na fala" (nasce na primeira gravação)

## O que já vem combinado (padrão do sistema)
- **Edição:** o Claude entrega o definitivo em MP4 (ffmpeg, Whisper, quadros como imagem); ele
  assiste e ajusta por texto. DaVinci Resolve só se a v1 vier fraca. O Claude não assiste vídeo nem
  ouve: nas falas o corte é por palavra e silêncio; nas cenas de rotina é por amostra de quadros
- **Sem roteiro.** Ele grava solto durante a semana, falando pra câmera, e manda as ideias no chat,
  no grupo ou no Notas. O fio, o gancho e a frase-soco saem da edição
- **Gravar em 4K:** o vertical sai de dentro do quadro horizontal (1215 px de largura em 4K contra
  608 em 1080p)
- **Vídeo em `~/Movies/<o @ dele>/`**, fora do workspace. Bruto apagado na aprovação. Cortes do
  Instagram em pasta própria
- **YouTube:** o Claude monta o pacote (vídeo, título, descrição, tags, thumbs) e ele sobe à mão no
  Studio. A API própria trava o vídeo como privado até uma auditoria do Google
- **Instagram:** pela API oficial (`/publicar-instagram`). Exige conta Profissional. Reels pela API
  vai até 90 s
- **Motion pelo HyperFrames ou pelo motor próprio** (`/motion`): com o corte pronto, de 3 a 6
  animações no tempo da fala, na marca dele. Cada cartela renderiza sozinha com fundo transparente e
  o ffmpeg cola por cima da versão (só os trechos animados passam pelo Chrome: cabe num M1 de 8 GB)
- **Tudo que é manual dele fica pra depois; o que o Claude consegue fazer, faz agora**

## O que foi combinado
*(Uma linha por combinado: `AAAA-MM-DD · o que ficou`.)*

## Ferramentas
- **No Mac, em `~/.local/bin`, sem senha e sem Homebrew:** uv, ffmpeg e ffprobe (build estático pra
  Apple Silicon), mlx-whisper (modelo large-v3-turbo, roda na GPU), yt-dlp, auto-editor (reserva),
  `canal-visao` (compilado do `scripts/visao.swift`), Playwright pelo npx. Como instalar:
  `_memoria/ferramentas.md` (O Mac)
- **Escolhas da construção:** mlx-whisper no lugar do whisper.cpp (dispensa compilar e dá o tempo de
  cada palavra mais preciso); silêncio pelo ffmpeg (silencedetect) cruzado com a transcrição no lugar
  do auto-editor (só corta onde não tem palavra e o áudio está mudo)
- **HyperFrames:** plugin do Claude Code (`hyperframes@hyperframes`, escopo do usuário, Apache 2.0,
  sem conta, telemetria desligada). Usa o Node do nvm, o ffmpeg de `~/.local/bin` e o Chrome do Mac
- **Reserva:** DaVinci Resolve (instalar é com ele) e exportar a linha do tempo pra ele
- **Depois, grátis com conta pessoal:** Remotion (grátis pra pessoa física), Cloudflare Pages
- **Não entram (pagos ou sobrando):** Post for Me, Whisper API, DALL-E, FAL; Telegram (o bot só
  guarda mensagem 24 h)

## Custo
Zero por mês. Qualquer coisa paga só com o ok dele.
