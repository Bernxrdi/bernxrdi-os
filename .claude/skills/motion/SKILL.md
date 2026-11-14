---
name: motion
description: >
  Vídeo com animação (motion graphics) escrito em código: o Claude escreve a animação em HTML e ela
  vira vídeo pelo HyperFrames (canal, peça com vídeo dentro) ou pelo motor próprio (uma página que
  pinta cada quadro, pra peça só de desenho, print e texto), com lista de estados antes do código,
  molas, som na batida e crítica com nota antes de entregar. Três modos: (A) animação por cima do vídeo falado
  do canal (número, frase, fechamento, sincronizados com a transcrição); (B) vídeo do produto pra
  página e pra anúncio, com o app em movimento (telas, toques, zoom); (C) reel curto de marca,
  abertura, showreel. Use quando ele chamar /motion, ou disser "motion", "anima isso", "animação no
  vídeo", "põe animação no episódio", "motion graphics", "vídeo da página", "vídeo da landing page",
  "vídeo do app", "vídeo do produto", "vídeo de anúncio", "showreel", "abertura do vídeo",
  "HyperFrames".
---

# /motion · vídeo com animação em código

*(Método a partir do vídeo do Felipe Borges, "Opus 5.5 Mudou a Edição de Vídeo Para Sempre" (Fala IA!,
youtube.com/watch?v=PeQNydT-xF8), adaptado a esta casa e testado num ensaio do canal; e da aula dele
"Como Fazer Motion Graphics INSANOS com Opus 5.5" (youtube.com/watch?v=4wk7nTZler4), com o artigo que
ela segue, "How to build motion design studio with Opus 5.5", do @0xMovez no X: o motor próprio, a
lista de estados, as molas, os sons e a crítica com nota.)*

**A ideia que manda em tudo:** o prompt é 10% do vídeo. Os outros 90% são o estúdio em volta dele:
as regras (esta skill), a marca da BASE, a referência, a lista de estados antes do código e a crítica
do próprio quadro. O Claude não gera vídeo: escreve um programa, e o programa vira vídeo.

## Os dois motores

| motor | quando | por quê |
|---|---|---|
| **HyperFrames** | canal (modo A) e qualquer peça com **vídeo dentro** (o rosto dele, gravação de tela) | já está ligado ao `canal.py` e ao reel, e cuida da mídia (vídeo, legenda, fundo transparente) |
| **Motor próprio** (`marketing/youtube/templates/motion/motor/`) | peça **só de desenho, print e texto**: modo B com prints do app, modo C | é o caminho que o Opus 5.5 escolhe sozinho e onde rende mais; mola de verdade e desfoque de movimento nativos; sem as armadilhas do HyperFrames |

- **HyperFrames** (da HeyGen, código aberto, licença Apache 2.0, grátis, sem conta): uma composição é
  um HTML com GSAP, os atributos `data-*` dizem quando cada coisa aparece, e o render é local
  (Chrome sem janela + ffmpeg). Instala como plugin do Claude Code (`hyperframes@hyperframes`, escopo
  do usuário; a versão fixa do render está em `HYPERFRAMES` no `canal.py`). Telemetria desligada. As
  skills dele são a referência técnica, lidas sob demanda: `/hyperframes-core` (o contrato da
  composição, ler antes de escrever HTML), `/hyperframes-animation`, `/hyperframes-keyframes` (zoom,
  punch-in, câmera), `/hyperframes-cli` (check, render), `/talking-head-recut`.
- **Motor próprio** (testado num M1): o filme é um `index.html` que pinta o quadro `t`
  (`window.seek(t)`), o `render.mjs` anda no tempo pelo Playwright do cache do npx e o ffmpeg junta,
  com subquadros pro desfoque de movimento. Junto: `motion.js` (molas), `beats.py` (grade de batidas),
  `sfx.mjs` (sons de interface), `motor.py` (folhas, mixagem, saída pra web), `critica.md` e
  `briefs.md`. Como usar e quanto demora: o `README.md` da pasta. **Com o motor próprio, não carregar
  as skills do HyperFrames** (elas se dizem obrigatórias pra qualquer vídeo; aqui não são). A aula
  mostrou que, com framework instalado, o modelo pula pra ele e entrega mais simples.
