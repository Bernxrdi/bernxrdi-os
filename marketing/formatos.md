<!-- quem lê: /editar-episodio (antes do plano), /motion, /musica, /multiplicar e /semana (na lista de gravação). Ajuste que ele pedir entra aqui, datado, e em marketing/youtube/contexto/aprendizados.md. -->
# Formatos · a receita de cada tipo de vídeo

> Antes de cortar, o editor dá um tipo a cada peça, e a receita do tipo decide motion, mockup,
> música e legenda. Ele troca com uma palavra ("esse é explicativo"). Vale pra marca pessoal e, no
> que couber, pro vídeo de um produto. A regra de fundo: quando é lifestyle não precisa de motion;
> quando é explicativo, precisa.

## Os tipos

| tipo | como reconhecer (pauta e transcrição) | motion | mockup | música (clima) | legenda |
|---|---|---|---|---|---|
| **lifestyle** | rotina, casa, rua, viagem, comida; mais cena que fala | só a tela de hora entre as cenas e o "se inscreve" da abertura | não | **animada** no b-roll e na abertura; no treino, a que ele pedir; nunca por baixo da fala longa | no YouTube, o .srt (sem legenda queimada) |
| **treino** | academia, luta, corrida, esporte; o corpo em ação | não | não | **energia**: hip-hop pesado, trap, rock | só onde tem fala |
| **fala** | opinião, aprendizado, uma ideia dita pra câmera, sem passo a passo | não (no máximo o fecho) | não | **discreta**: instrumental baixo, sem batida forte | queimada, palavra-chave na cor de destaque |
| **explicativo** | como faz, passo a passo, número, comparação, ferramenta | **sim, nos picos** | só se a fala é sobre uma tela | **lo-fi** baixo | queimada, palavra-chave na cor de destaque |
| **produto** | um produto dele (app, curso, serviço) em uso, página, anúncio | sim, modo B do `/motion` | **sim, sempre**: a tela real num iPhone | lo-fi ou corporativa leve | queimada |

**Vlog de lifestyle (a receita de partida; o primeiro que ele aprovar vira o modelo, com o plano em
código no episódio, pra servir de ponto de partida do próximo):**
- **Duração:** o que dá o tempo é a fala dele (todo o material que ele gravou), não esticar o edit.
  Lifestyle não gera corte pro Instagram (corte só dos educacionais)
- **Ordem:** tudo em ordem cronológica do dia, com a tela preta da hora entre as cenas (`templates/motion/hora.html`)
- **Abertura (~13 s):** cenas do dia em ordem, o corte acelerando (4, 2 e 1 batida) até o drop da música; no drop, o
  motion do canal por cima de uma cena desfocada (`intro-canal.html`, `scripts/motion-sobre.py`): foto, nome, @, a
  linha do banner e o "se inscreve" virando "inscrito"
- **Falas:** tomada longa. Sai só pausa de 0,9 s ou mais (silêncio medido no áudio), recomeço, o que ele mandou
  cortar e dado de cliente ou da empresa; punch-in só na emenda de um pedaço tirado (e só se a tomada anterior
  durou 2,5 s ou mais). Nada de imagem passando por cima da fala. Voz sem tratamento
- **O edit (as cenas sem fala):** uma música só, do começo ao fim dela, sem parar nas telas de hora e sem repetir
  pedaço; o edit cabe na música
- **Treino:** abre com o lugar aparecendo na subida da música; no drop, os exercícios em ordem, um bloco por
  exercício (15 a 20 s), cada um abrindo com uma rajada de cortes de 1 batida na mesma repetição e seguindo com
  tomadas de 4 a 8 batidas e câmera lenta de 0,5x; só take com movimento (medir antes, `scripts/movimento.py` →
  `trabalho/movimento.json`); barras 2,39:1; fecha numa cena leve. Nada de take parado olhando pra câmera, nada de
  ficar alternando exercício
