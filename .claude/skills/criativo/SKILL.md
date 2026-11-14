---
name: criativo
description: >
  O diretor de criação da peça avulsa com imagem, pelo método do Jim Edwards e do curso do Eslen
  Delanogare (os mesmos do /copywriter). Pergunta pra quem é, o nicho, o objetivo e a sensação; parte
  do estudo dos perfis do Instagram que ele escolheu (quando existe) e busca referência na internet
  (Behance, Dribbble, Pinterest, Biblioteca de Anúncios da Meta e perfis soltos do Instagram), e monta
  o arquivo de referências num painel numerado; cria de 3 a 5 ideias de criativo (modelo de anúncio,
  gancho, frase da arte, cena e o que cada uma testa); gera a imagem no próprio Mac (mflux, sem
  chave, sem conta, sem custo); e monta a peça na marca (imagem + texto em HTML) em PNG. Faz criativo
  de anúncio Meta, post único, story, capa de reels, thumb, banner e imagem de página. Carrossel
  inteiro é do /carrossel e vídeo é do /motion. Pra produzir as variações sozinho, em segundo plano,
  depois do briefing, chamar o agente criativos. Use quando ele chamar /criativo, ou disser "faz um
  criativo", "criativo pro anúncio", "arte pro anúncio", "imagem pro post", "gera uma imagem",
  "imagem com IA", "busca referência", "me traz referências", "moodboard", "quero algo bonito", "tá
  feio, melhora o design", "capa", "banner", "peça pro Meta", "variações de criativo", "post no
  estilo desse perfil", "os posts que saíram do estudo de perfis".
---

# /criativo · da conversa à peça pronta, com referência, método e imagem

Funciona como diretor de criação: pergunta antes, junta o arquivo de referências, cria as ideias
pelo método que ele já estudou, gera a imagem no Mac e monta a peça na marca. O texto da arte nunca
sai da IA de imagem: entra por cima, em HTML, na fonte da marca.

## Quem faz o quê

| o quê | quem |
|---|---|
| o briefing com ele (Passos 0 e 1) e a escolha final | **`/criativo`**, na conversa |
| produzir as variações sozinho (Passos 2 a 6) e devolver prontas | o agente **`criativos`** |
| carrossel inteiro | `/carrossel` (o `/criativo` pode entregar a direção e as imagens) |
| vídeo, animação | `/motion` |
| card só de texto ou dado, sem pesquisa nem imagem | `/slide` |
| conceito de campanha, mudança na cara da marca | `/branding` (modo DIREÇÃO) antes |
| o texto do anúncio (principal, título, descrição) e da página | método do `/copywriter` |

## O método (de onde vem cada decisão)

Ler só a seção que a peça pede, não o arquivo inteiro.

| decisão | de onde |
|---|---|
| o anúncio só existe pro **clique certo**: emoção, depois curiosidade, depois CTA claro; no feed, quem para o scroll é a imagem | Jim #28 · `copywriter/referencias/jim-edwards.md` |
| o **gancho**: uma história de uma frase (personagem improvável + tempo + resultado; resultado + tempo − dor) | Jim #29 |
| a **headline da arte**: "Como [benefício]", "E se você pudesse ___?", a promessa do #22 | Jim, "Ferramentas por peça › Headline" · `copywriter/referencias/formulas.md` |
| o **arquivo de referências**, organizado por tipo, não precisa ser do mesmo setor | Jim #30 → o painel do Passo 2 |
| **volume**: de 10 a 50 anúncios até achar o lucrativo; uma variável por teste | Jim #28 · `/copywriter`, "Anúncio Meta" |
| o **objetivo** do anúncio pela etapa do funil | Eslen §3 · `copywriter/referencias/linguagem-secreta.md` |
| o **modelo do criativo**: analogia visual, situação extrema, consequência, competição, interação ou distorção, com os quatro elementos (benefício, característica, componentes, mediador) | Eslen §17 |
| rosto prende mais que objeto; uma surpresa por peça; frase e imagem só fazem sentido juntas | `/copywriter`, "Anúncio Meta › Criativo" |
| o desejo (a vida depois, o mistério, a graça); carisma ou glamour | `/branding` · `referencias/glamour.md` |
| a **regra da Meta**: nunca afirmar nem insinuar a situação financeira, a saúde ou outro atributo pessoal de quem lê; antes e depois **do produto**, nunca da pessoa | `/copywriter`, "Anúncio Meta" (trava) |