- **Node fica fora do PATH** (nvm). Antes de qualquer `npx hyperframes` ou `node render.mjs`:
  `export PATH="$(ls -d "$HOME"/.nvm/versions/node/*/bin | sort -V | tail -1):$HOME/.local/bin:$PATH"`.
  No canal, o `canal.py motion` e os scripts de cartela já resolvem isso.
- O que o vídeo de referência mostra aos 10:36 (PiP, zoom, destaque, popup) é o "Premiere Hey",
  ferramenta paga do Felipe. Não temos. O equivalente daqui são os keyframes do HyperFrames ou o ffmpeg.
- **Esforço:** ajuste e re-render no médio. Filme novo de página ou de anúncio rende mais no alto,
  mas gasta mais da conta: só quando a peça pede.

## Passo 0 · Pra quem é?

Regra completa no Passo 0 do `CLAUDE.md` da raiz. Pergunta: 1) a marca pessoal (o @ dele) 2) um
produto. Pedido que já diz (o episódio do canal, o vídeo do produto X) já respondeu.

- **Marca pessoal:** `identidade/design-guide.md`. Em vídeo, a versão escura do design-guide: a cor
  do texto, a cor de destaque e o véu escuro atrás do texto
- **Produto:** `projetos/infoprodutos/<produto>/identidade/design-guide.md` (as cores e a fonte dele).
  **A marca pessoal não entra** (nem o nome nem o rosto dele) nas telas do produto. Ler antes o README e
  o CLAUDE.md do produto
- **BASE sem design-guide calibrado:** parar e dizer o que falta (`/branding`)

Os modelos de `marketing/youtube/templates/motion/` vêm com cores em placeholder neutro (no `:root`
ou no `COR` do topo, com o comentário "trocar pelo design-guide") e a Manrope (OFL, em
`templates/fontes/`) de fonte de partida: antes do primeiro render, trocar pelas da BASE.

Antes de gravar a primeira coisa, mostrar o caminho de destino e esperar o ok (trava 2).

## As regras do método (valem pros três modos)

1. **Transcrição primeiro, palavra por palavra.** É ela que diz onde cada animação entra. No canal,
   `versoes/vN.json` já tem o tempo de cada palavra. Animação entra na palavra, nunca "mais ou menos".
2. **Entrega é o definitivo.** Corte, legenda e motion saem juntos numa versão só; não entregar
   versão só de corte pra aprovar antes. Os tempos vêm das palavras da base interna do corte.
   Mudou o corte, os tempos se recalculam e o definitivo sai de novo.
3. **A lista de estados antes do código:** uma tabela com tempo (ou batida), fala, o estado da tela,
   o que muda, o toque e o som, o texto, onde na tela e por quê. Mudar uma linha da tabela custa nada;
   mudar depois do render custa um render. Vídeo que sai pra fora (página, anúncio): mostrar a tabela
   e esperar o ok antes do código. Episódio do canal: entra direto na versão e ele veta assistindo.
   Os modelos de briefing (referência, lista de estados, peça longa) estão no `motor/briefs.md`.
4. **Limpo, estilo Apple.** Uma ideia por cartela, muito respiro, nenhum efeito por efeito. A marca
   da BASE manda. **Quando entra é a receita do tipo** (`marketing/formatos.md`): lifestyle, treino e
   fala sem motion (no máximo o fecho); explicativo só nos picos (de 1 a 3 cenas por reel, de 3 a 6
   no longo); produto no modo B. **Mockup** (a tela real num iPhone ou MacBook) só quando a fala é
   sobre uma tela; explicação de ideia leva tipografia e número.
   **Proibido, porque é a cara de vídeo feito por IA:** título centralizado em cima de degradê, tudo
   entrando com fade, ficha ou rótulo no canto e moldura (fica perdida na tela), brilho na interface,
   explosão de partícula, quique. Uma fonte de título e uma de interface (as do design-guide), uma cor
   de destaque. Modo B e C: algo novo a cada 2 a 4 s; modo A segue a fala.
