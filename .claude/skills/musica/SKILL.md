---
name: musica
description: >
  Música dos reels e vídeos da marca pessoal (e dos produtos): pesquisa o que está em alta no Reels pro
  assunto do vídeo (vendas, atendimento, produtividade...), diz qual áudio pôr pelo app do Instagram e
  em que volume e, quando ele quer a música dentro do arquivo, baixa de fonte liberada (Mixkit,
  Incompetech) e coloca no vídeo no volume certo. Ele escolhe; o Claude pesquisa, sugere e coloca.
  Nunca baixa música protegida pra colar no vídeo. Use quando ele chamar /musica, ou disser "música
  pro reel", "qual música eu ponho", "áudio em alta", "trend de áudio", "põe uma música", "baixa uma
  música", "música de fundo", "trilha do vídeo".
---

# /musica · a música dos vídeos

Ele define a música com o Claude e o Claude só coloca: trilha gerada aqui não entra em vídeo. A
pesquisa de campo de música mora em `marketing/youtube/contexto/musicas.md` (nasce na primeira
pesquisa), com data e fonte de cada coisa.

## O que pesa (por que dois caminhos)

- **Música protegida colada no arquivo não serve.** O Rights Manager da Meta reconhece a música pela
  impressão do áudio na hora de subir: o som é cortado, o alcance cai ou o post sai, às vezes semanas
  depois. Crédito na legenda não é licença, e "até 30 s pode" é mito.
- **O áudio em alta posto pelo app tem licença e conta na trend.** É o que liga o reel à página do
  áudio. Conta pessoal ou de criador usa o catálogo inteiro, mas só pra post orgânico (nada de
  impulsionar). Conta comercial só tem a Meta Sound Collection.
- **Música embutida na edição só de fonte liberada.** As duas que funcionam grátis, sem conta e por
  linha de comando: **Mixkit** (redes e anúncios, sem crédito) e **Incompetech** (CC BY 4.0, crédito
  na legenda; o `pieces.json` traz BPM e clima de cada faixa).

## Passo 0 · O automático
O padrão é a **música embutida, escolhida sozinha pelo tipo do vídeo** (`marketing/formatos.md`), no
gosto daquele vídeo: lifestyle animada, treino com energia, fala discreta, explicativo lo-fi, produto
corporativa leve. A biblioteca liberada (Mixkit, 10 faixas por clima) mora em
`~/Movies/<o @ dele>/_musicas/biblioteca/`; a primeira vez, baixar com `python3
marketing/youtube/scripts/reel/biblioteca-musica.py baixar`. O `/editar-episodio` chama `python3
marketing/youtube/scripts/reel/biblioteca-musica.py escolher <tipo> --ep <ep>` e a faixa não repete na
semana. Renovar a biblioteca: `... biblioteca-musica.py baixar --por-clima 15`. Esta skill entra quando
ele quer outra música, uma em alta (caminho A) ou ouvir prévias.

## Passo 1 · Qual vídeo e qual caminho
Do contexto: qual episódio (`marketing/youtube/episodios/<ep>/`) e pra onde vai. Padrão:
- **Sem pedido dele → a faixa automática do Passo 0** (caminho B, já embutida)
- **Ele quer uma música em alta ou famosa → caminho A** (pelo app). O vídeo definitivo sai só com a
  voz e o calendário diz qual áudio pôr e em que volume. Música famosa nunca vai dentro do arquivo
- **Vídeo que vai agendado, anúncio, YouTube ou página → caminho B** (música embutida)
Ficou em dúvida: perguntar, uma linha.

## Passo 2 · Caminho A · o que está em alta (pesquisa)
1. Pesquisar na web (busca padrão; se vier fraca ou velha, a estendida) a lista mais recente de áudio
   em alta no Reels: Later (`later.com/blog/instagram-reels-trends/`), Buffer
   (`buffer.com/resources/trending-audio-instagram/`), SocialPilot
   (`socialpilot.co/blog/instagram-reels-trends`), Instagram @creators, e lista brasileira quando houver.
   Lista com mais de 2 semanas está velha: dizer a data.