## As ferramentas

| script | o que faz |
|---|---|
| `scripts/referencias.py` | abre a busca nas fontes, baixa as imagens grandes e monta `painel-1.png`, `painel-2.png`… (15 por painel, numeradas) + `referencias.md` com o link de cada uma |
| `scripts/perfis-instagram.py` | entra nos perfis do Instagram (sessão própria, que ele abre uma vez com `--entrar`), puxa os últimos posts com data e interações e monta, por perfil, a grade numerada com ★ nos que mais renderam, os carrosséis que mais renderam slide a slide e o `dados.md`. O estudo da marca é do `/branding` (REFERÊNCIAS) |
| `scripts/gerar-imagem.py` | gera a imagem **no próprio Mac** (mflux, na GPU do Mac com Apple Silicon): sem chave, sem conta, sem custo. Com `--ref`, edita a partir de uma imagem (print do produto, foto) |
| `scripts/render.py` | cada `<section data-peca="…">` do HTML vira um PNG no tamanho dela |

**Fontes de referência** (`--fontes`, padrão `behance,pinterest,meta`):
- **behance** · projetos de design e direção de arte. Buscar em inglês (`--busca-en`)
- **dribbble** · interface e app. Em inglês
- **pinterest** · estética, foto, clima. Abre mesmo com a janela de login na frente
- **meta** · anúncios **ativos no Brasil** na Biblioteca de Anúncios. A busca é pela palavra dentro
  do anúncio, então vem coisa fora do tema; pra ver um concorrente, buscar pelo nome dele
- **`--url`** · página solta (landing page, portfólio). Google Imagens barra robô: aí ele manda
  print, e o print entra como referência
- **Instagram** · pelo `perfis-instagram.py`, não pelo `referencias.py`. Sem a sessão dele, só a
  grade (sem data nem interações)

**Os modelos de imagem** (os dois Apache 2.0, uso comercial livre; baixam sozinhos no primeiro uso):
- **`klein`** (padrão) · FLUX.2 klein 4B, 4,6 GB. Bom e o mais leve; o único que edita com `--ref`
- **`zimage`** · Z-Image Turbo 6B, 5,9 GB. Foto mais realista, mais pesado

**Memória:** num Mac de 8 GB, uma imagem por vez (o script trava a segunda), nunca junto com a voz
clonada ou render pesado. No tamanho final, cada imagem leva alguns minutos; o `--rascunho` (tamanho menor)
sai bem mais rápido. Com o VS Code e o navegador abertos, a memória vai pro swap e fica mais lento.

## Passo 0 · Pra quem é?

Regra completa no `CLAUDE.md`, Passo 0. **Não ler marca nem gravar nada antes disso.**

> **Pra quem é?** 1) a marca pessoal (o @ dele) 2) um produto

| resposta | BASE |
|---|---|
| marca pessoal | raiz do workspace |
| produto | `projetos/infoprodutos/<produto>/` |

**Trava de marca:** BASE com `identidade/design-guide.md` sem cor, fonte e regra definidas → parar
e dizer o que falta. A marca pessoal nunca entra em peça de produto (exceção só a escrita no
design-guide da BASE, como usar a identidade visual dela; o nome e o rosto dele continuam fora).