4a. **O acabamento que parece de verdade** (mais realista, estilo Apple): aparelho com moldura fiel,
   reflexo leve e sombra de contato; movimento com mola, entrada com desfoque que some, saída mais
   rápida que a entrada; fundo neutro com um degradê de luz no mesmo tom e grão leve; uma cor de
   destaque. Cada cena que ele aprovar vira modelo em `marketing/youtube/templates/motion/reel-cenas/`,
   e cada ajuste vira linha em `contexto/aprendizados.md`: é assim que o motion melhora de semana pra semana
4b. **Nada de caixa de texto por cima do rosto dele.** Motion sobre vídeo falado é **cena cheia**: a
   tela inteira vira a animação (fundo tinta, cartões, frase) e volta pro rosto. Por cima do rosto, só
   a legenda. Modelo: `marketing/youtube/templates/motion/reel-base.template.html`.
4c. **Mola de verdade, não curva pronta.** Movimento barato vai de A a B numa curva fixa;
   movimento caro tem massa: acelera, passa um fio e assenta. As quatro molas da casa (`motion.js`):
   `ui` (botão, toggle), `padrao` (cartão, contêiner, câmera), `pesada` (tipografia grande, logo,
   sem rebote), `brinca` (quase nunca). Valor que muda de alvo várias vezes (cursor, largura de um
   contêiner) é a soma de uma mola por mudança (`M.track`), nunca a mola reiniciada. Texto dentro de
   forma que se transforma entra depois que ela cresceu e sai antes da próxima mudança. A cor muda
   junto com a forma, nunca de golpe. No HyperFrames, o GSAP aceita função como ease:
   `ease: p => M.spring(p * D, 170, 26)`, com o tween de pelo menos 0,7 s pra mola assentar
5. **Da referência sai a gramática, nunca o conteúdo.** Sem referência, o modelo cai no padrão
   (título no centro, degradê, tudo com fade). Quando ele mandar um vídeo, o `yt-dlp` baixa (e a
   legenda, se tiver), o ffmpeg tira um quadro a cada 0,5 s (short sem fala: 4 por segundo) e, antes
   de qualquer código, o Claude escreve no projeto o `docs/guia-de-estilo.md` (paleta em hex, tipo,
   duração dos planos, transições, câmera, grão, como o texto entra e sai) e o
   `docs/lista-de-planos.md` (o nosso vídeo naquele estilo, com a marca da BASE), mostra os dois e
   espera o ok (`motor/briefs.md`, seção 1). Nomear um estilo vence descrever um. Sem referência dele:
   o banco da casa (`marketing/referencias/banco.md`), whatships.com (vídeos de lançamento), Dribbble
   motion, e os vídeos feitos com o Opus 5.5 reunidos em github.com/athemeroy/awesome-opus-5-5-videos
   (cada um com o post original no X). Adapta à marca da BASE; não copia o visual.
6. **Crítica com nota antes de mostrar qualquer coisa** (`motor/critica.md`). Antes do render
   inteiro, um still por batida numa folha pequena; depois do render, a folha de contato, a do
   celular (360 px) e a tira da ação mais rápida. O Claude olha como diretor exigente, não como autor
   orgulhoso, dá nota de 1 a 10 em gancho, leitura no celular, movimento, variedade, composição, marca
   e sincronia, corrige os 3 piores problemas (com o tempo de cada um), re-renderiza só o trecho e
   repete até tudo chegar a 8, **no máximo 3 rodadas**. Cada rodada vira linha no `docs/revisao.md` do
   projeto. No HyperFrames, antes disso, `npx hyperframes check` em cada cartela, e os quadros saem
   do MP4 final. Só então entrega.
7. **Aprende com o uso.** Todo ajuste que ele pedir vira linha datada no aprendizados da BASE
   (canal: `marketing/youtube/contexto/aprendizados.md`, que nasce no primeiro ajuste). Padrão que deu
   certo vira modelo em `templates/motion/` da BASE.
8. **Leve pra conta.** Os fluxos prontos do HyperFrames (`/product-launch-video`, `/general-video`...)
   abrem um agente por cena: aqui não. O Claude escreve as cenas ele mesmo, uma por uma. Sem login na
   HeyGen. Música só a que ele escolher (`/musica`); a voz que faltar, do clone local (seção "Áudio").
   Folha de quadros só as necessárias.
