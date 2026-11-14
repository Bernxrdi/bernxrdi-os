---
name: voz
description: >
  Melhora a voz dos vídeos da marca pessoal como o "melhorar voz" do CapCut: o Sidon (código aberto,
  MIT, roda local no Mac) tira o ruído e o eco da sala e devolve a voz limpa em 48 kHz; depois só
  corpo e volume. Mede antes e depois sem ouvir (nota DNSMOS de voz, fundo e geral) e confere que
  continua sendo a voz dele e as mesmas palavras. Use quando ele chamar /voz, ou disser "melhora a
  voz", "a voz tá ruim", "tira o eco", "tira o ruído", "voz de estúdio", "melhorar voz do CapCut",
  "o áudio tá com barulho". Os reels já passam por ela no fim (scripts/reel/finalizar.py).
---

# /voz · a voz limpa, como o "melhorar voz" do CapCut

Pra voz de reel fraca (sala com eco e ruído perto de −35 dB), algo parecido com o CapCut, achado em
repositório confiável do GitHub. A pesquisa comparou Sidon, DeepFilterNet, MossFormer2,
resemble-enhance, VoiceFixer, ClearerVoice e LavaSR (licença do código e dos pesos, Mac M1, o que cada
um tira). Ficou o **Sidon** (github.com/sarulab-speech/Sidon, código e pesos MIT, treinado também com
português): é o único dos livres pra uso comercial que tira ruído **e eco** e refaz a banda, como o
Adobe Podcast.

## O que precisa estar instalado (local e grátis, em `~/.local/share/voz/`)
Não vem no pacote: instala uma vez, com o sim dele (`_memoria/ferramentas.md`, a tabela do Mac).
Enquanto não tem, o `finalizar.py` usa a cadeia antiga e avisa.
- `sidon/` + `sidon.py`: a restauração (CPU, uns 3 s por segundo de áudio no M1; o modelo, ~1 GB, fica
  no cache do Hugging Face). Uso: `~/.local/share/voz/sidon/bin/python ~/.local/share/voz/sidon.py entrada.wav saida.wav`
- `mlxa/`: o `mlx-audio` com o DeepFilterNet (só ruído, 9 s pra 15 s): reserva, se o Sidon falhar
- `nota/` + `nota.py`: DNSMOS (Microsoft, pelo `speechmos`): voz, fundo e geral, de 1 a 5
- `semelhanca.py` (roda no `~/.local/share/voz-clone/.venv`): semelhança com um trecho real dele
  (VoiceEncoder do Chatterbox), a amostra em `~/.local/share/voz-clone/<dono>/` (nasce quando ele grava
  a amostra). Real × real dá perto de 0,82

## O teste que decidiu (um reel de 15 s gravado em sala com eco)
| versão | voz | fundo | geral | semelhança |
|---|---|---|---|---|
| original | 3,14 | 2,27 | 2,05 | 0,824 |
| cadeia antiga (ffmpeg arnndn) | 3,01 | 2,96 | 2,22 | 0,825 |
| DeepFilterNet | 3,18 | 3,70 | 2,77 | 0,819 |
| **Sidon** | **3,68** | **4,14** | **3,42** | 0,815 |
O Whisper leu as mesmas palavras na versão do Sidon.

## Passo a passo
1. Extrair a voz: `ffmpeg -i video.mp4 -vn -ac 1 -ar 48000 -c:a pcm_s16le entrada.wav`
2. Sidon (acima). Depois, só corpo e controle: `highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=150:makeup=2`
   (o equalizador e o redutor de ruído antigos não entram: derrubam a nota)
3. **Conferir antes de usar** (o Sidon refaz a voz e pode mudar o timbre ou inventar som):
   - `nota.py` antes e depois: o geral tem que subir
   - `semelhanca.py`: não pode cair mais que uns 0,03 em relação ao original
   - Whisper na saída: as mesmas palavras
4. −14 LUFS no fim (`loudnorm=I=-14:TP=-1.5:LRA=11`).

Nos reels isso já é automático: `marketing/youtube/scripts/reel/finalizar.py` (função `voz_limpa`) usa o
Sidon e cai pra cadeia antiga se ele falhar, avisando. Episódio do canal: mesmo caminho no áudio da versão.

## Regras
- Ele ouve no celular antes de publicar: nota boa não substitui o ouvido dele.
- Voz que não soar como ele (semelhança caindo, timbre metálico): voltar pro DeepFilterNet, que só tira ruído.
- Gravar melhor ajuda mais que qualquer modelo: celular mais perto da boca, sala com cortina ou tapete.
  iPhone 16 ou mais novo tem no app Fotos "Mixagem de áudio > Estúdio", de graça.
- Outras ferramentas só com licença de uso comercial no código **e** nos pesos (fora: denoiser da Meta,
  RE-USE da NVIDIA, SGMSE 48k, LLaSE-G1).