Com a BASE, ler: o `design-guide.md` e o `mundo.md` dela (o que nunca fazer, o que não associar),
o `_memoria/preferencias.md` (voz) e, no produto, o README (o que ele faz de verdade). Primeira
peça de um projeto: `templates/referencia-peca-social.md` também.

## Passo 1 · O briefing

Uma mensagem só, com o que ainda não estiver claro (no máximo seis perguntas, com opções curtas):

1. **O que é e onde vai rodar:** anúncio no Meta, post, story, capa de reels, thumb, banner,
   página. Isso define os formatos (um anúncio costuma sair em feed 4:5 e story 9:16)
2. **O objetivo** (Eslen §3): vender · desejo · fama · relacionamento · ressignificar · espetáculo.
   No anúncio, também a temperatura: público novo (frio) ou quem já conhece (quente)
3. **O nicho da referência:** o próprio (ex.: o mercado do produto, quem fala do mesmo assunto) **e um
   de fora**, pra fugir do óbvio (ex.: café especial, revista de arquitetura, moda minimalista).
   "Não copie, transplante"
4. **A sensação em três palavras** (ex.: calmo, organizado, casa)
5. **O que ele já curte e o que não quer de jeito nenhum** (link, print, perfil)
6. **Quantas variações:** no anúncio, o padrão é de 3 a 5, cada uma testando uma coisa (Jim: volume)

Mostrar o destino e esperar o ok antes de gravar:

```
<BASE>/marketing/conteudo/<tipo>-<tema>-<AAAA-MM-DD>/
  briefing.md     as respostas, as ideias, a escolhida, as referências marcadas
  referencias/    painéis, referencias.md, refs/ (só estudo)
  imagens/        o que a IA gerou, com o .json de cada rodada (prompt, modelo, seeds)
  peca.html       a montagem, uma <section data-peca> por formato e variação
  final/          v1-feed.png, v1-story.png, v2-feed.png...
  copy.md         texto do anúncio (principal, título, descrição) ou legenda do post
```

**Peça que nasce de um estudo de perfis** (`<BASE>/identidade/referencias/instagram-*/estudo.md`,
"As próximas peças"): o briefing já vem quase pronto. O nicho, a sensação e o que ele curte saem do
estudo; perguntar só o que falta (formato, quantas variações). O `briefing.md` cita o estudo e o
número da peça.

**Daqui pra frente, dá pra delegar.** Com o briefing fechado, chamar o agente `criativos` com a
BASE, a pasta e o `briefing.md`: ele faz os Passos 2 a 6 sozinho e devolve as variações prontas,
enquanto a conversa segue. Pra uma peça só e simples, seguir aqui mesmo.

## Passo 2 · O arquivo de referências (Jim #30)

```bash
python3 scripts/referencias.py --pasta <pasta>/referencias/<termo> \
  --busca "<o nicho, em português>" --busca-en "<the niche, in English>" --fontes behance,dribbble,pinterest,meta
```

Uma rodada por nicho (o dele e o de fora). Olhar **os painéis**, não cada imagem (economiza token);
abrir uma ref sozinha só quando precisar do detalhe.

**Quando a BASE tem banco de anúncios** (`<BASE>/pesquisa/anuncios/banco.md`, a coleta semanal dos
concorrentes e do assunto na Biblioteca de Anúncios, com a print de cada anúncio, os dias no ar e a
ficha do que converte), ele é o arquivo do nicho: não precisa rodar a fonte `meta` do `referencias.py`.
Coletar de novo fora da semana: `python3 scripts/concorrentes.py --base <BASE>` (a lista de
concorrentes e assuntos está em `<BASE>/marketing/concorrentes.md`).

**Quando a BASE tem estudo de perfis do Instagram** (o mais novo em
`<BASE>/identidade/referencias/instagram-*/`), começar por ele: os transplantes e os painéis dos
perfis já são o arquivo de referências do nicho. A busca acima vira complemento, pro nicho de fora.
Perfil solto que ele mandou agora (sem estudo):