9. **Nunca dado real.** No app, só casa de demonstração. Nunca dado de cliente. Número só com
   origem confirmada.
10. **Som na batida.** Música só a que ele escolher (`/musica`), e ela é medida antes da
   animação (`motor/beats.py` → `beats.json`): troca de estado na batida, momento grande no tempo
   forte, som de interface nos picos. Sem música, a grade é um BPM fixo (120). Os sons de interface
   (clique no toque, whoosh na troca, baque no logo) saem sintetizados no código (`motor/sfx.mjs`),
   no tempo do toque: não é música, é o que faz parecer filme. Tudo em -14 LUFS.
11. **Todos os formatos de uma linha do tempo.** As cenas se desenham contra o layout do formato
   (`L` no modelo), nunca contra pixel fixo, e cada formato sai no seu render (9:16, 4:5, 16:9),
   com tipo e interface reenquadrados. Nunca cortar o 16:9 pra virar vertical.
12. **Peça longa tem portões** (VSL, filme de mais de 45 s): guia de estilo e lista de planos → stills
   de cada plano com crítica → animatic em 960x540 com o áudio provisório (o ritmo se acerta aqui) →
   animação inteira → acabamento → som → render final. Não pular portão: uma VSL de 3 min levou 3 h
   porque o acerto veio depois do render (`motor/briefs.md`, seção 3).

## Modo A · Animação por cima do vídeo falado (canal)

**Reel 9:16 (o caminho padrão):** cenas cheias pelo modelo `reel-base.template.html`, com o vídeo dele
dentro da composição e a legenda junto (passo-a-passo no `/editar-episodio`, "Reel gravado em pé").
Cenas que já deram certo: `templates/motion/reel-cenas/` (chat com mensagem sendo digitada e cursor
enviando, cartão de resultado com a barra enchendo, lista que acende item por item, cartões trocando de
lugar, passos com check). O padrão é o `chat-e-resultado/` (explicativo e completo). Caixa de texto
por cima do rosto **não**: os modelos com ela não existem mais.