- **Esporte:** só o treino dele, em ordem; refrão em corte de 4 batidas, verso e ponte de 8 com câmera lenta;
  vertical recortado em 16:9 em volta dele
- **Fim:** o motion do canal e do Instagram (`fim-canal.html`), com o lado direito livre pra tela final do YouTube
- **Cor:** a de cinema leve (`"acabamento"` no plano)

Peça que mistura vale pelo tipo da maior parte; um trecho explicativo dentro de um vlog ganha motion
só nele. O tipo vai escrito no `plano-de-edicao.json` (`"tipo"`) e na lista de gravação do `/semana`.

## Motion: quando entra

- Só nos picos: o número, a lista, o antes e depois, o passo que precisa ser visto. De 1 a 3 cenas
  por reel; no longo, de 3 a 6 no episódio inteiro
- Não entra no gancho falado (o rosto segura), em opinião, em história, em cena de rotina
- Sempre **cena cheia**: a tela inteira vira a animação e volta pro rosto. Nunca caixa por cima do
  rosto

## Mockup: quando entra

- Só quando ele fala **de uma tela**: um produto dele, o Claude Code, um app, um site. O mockup mostra
  a tela de verdade (gravação de tela ou print real) num iPhone ou MacBook
- Explicação de ideia, número ou conceito não leva mockup: leva tipografia e número em cena cheia
- Tela de produto: só a casa de demonstração, nunca dado real dele, da família ou de cliente
- Tela de algo que a gente construiu (`ensinar.md`): chave, token, senha, ID de app e e-mail borrados
  antes de entrar; não deu pra borrar, ele grava de novo

## O acabamento (padrão Apple, sem copiar a Apple)

O que faz o motion parecer de verdade, e não de modelo pronto:
- **Aparelho realista:** moldura fiel de iPhone ou MacBook, reflexo leve no vidro, sombra de contato
  suave embaixo, inclinação 3D pequena que assenta no fim do movimento
- **Movimento com mola** (spring), sem bounce de desenho animado; entrada com desfoque que some;
  saída mais rápida que a entrada
- **Respiro:** uma ideia por cena, tipografia grande, peso fino contra grosso, muito espaço vazio
- **Luz e profundidade:** fundo neutro com um degradê de luz no mesmo tom (nunca colorido), grão leve
- **Uma cor de destaque**, a da marca
- **No tempo da fala:** cada elemento entra na palavra (`/motion`, regra 1)

Cada cena que ele aprovar vira modelo em `marketing/youtube/templates/motion/reel-cenas/` (o README
diz o que é). Cada ajuste vira linha em `marketing/youtube/contexto/aprendizados.md`. É assim que o
motion melhora de uma semana pra outra.

## Música

- **Entra sozinha**, pelo clima do tipo, da biblioteca liberada em
  `~/Movies/<o @ dele>/_musicas/biblioteca/<clima>/` (Mixkit: redes e anúncio, sem crédito). Não
  repete faixa na mesma semana; a escolhida fica no `musica.md` do episódio. Prévia e calibragem pelo `/musica`
- **Música famosa não vai dentro do arquivo**: o Rights Manager da Meta corta o som ou derruba o
  post, e o Content ID do YouTube toma o vídeo. Se ele quiser uma, o reel sai sem música e o
  calendário diz qual pôr pelo app do Instagram e em que volume. Exceção só no YouTube e só com o ok
  dele: ela entra no arquivo e ele aceita o Content ID (o vídeo pode perder a monetização)
- A voz passa sempre pelo `/voz` antes da música

## O que sai de cada semana

- **1 vídeo do YouTube + 2 ou 3 reels**, não mais. O total já conta os cortes do longo: o
  `/multiplicar` só corta o que faltar pra chegar a 3
- Cada reel: uma ideia, de 30 s a 90 s, começa no gancho, fecha na frase-soco
- Thumbs do YouTube saem sozinhas (3, pelo `/pos-episodio`); carrossel pelo `/carrossel`, story pelo `/slide`