```bash
python3 scripts/perfis-instagram.py --perfis fulano,ciclano --pasta <pasta>/referencias/instagram --posts 12
```

**Curadoria:** de 4 a 6 números, com uma linha cada sobre o que ensina (composição, luz, cor,
tipografia, gancho, uso do espaço vazio). Nos anúncios da Meta, classificar pelo **modelo do
criativo** (Eslen §17) e anotar o que os concorrentes repetem: repetir é ficar igual, e o que
interessa é o espaço que ninguém ocupa. Descartar o que bate no "nunca" do design-guide da BASE (e,
em toda marca, foto de banco e cara de "fique rico").

**Checkpoint (na conversa):** o caminho dos painéis e a curadoria. Ele marca os números que curtiu.

## Passo 3 · As ideias de criativo

De 3 a 5 ideias, **cada uma testando uma variável** (o modelo do criativo, o gancho ou a cena). Cada
ideia tem:

1. **O modelo do criativo** (Eslen §17), montado com os quatro elementos
2. **O gancho**: uma frase, por uma fórmula do Jim #29
3. **A frase da arte**: curta, caixa baixa, a palavra-chave em negrito na cor de destaque. Por uma
   fórmula de headline do Jim. A frase não descreve a imagem; as duas só fazem sentido juntas
4. **A cena**: o que a imagem mostra, onde fica o espaço livre pro texto, e a surpresa
5. **O que ela testa**, numa linha
6. **O transplante**, quando veio de um estudo de perfis: o número dele no `estudo.md`. O teste da
   troca ao contrário vale: se a peça passaria por post daquele perfil, é cópia

No anúncio, junto vai o texto (principal, título, descrição) pelo método do `/copywriter`,
"Anúncio Meta", no `copy.md`. No post da marca pessoal: foto é glamour; a legenda curta e lírica
segura o glamour (`/copywriter`, "Post"). Se uma ideia mexe na cara da marca, passar antes pelo
`/branding` (DIREÇÃO).

**Checkpoint (na conversa):** ele escolhe quais vão pra produção, ou todas como conjunto de teste.

## Passo 4 · A imagem

**O que a IA faz e o que não faz:**
- **Marca pessoal:** o rosto dele é **foto real** (`identidade/fotos/`, nenhuma repetida entre peças
  próximas). A IA faz cenário, objeto, textura, natureza-morta (as coisas do mundo dele, como a mesa
  de trabalho, o livro, o café) com cara de foto autoral, nunca de banco de imagem. Foto dele passa
  pela IA (trocar fundo, luz) só com o ok dele, e o rosto não muda
- **Produto:** o clima das cenas que o design-guide dele define (material, luz, a cor de destaque, o
  que nunca aparece). **Tela do produto é sempre print real**: a IA pode colocar o print num celular
  em cena (`--ref`), nunca inventar tela
- **Nunca:** texto ou letra dentro da imagem, logo ou marca de terceiro, pessoa real ou famosa.
  Gente criada pela IA só com o ok dele