Fim de reel: o bloco "outro" do modelo (coração e avião de papel, "curte e manda pra quem precisa ver
isso", assinado com o @ dele), ligado por `"outro"` no `reel.json` (final em motion pedindo curtida).

**Episódio 16:9 com cartela de lado** (abaixo): usar só com cartela que não pareça caixa sobre o rosto;
na dúvida, cena cheia ou fechamento.

Entra no `/editar-episodio` no passo "Motion" de lá. Comandos da raiz com
`uv run marketing/youtube/scripts/canal.py` (abaixo, só `canal.py`).

1. **Escolher os momentos** em `versoes/<base>.json` (`palavras`): abertura, número que ele fala,
   nome de app ou ferramenta, a frase-soco. Pra cada um: palavra de entrada, palavra de saída.
2. **Ver onde ele está no quadro** nesses tempos (`canal.py frame <ep> <base> <t>` ou uma folha só
   com os tempos). A cartela vai no lado livre. Sem lado livre, ou na frase final: **fechamento**
   (o vídeo escurece inteiro e a frase entra no centro).
3. **Escrever cada cartela** em `marketing/youtube/episodios/<ep>/motion/NN-nome.html`, partindo
   dos modelos testados em `marketing/youtube/templates/motion/`:
   - `numero.html`: rótulo pequeno + número grande + traço na cor de destaque, de um lado
   - `frase-lateral.html`: frase de arte em até 3 linhas, uma palavra por vez, de um lado
   - `fechamento.html`: véu no quadro inteiro, frase no centro, vai até o fim
   Tempo dentro da cartela = tempo da palavra menos o início da cartela. A duração da cartela
   (`data-duration` da raiz) vai da primeira entrada até a saída.
4. **`episodios/<ep>/motion.json`**:
   `{"base": "vN", "cartelas": [{"cartela": "01-nome", "inicio": 0.70, "fala": "..."}]}`
5. **`canal.py motion <ep>`**: roda o check de cada cartela, renderiza em 4K com fundo transparente
   (MOV ProRes 4444, em `~/Movies/<o @ dele>/<ep>/trabalho/motion/render/`), cola cada uma no seu
   tempo por cima da base e gera a próxima vN. O retrato `versoes/vN.json` guarda `base` e `motion`.
   Só re-renderiza a cartela cujo HTML mudou; `--so 02-nome` força uma; `--versao vN` reescreve.
6. **Conferir** (regra 6) e entregar com a lista do que entrou e em que tempo.

**Cartelas de tela cheia do motor próprio** (vlog): a hora entre as cenas (`hora.html`, pelo
`scripts/cartelas-hora.py`), o "se inscreve" da abertura (`inscreva.html`, `scripts/inscreva.py`), a
abertura do canal por cima do vídeo (`intro-canal.html`, `scripts/motion-sobre.py`) e o fim com o canal
e o Instagram (`fim-canal.html`, `scripts/cartela.py`). Entram no plano como item `{"cartela": "<nome>"}`.
Os scripts trocam `__NOME__` e `__ARROBA__` pelo nome e o @ dele (o `canal.py` lê da linha
`**@ principal:**` de `marketing/estrategia-conteudo.md`); a foto de perfil entra com
`--arquivo ../../identidade/fotos/<foto>.png:assets/perfil.png`.

Medido num M1 com 8 GB: de 20 a 40 s de render por cartela de 3 a 5 s; uns 100 MB por segundo de
cartela em MOV 4K (temporário, sai junto com o bruto); colar leva umas 1,3 vezes a duração do vídeo
(episódio de 10 min: uns 13 min). O corte vertical do `/multiplicar` sai da base sem motion (o
`canal.py vertical` já faz isso), porque cartela de 16:9 não cabe no 9:16.

Ele no cantinho com o motion ocupando a tela (o "terço livre" do vídeo de referência): ainda não
testado. O caminho é o `/talking-head-recut` ou os keyframes do HyperFrames. Testar no ensaio antes.

## Modo B · Vídeo do produto (página e anúncio)

BASE: `projetos/infoprodutos/<produto>/`.

**Onde mora:** o projeto do vídeo (HTML, beats, roteiro de toques) em
`<BASE>/marketing/conteudo/video-<tema>-<AAAA-MM-DD>/` (só texto, entra no repositório do produto).
Gravação de tela e render em `~/Movies/<produto>/video-<tema>-<AAAA-MM-DD>/` (fora do workspace e do git).

1. **Briefing curto:** pra onde vai (qual seção da página; anúncio do Meta em 9:16 e 4:5), duração
   (página: 15 a 30 s em loop, sem som; anúncio: até 30 s, gancho nos 2 primeiros, legenda
   queimada), qual recurso do app mostra e qual frase leva. A frase sai do `/copywriter` e passa
   pelo `revisor-copy`, na voz da marca do produto. O vídeo pronto passa pelo agente
   `revisor-marca` (a marca do produto) antes de ir pra página ou pro anúncio.
2. **A lista de estados na grade de batidas** (regra 3; modelo no `motor/briefs.md`, seção 2): de 8 a
   12 estados do app que contam a história, cada um com o dado da casa de demonstração, numa tabela
   `batida | tempo | estado | o que muda | toque e som | texto`. O conceito que mais rendeu na semana
   do Opus 5.5 é o mesmo do ícone que se transforma (abaixo, "O que já funcionou"): **uma forma que
   nunca corta** (um elemento muda de tamanho, raio e cor de estado em estado, um cursor conduz cada
   mudança, o último quadro é igual ao primeiro, pro loop da página). Mostrar e esperar o ok.
3. **O app em movimento:**
   - **Casa de demonstração**, num banco local separado, em outra pasta e porta (ex., num app com
     PGlite: `PGLITE_DATA=./.pglite-demo PGLITE_PORT=5434 npm run dev:db`, com a `DATABASE_URL`
     apontando pra ela só nesse terminal). Pessoas e valores fictícios. Nunca o banco de uso (tem os
     dados de verdade) e nunca produção. O script que monta essa casa nasce no primeiro vídeo, em
     `scripts/` do produto, e entra no README
   - **Capturar** com o Playwright no app local (`npm run dev`): celular 390×844 com deviceScaleFactor 3
     (ou computador 1440×900 com 2), seguindo o roteiro de toques. **Um print por estado** (vai pro
     motor próprio) ou vídeo da sessão (`recordVideo`, vai pro HyperFrames, com
     `--video-frame-format png`). Antes de animar, listar o que foi capturado
   - A tela real é a fonte: recortar e animar o print de verdade, **nunca redesenhar a tela de
     cabeça**. Em código se refaz só o pedaço que mexe (o número rolando, o campo se preenchendo)
   - Página no ar costuma ter proteção contra robô: capturar do app local, não do domínio público
4. **Montar.** Com prints: **motor próprio** (copiar o `index.template.html` pro projeto, prints em
   `assets/`, uma cena por estado, `M.track` na forma e no cursor). Com gravação em vídeo: HyperFrames
   (zoom no lugar do toque pelo `/hyperframes-keyframes`; mais de 3 cenas, sub-composições). Nos dois:
   celular desenhado em código (moldura simples, sem marca da Apple), app grande, frase de arte em
   volta (caixa baixa, palavra-chave em 800 na cor de destaque), fundo claro da marca, som de
   interface no toque (regra 10).
5. **Crítica** (regra 6): stills por batida → corrige → rascunho em 30 qps → corrige → final em 60 qps
   com 4 subquadros. No HyperFrames, `npx hyperframes check` e o `preview --background` (ele pode mexer
   no Studio). Ok dele, então o render final, um por formato (regra 11).
6. **Saída pra web:** `python3 motor/motor.py web final.mp4 web.mp4` (H.264 1080p sem áudio,
   faststart, até uns 4 MB, poster do primeiro quadro). Anúncio: 1080×1920 e 1080×1350, com som
   (`motor.py mixar`).
7. **Pôr na página é mudança no app:** demonstrativo (prints em 360 e 390 e o app rodando local),
   ok dele, sobe (preferências e regras do produto). `<video autoplay muted loop playsinline poster>`.

## Modo C · Reel curto de marca, abertura, showreel

Curto, sem fala, o movimento é a mensagem. De 15 a 25 s, **motor próprio**, com uma referência
(regra 5) e a lista de planos antes do código. Música: a que ele escolher pelo `/musica`, medida pelo
`beats.py`; sons de interface sintetizados. Sai em 16:9 e 9:16, um render por formato. Mora na BASE
como o modo B (`<BASE>/marketing/conteudo/reel-<tema>-<AAAA-MM-DD>/`).

A frase "faz um showreel de 15 s de motion, como se fosse o teu portfólio, vai com tudo" (a que
viralizou) serve pra testar o motor, não pra peça: não tem ideia dentro, e centenas de pessoas
usaram a mesma, então os vídeos rimam entre si. Peça da casa sai de uma ideia, uma referência e a
lista de planos. Variações que funcionaram: contar uma história (de onde veio até hoje) com a
energia de showreel; persona de estúdio ("como um estúdio de marca pra quem cria app"), cada plano
uma técnica, uma cor de destaque.

## O que já funcionou num vídeo de produto (ponto de partida, até ele aprovar o dele)

O primeiro teste com vídeo real foi uma VSL de 2:35 (3:14 de bruto falando pra câmera), com uma
referência de morph de ícone estilo Apple. Dele saiu um estilo de vídeo de produto que funciona; o que
ele aprovar ou vetar no primeiro vídeo dele entra aqui e passa a valer.

**Funcionou:**
- o ícone squircle estilo Apple (degradê, brilho em cima, sombra longa) que se espreme, gira, desfoca e
  nasce como o próximo ícone, com a cor do fundo entrando em círculo a partir dele
- o rosto encolhendo até virar um ícone, e esse ícone virando o do app
- a corrente de ícones no ritmo da fala, um por palavra (cada recurso que ele cita)
- o ícone abrindo o celular com o app de verdade dentro; blocos reais do app (prints de 3x) saltando
  da tela, levemente girados; toque marcado com um anel; campos que acendem
- a frase de arte em caixa baixa, a palavra-chave em 800 na cor de destaque, subindo de trás da máscara
- o fecho: os recursos em anel em volta do ícone do app, cada um com o nome, e tudo voltando pra ele

**Não funcionou, não repetir:**
- **a legenda em pílula escura** com uma linha e a palavra falada colorida. Antes da próxima, mostrar 2
  estilos num quadro parado e ele escolhe
- **ficha solta no canto** (o preço, o domínio, um número solto): fica perdida. Informação extra
  entra no título da cena ou não entra
- **o app pequeno:** celular de uns 850 px de altura com o rosto do lado fica pequeno demais. O app
  ocupa a tela: celular na altura toda, zoom no bloco que importa, bloco grande. Vídeo de produto, de
  preferência **só motion, sem o rosto**
- **demorou:** umas 3 h pra 3 min de bruto. O tempo foi pro clone de voz travando, captura refeita e
  render travado (as causas estão em "Armadilhas"). O próximo sai na metade

## Vídeo de produto com o app de verdade · o caminho que funciona

Os scripts nascem no primeiro vídeo, na pasta do projeto (`<BASE>/marketing/conteudo/video-<tema>-<data>/`,
a fonte em `_texto/`, o pesado em `~/Movies/<produto>/.../trabalho/`). Viram modelo da BASE
(`<BASE>/marketing/conteudo/` e `templates/motion/`) só com o ok dele.
- `_texto/<video>/casa-demo.ts`: a casa de demonstração (pessoas e meses fictícios) pelas funções do
  próprio app (as que criam os registros, as mesmas que a tela usa). Roda de fora do repositório com
  `NODE_PATH=<produto>/node_modules npx tsx --tsconfig tsconfig.json <arquivo>` e só aceita a porta do
  banco de demonstração. Banco em `~/Movies/<produto>/.../trabalho/<banco-demo>`; app local com a
  `DATABASE_URL` da porta de demonstração, a `APP_URL` do domínio público (o link de convite aparece
  certo) e as chaves de serviço pago vazias (nada de chamar API de IA ou de pagamento). Conferir o que
  cada tela diz antes de capturar: os avisos e os números dependem dos dados
- `_texto/<video>/capturar-cenas.mjs`: Playwright no celular (390×844, 3x), telas inteiras, blocos
  recortados pelo título (`h2/h3` → `section`) e páginas inteiras em fatias de 1800 px (página longa em
  3x passa do limite de textura). Esconde o selo do framework em modo de desenvolvimento e a barra fixa
  nos recortes. Cena 3D: rolar até ela e esperar
- `trabalho/montar-plano.py`: o plano do `canal.py` com os trechos em qualquer ordem (o gancho pode vir
  do fim) e falas novas como clipes; corte no vale de energia do áudio (janelas de 20 ms), não no tempo
  do Whisper (o mesmo de `marketing/youtube/scripts/reel/montar-plano.py`)
- `trabalho/montar-motion.py` + `_texto/<video>/motion-fonte/` (modelo e roteiro): acha cada deixa (frase
  da fala) na versão e monta o `index.html` com tempos e legendas (o mesmo de
  `marketing/youtube/scripts/reel/montar-motion.py`). Fonte fora da pasta do projeto

## Áudio (grátis e local)

- **Limpar a voz:** o Sidon (skill `/voz`): tira ruído e eco e deu nota geral 3,42 contra 2,22 da
  cadeia antiga. A cadeia antiga fica de reserva: ffmpeg com `highpass=75, arnndn` (modelo `sh` em
  `~/.local/share/arnndn`, mix 0,85), grave em 250 Hz −2,5 dB, presença em 3,5 kHz +2 dB, `deesser`,
  compressor 3:1. No bruto do iPhone baixou o fundo de −51 pra −64 dB sem engolir palavra. Medir antes
  e depois com `astats`
- **Voz clonada** (frase que ele não gravou, ou a narração de um motion na voz dele; ele ouve antes de
  publicar): o padrão é o **Qwen3-TTS 1.7B Base** (Alibaba, Apache 2.0) pelo `mlx-audio`
  (`~/.local/share/voz/mlxa`), escolhido de ouvido numa comparação com o Chatterbox e o VoxCPM2 (que
  fica de opção, `--voxcpm2`, 5 vezes mais lento). A régua de semelhança não mede sotaque nem jeito de
  falar: vale o ouvido dele. Ficaram de fora por licença sem uso comercial nos pesos: OmniVoice,
  Voxtral TTS, F5-TTS, XTTS e Fish; e por não falar português: GPT-SoVITS. **A voz dele mora em
  `~/.local/share/voz-clone/<dono>/`** (nasce quando ele grava a amostra: 3 trechos limpos e 1 min
  contínuo) com o `falar.py`, que gera as tomadas, faz o Whisper ouvir cada uma, mede contra a voz
  real e grava a melhor com marca d'água de IA (Perth). Uso: `~/.local/share/voz/mlxa/bin/python -I
  falar.py "texto" saida.wav`, ou `--lista falas.txt <pasta>` (`id|texto` por linha, retoma). Leva uns
  3 s pra cada 1 s de fala (narração de 19 min: perto de 1 h). O Chatterbox fica de reserva
  (`falar-chatterbox.py`). Como ele fala está em `_memoria/preferencias.md`, "Na fala". Fala que vai
  entrar num vídeo dele passa pelo Sidon, como a voz real. Num M1 de 8 GB: rodar sozinho (sem app
  local nem render). Nada disso vem no pacote: instala com o sim dele (`_memoria/ferramentas.md`)
- **Música:** só a que ele escolher, pelo `/musica`: trilha gerada aqui não entra em vídeo nenhum.
  Mixagem quando tiver música: de 18 a 25 dB abaixo da voz, `sidechaincompress` abaixando na fala,
  tudo em −14 LUFS (`scripts/reel/finalizar.py`). Antes de animar, a música é medida (`motor/beats.py`,
  regra 10); sons de interface pelo `motor/sfx.mjs`

## Armadilhas do HyperFrames (custaram tempo no primeiro vídeo)

- **`fromTo` esconde o que está na tela antes da hora:** o estado de partida vale desde o início. O rosto
  sumiu nos primeiros 14 s por causa de uma entrada que vinha depois. Estado inicial com `tl.set` no 0;
  entrada de tela com `set` + `to`, nunca `fromTo` com propriedade só no "de"
- **O `snapshot` não é o render:** duas telas saíram em branco só no render final. Conferir o MP4 final
  com quadros tirados pelo ffmpeg (`fps=1/5,tile`). A `canal.py folha` lê só quadro-chave e mostra o MP4
  do HyperFrames congelado: regravar com `-g 60` antes
- **Nada de `left/top` animado** (o lint barra: treme no render): posição por `x/y`; o card do rosto é
  `clip-path: inset(... round R)` + escala, não largura e altura
- **Vídeo de câmera dentro da composição:** `--video-frame-format jpg` (em png encheu 6 GB de cache e a
  captura travou no quadro 231) e o vídeo regravado com quadro-chave a cada 30 quadros
- **Render num M1 de 8 GB:** entra sozinho no modo de pouca memória (1 processo). Com
  `HF_SEGMENTED_CAPTURE=true` e `--resume`, retoma se travar: 2:35 em 1080p saiu em uns 5 min. Desligar
  app local, banco e clone de voz antes
- **Modelo e projeto em pastas separadas** (dois HTML com `data-composition-id` na pasta viram duas
  composições)
- **Cor em variável CSS:** o GSAP não anima `var()`; cor que tween anima sai do `:root` lida no JS
  (o `RGB()` do `reel-base.template.html`)
- As armadilhas do motor próprio (fonte no canvas, `will-change`, texto vazando da forma, faixa no
  degradê) e o tempo de render medido estão no `motor/README.md`

## Não fazer

- `hyperframes publish`, `cloud render` ou `auth login`: sobem o projeto pra HeyGen. Só com ele pedindo
- `hyperframes feedback`: vai pra um canal público. Não mandar
- Vídeo dentro do workspace (pesa, e a pasta pode sincronizar com o iCloud). Aqui só HTML, JSON e PNG leve
- Trocar a versão do HyperFrames no meio de um vídeo. Pra atualizar: `claude plugin marketplace
  update hyperframes` e `claude plugin update hyperframes@hyperframes` (com o Claude de
  `~/.local/bin`), subir `HYPERFRAMES` no `canal.py` e rodar o ensaio de novo