2. Filtrar pelo vídeo: fala por cima pede instrumental ou vocal bem baixo, clima pra cima e discreto;
   trend de áudio original só quando o formato do vídeo encaixa nela.
3. Entregar de 3 a 5 opções: nome, artista, por que serve pra esse vídeo, onde está em alta (link e
   data). E o como: no app, ícone de música → aba "Em alta" → buscar o nome; no editor, **Volume**:
   áudio original 100, música entre 5 e 15.
4. Guardar a escolha em `episodios/<ep>/musica.md` e acrescentar a pesquisa (datada) em
   `marketing/youtube/contexto/musicas.md`.

## Passo 3 · Caminho B · música dentro do vídeo
1. **Achar candidatas:**
   - Mixkit, por clima: `https://mixkit.co/free-stock-music/mood/<clima>/` (positive, inspiring,
     chill, corporate...). O MP3 sai de `assets.mixkit.co`
   - Incompetech, por BPM e clima: `https://incompetech.com/music/royalty-free/pieces.json`
   - Fala de vendas: instrumental, sem vocal, de 90 a 110 BPM, lo-fi ou corporativo leve
2. **Prévia pra ele ouvir no próprio vídeo** (melhor que link solto): baixar as candidatas (cada uma na
   sua pasta em `~/Movies/<o @ dele>/_musicas/candidatas/<fonte>-<nome>/`) e rodar
   `python3 marketing/youtube/scripts/reel/previas-musica.py <ep> <vN> <musica1.mp3> <musica2.mp3> ...`:
   sai `trabalho/previas-musica/previa-N-<nome>.mp4` (o vídeo entregue, com a voz restaurada e cada
   música no volume que vai sair) e uma só com a voz. Ele assiste e escolhe. As prévias somem quando o
   definitivo sai.
3. **Baixar a escolhida** com `curl` pra `~/Movies/<o @ dele>/_musicas/<fonte>-<nome>.mp3` (fora do
   workspace: música não mora aqui) e registrar em `marketing/youtube/contexto/musicas.md`
   (arquivo, fonte, licença, crédito, onde foi usada).
4. **No plano do vídeo** (`trechos.json` do reel, que vai pro `plano-de-edicao.json`):
   `"musica": {"arquivo": "<caminho>", "abaixo_db": 18, "inicio": 0}`. O
   `marketing/youtube/scripts/reel/finalizar.py` mede e calibra: a música fica 18 dB abaixo da voz
   depois de abaixar na fala (cada música tem um volume, por isso mede), entra e sai suave, tudo em −14
   LUFS. Medido: o "−20 dB com ducking forte" deixava a música 36 dB abaixo, inaudível.
   Episódio do canal: o mesmo campo no plano, e o `canal.py render` mistura.
5. **Renderizar o definitivo e medir:** `ebur128` em −14 LUFS e a música nunca brigando com a voz
   (se dá pra acompanhar a melodia enquanto ele fala, está alta).
6. Incompetech: o crédito vai na legenda do post, assim: `Música: <faixa>, de Kevin MacLeod
   (incompetech.com). Licença CC BY 4.0.`

## Regras
- **Ele escolhe a música.** O Claude pesquisa, sugere e coloca. Nunca gerar trilha por conta.
- **Nunca baixar música protegida** (YouTube, Instagram, Spotify, sites de "download de MP3") pra
  colar no vídeo, nem com `yt-dlp`.
- **Fora daqui:** Pixabay (bloqueia linha de comando e tem risco de reclamação de direitos), Free
  Music Archive e Uppbeat (precisam de conta), Biblioteca de Áudio do YouTube (licença só pro YouTube,
  fora as faixas CC BY).
- **Grátis primeiro.** Serviço pago (Artlist, Epidemic) só com o ok dele, mostrando o custo por mês.
  A conta é dele: o Claude não cria conta.
- **Agendar com áudio do app:** pela API oficial e pelo Metricool dá (a música sempre começa no 0 s).
  Pela Meta Business Suite não está confirmado: testar antes de prometer.