**O prompt** é em inglês, nesta ordem: assunto e ação · ambiente · luz · lente e enquadramento ·
paleta (as cores do design-guide em palavras, no molde "<fundo> background, <texto> tones, a
single <destaque> accent") · clima (as três palavras) · **onde fica o espaço livre pro texto** ("generous negative
space in the upper third") · `no text, no letters, no logos, no watermark`. Salvar em
`imagens/<ideia>.txt`.

```bash
# explorar a cena: rascunhos rápidos, várias seeds numa rodada só
python3 scripts/gerar-imagem.py --prompt-arquivo <pasta>/imagens/v1.txt \
  --saida <pasta>/imagens/v1.png --formato feed --rascunho --n 2
# a final, no tamanho da peça
python3 scripts/gerar-imagem.py --prompt-arquivo <pasta>/imagens/v1.txt \
  --saida <pasta>/imagens/v1-final.png --formato feed
# print real do produto numa cena (só o klein)
python3 scripts/gerar-imagem.py --prompt "the phone screen shows exactly this app screenshot, ..." \
  --saida <pasta>/imagens/v2-final.png --formato feed --ref <print.png>
```

Formatos: `feed` (4:5), `story` (9:16), `thumb` (16:9), `quadrado`, `retrato`, `paisagem`. A mesma
seed em outro tamanho dá outra imagem: o rascunho escolhe a **cena e o prompt**, não o pixel.

**Antes de usar**, olhar cada imagem: mão e dedo, letra fantasma, objeto torto, cor fora da paleta,
cara de IA (brilho de plástico, simetria perfeita). Até duas tentativas com o prompt corrigido;
depois, seguir com a melhor e dizer o que não ficou bom.

## Passo 5 · A montagem

Um `peca.html` com uma `<section data-peca="v1-feed">` por variação e formato, no tamanho final
(feed `1080×1350`, story `1080×1920`, thumb `1280×720`). CSS inline, Google Fonts, cores do
design-guide.

- A imagem como `<img>` com `object-fit: cover` e o `object-position` escolhido pra cada formato
- O texto no método de peça: caixa baixa, a palavra-chave em negrito na cor de destaque, uma ideia
  por peça. Contraste de verdade: se a imagem atrapalha, um véu suave da cor do fundo, nunca
  gradiente colorido
- **Área segura:** no story e na capa de reels, nada essencial nos 250 px de cima e nos 340 px de
  baixo; no feed, nada nos 40 px de cada lado (a grade do perfil corta em 3:4); na thumb, o canto
  de baixo à direita livre (a duração do vídeo)

```bash
python3 scripts/render.py <pasta>/peca.html --saida <pasta>/final
```

Olhar cada PNG como se fosse no celular (a 360 px de largura): lê em um segundo? A palavra-chave
salta? Tem só uma ideia?

## Passo 6 · Revisão e entrega

1. **`revisor-marca`** (as marcas que têm `mundo.md`), com a BASE, o `briefing.md` e os PNGs.
   Com texto, também o **`revisor-copy`** (no produto, ele confere o fato contra o README)
2. "Ajustar": aplicar e renderizar de novo. "Fora do rumo" duas vezes: parar e perguntar o rumo
3. Entregar: os PNGs por variação, com o modelo, o gancho e **o que cada uma testa**; o `copy.md`;
   e a sugestão de qual subir primeiro. Pra levar pra fora do workspace, uma cópia vai pra pasta que
   ele disser

## Travas

- **Referência é estudo.** Nenhuma imagem baixada entra na peça; nenhuma peça de outro é copiada
- **Nenhum número sem origem** (preço, resultado, horário) e nada que o produto não faz
- **Nenhum conector da empresa:** se Canva, Figma ou outro conector deste Claude é de uma empresa
  (`_memoria/ferramentas.md` diz de quem é), ele não entra em peça da marca pessoal nem de produto
- **Nenhum serviço pago nem chave de API** pra imagem: ela é gerada no Mac
- **Texto nunca dentro da imagem gerada:** é HTML, na fonte da marca

## Falhou

Falar como gente: o que aconteceu, o que continua seguro, o próximo passo.

- **Uma fonte de referência veio vazia:** olhar o `<fonte>-tela.png` na pasta (login, bloqueio,
  busca sem resultado); trocar o termo (em inglês rende mais) ou pedir print pra ele
- **O gerador falhou ou ficou lento demais:** memória cheia. Fechar o que pesa (navegador, outro
  app), usar `--rascunho`, ou trocar o `zimage` pelo `klein`. "Já tem uma imagem sendo gerada":
  esperar a outra terminar
- **O modelo não baixou:** sem internet ou disco cheio (`--checar` mostra)
- **A imagem não sai boa:** simplificar a cena (menos elementos), trocar a direção da luz, trocar
  de modelo, ou ir de foto real e print
