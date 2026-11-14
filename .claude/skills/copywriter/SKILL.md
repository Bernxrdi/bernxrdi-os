---
name: copywriter
description: >
  O copywriter do sistema, com o método de Jim Edwards (Copywriting Secrets) pra estrutura de venda
  e o curso do Eslen Delanogare (A Linguagem Secreta dos Anúncios, e o desejo do glamour) pra atenção
  e desejo: escreve e revisa copy de página de vendas, landing page, anúncio Meta (texto e ideia do
  criativo), e-mail, roteiro de vídeo/VSL e post, na voz e dentro do mundo da marca de quem vai
  assinar (o mundo é do /branding). Dois modos: ESCREVER (pesquisa, dor e desejo nas palavras do
  cliente, gancho, headlines por fórmula, corpo, bullets, oferta, garantia, CTA, polimento) e
  REVISAR (nota por critério e reescrita frase a frase, feita pelo agente revisor-copy, separado de
  quem escreveu). Use quando ele chamar /copywriter ou /copy, ou disser "escreve a copy", "revisa a
  copy", "texto da página", "copy da landing", "headline", "título da página", "texto de anúncio",
  "ideia de anúncio", "criativo que para o scroll", "carta de vendas", "roteiro de VSL", "bullets", "a copy tá fraca", "melhora esse texto de venda", "essa
  página não vende".
---

# /copywriter · copy que vende, na voz de quem assina

O **método** tem duas bases que se completam. O **Jim Edwards** dá a estrutura, a ordem e a
psicologia da venda (a carta, a headline, a oferta). O **curso do Eslen Delanogare** dá a
**atenção** (como o anúncio é percebido, pensado e vira ação) e o **desejo** (o glamour, a vida que
a pessoa enxerga depois). A **voz** vem sempre da BASE: a marca, as preferências e o mundo dela.
O **mundo da marca** (big idea, regras, personagens, estética) é do
`/branding`: o copywriter escreve dentro dele, não o inventa. Quando o método puxar pro hype
americano (caixa alta gritando, "fique rico", prazo inventado) ou pro choque gratuito, a voz da
BASE vence.

| pra… | leia |
|---|---|
| estrutura de venda, segredo por segredo, com a fonte | `referencias/jim-edwards.md` |
| fórmulas prontas (headline, bullets, oferta, CTA, anúncio, e-mail) | `referencias/formulas.md` |
| anúncio e criativo: a anatomia da atenção e os gatilhos | `referencias/linguagem-secreta.md` |
| o mundo de uma BASE, já escrito | `<BASE>/identidade/mundo.md` (feito pelo `/branding`) |
| desejo: os três elementos do glamour, ícones, carisma x glamour | `.claude/skills/branding/referencias/glamour.md` |
| o método de marca, quando precisar (big idea, insight, direção de arte) | `.claude/skills/branding/referencias/worldbuilding.md` |
| onde ir mais fundo (os livros das 12 aulas do curso) | `referencias/biblioteca.md` |
| o que a revisão confere | `referencias/checklist-revisao.md` |
| de onde vem cada coisa | `referencias/fontes.md` |

A Linguagem Secreta e a Lista Vermelha, página por página, estão em `referencias/transcricoes/`
(Worldbuilding e Glamour, na pasta do `/branding`). Servem pra achar a frase exata com grep; não ler
inteiro.

## Passo 0 · Pra quem é?

**Não ler marca e não gravar nada antes de resolver a BASE** (o Passo 0 do `CLAUDE.md`).

> **Pra quem é?** 1) a marca pessoal (o @ dele) 2) um produto

Produto: qual (a lista é `projetos/infoprodutos/`).

| Resposta | BASE |
|---|---|
| marca pessoal | raiz do workspace |
| Produto | `projetos/infoprodutos/<produto>/` |

**As duas travas:**

1. **BASE sem marca calibrada → parar.** Se o `<BASE>/identidade/design-guide.md` for stub (não
   existe, ou ainda tem campo do molde em branco, `[preencher]`, `TODO`), não escrever peça e não
   cair na voz dele. Dizer o que falta (público, tom, o que pode e o que não pode prometer). A
   voz dele vale **só** pra marca pessoal. Revisar uma peça que já existe pode seguir, sem o
   critério de voz, e dizendo isso.
   - **Exceção escrita:** se o design-guide de um produto diz, no topo, que ele usa a identidade
     visual da marca pessoal, cor, fonte e "frase de arte" dela **não** são violação lá. O que
     continua proibido: o nome, o rosto e a primeira pessoa dele. Exceção só vale se estiver
     escrita no design-guide da BASE.
2. **Confirmar o caminho antes de gravar.** Mostrar o destino final (`<BASE>/...`) e esperar o ok.

## Antes de escrever ou revisar, ler

1. A voz:
   - Marca pessoal: `_memoria/preferencias.md` e `marketing/estrategia-conteudo.md`
   - Produto: `<BASE>/_memoria/preferencias.md` se existir. Se não, o "O que evitar" de
     `_memoria/preferencias.md` da raiz, **sem** a primeira pessoa dele. Produto não leva o nome
     nem o rosto do dono (regra do sistema; exceção só a escrita no design-guide da BASE), então a
     credibilidade vem do produto, não da história do dono
2. A marca: `<BASE>/identidade/design-guide.md` e o mundo, `<BASE>/identidade/mundo.md`, se existir
3. **A verdade do produto** (só produto): `<BASE>/README.md` e `<BASE>/CLAUDE.md`. Preço e oferta
   saem do código, não da memória
4. **Persona e pesquisa**, se existirem: `<BASE>/pesquisa/`. Daqui saem as dores, os desejos e as
   palavras do cliente
5. A peça atual, quando for revisão ou reescrita

**Num produto, achar antes** (o README e o CLAUDE.md dele dizem onde mora cada coisa; o que não
estiver lá, perguntar uma vez e anotar no README pelo `/atualizar`):

| o quê | onde |
|---|---|
| pesquisa de mercado e persona | `<BASE>/pesquisa/` |
| texto da página inicial | os arquivos do código onde a página mora. Página em mais de um idioma: todos eles |
| preço, oferta de lançamento e prazo | o arquivo do código onde moram. Tem que bater com a plataforma de pagamento |
| risco zero que existe hoje | o que está na página (teste grátis, garantia). Garantia de reembolso só se ele confirmar que existe na plataforma de pagamento |
| regra da comunicação | as regras do `mundo.md` do produto e as decisões `[<produto>]` de `_memoria/decisoes.md` |

---

## Modo ESCREVER

Antes de começar, saber três coisas. Se a conversa não deixou claro, perguntar numa mensagem só:

- **Qual peça** (landing, anúncio, e-mail, vídeo, post)
- **Qual ação** a pessoa tem que fazer no fim (clicar, começar o teste, comprar). Uma só
- **De onde vem o tráfego** (temperatura): quente (já conhece), morno (procura solução, não conhece
  a marca), frio (só sente o problema). Muda a abertura inteira

Se ele pediu pra seguir sem perguntas (ou quem chamou é um agente), deduzir e escrever no topo da
entrega o que foi deduzido: a peça pelo pedido; a ação pelo botão principal que já existe (num
produto com teste grátis, começar o teste); a temperatura pelo destino (anúncio pra público novo e a
página que recebe esse anúncio = **frio**; e-mail pra lista ou cliente = **quente**; o resto =
**morno**). O Passo 0 é a única pergunta que nunca se deduz, a não ser que o pedido já diga a BASE.

### Antes do passo 1 · o mundo da BASE

Toda peça acontece dentro de um mundo: a big idea, as regras (o que é valorizado, proibido,
sagrado), os personagens, os símbolos e ativos que se repetem, o filme e os cinco adjetivos do
clima, e o que a marca não pode ter associado a ela. Quem constrói e cuida desse mundo é o
`/branding`; ele mora em `<BASE>/identidade/mundo.md`. Worldbuilding é persuasão por contexto: a
compra vira o próximo passo natural, e a pergunta passa de "devo comprar isso?" pra "o que acontece
a seguir?" [WB p127, p133].

- **A BASE tem `mundo.md`:** ler antes do passo 1 e seguir. A big idea, as regras, o papel do
  público, o antagonista, as palavras e os ativos saem de lá. Peça que contradiz o mundo é erro,
  mesmo bem escrita
- **Não tem:** dizer em uma linha e oferecer o `/branding` (modo CONSTRUIR) antes. Pedido com
  pressa: seguir sem, e escrever no topo da entrega que a BASE ainda não tem o mundo escrito
- **A peça pede mudar o mundo** (outra big idea, regra nova, outro tom): não decidir aqui. Apontar e
  levar pro `/branding`

### Os passos (o processo do Jim, com o curso do Eslen encaixado)

1. **Briefing em três perguntas.** Que problema ou desejo? Pra quem? Como o produto resolve?
   Responder por escrito antes de qualquer frase de venda. Conferir também o quem / o quê / por
   quê / como da oferta (quem vende, o que é, por que comprar, como pedir). Essa grade é do
   Russell Brunson; aqui serve só de conferência. Mais duas do curso: **em que camada de valor** a
   peça fala (econômica, social, cultural ou simbólica, só as que o produto sustenta) e **com o
   que ela não pode ser associada** [WB p52–p55]. Branding é dar ao cliente "uma razão não
   econômica" pra comprar [WB p15].
2. **O Fred e o P2OR** (PQR2 no original). Escrever pra uma pessoa só. Listar de 5 a 10 itens em
   cada um: **Problemas**, **Perguntas** (as que ela se faz), **Obstáculos** (o que trava),
   **Resultados** (o que ela quer). Psicografia antes de demografia. A dor pesa mais que o desejo.
   Fechar com o exercício dos **5 problemas e 5 desejos** do Jim: pra cada um, a emoção de resolver
   e a emoção de não resolver [FS 31/05/2019]. Daí saem a agitação e a ponte ao futuro.
   Mais fundo: a Mesa Mágica (`referencias/jim-edwards.md`, #27), que é hipótese a conferir com
   a pesquisa, nunca a pesquisa.
   **O desejo por baixo dos Resultados** (`glamour.md` do `/branding`, §7): qual é a imagem do usuário,
   quem ele quer ser, com quem ele se imagina vivendo isso, que objetos e situações resumem esse
   desejo, e que **ícone** carrega a promessa (§6). Resultado ainda abstrato ("ter controle") vira
   cena (o que ela faz, vê e sente no depois). A dor continua pesando mais; o desejo dá a imagem.
   **O papel de cada um** vem do `mundo.md` da BASE: "dê um PAPEL para o seu público" [WB p175]. O
   Fred é o herói; o **antagonista simbólico** é sempre um comportamento ou uma "verdade" que todo
   mundo repete sem pensar, nunca uma pessoa; a BASE é o guia.
3. **As palavras do cliente e o aquecimento.** "Só um tolo escreve copy a frio" [GR]. Antes da
   primeira frase:
   - Tirar da pesquisa da BASE as frases de quem reclama, avaliações de concorrentes (as de 2 a 4
     estrelas são as melhores [BR PT71]; no app, a loja de apps), comentários, perguntas de
     suporte. Anotar as palavras exatas numa lista
   - Ler a página e os anúncios de 2 ou 3 concorrentes ("hackear o funil" [BR PT51–PT53]) e a copy
     atual da BASE. Modelar a estrutura, nunca copiar a frase ("não é roubo, é modelar" [BR PT70–PT73])
   - Caçar insight nos comentários pelos quatro tipos do curso: do consumidor, do zeitgeist (o
     momento), do produto e da marca (`worldbuilding.md` do `/branding`, §29)
   - Não tem pesquisa: dizer, e marcar `[FALTA: palavras do cliente]` em vez de inventar
4. **As razões de compra.** Das 10 razões do Jim (ganhar dinheiro, economizar dinheiro, economizar
   tempo, evitar esforço, fugir de dor, conforto, saúde, elogio, sentir-se amado, status), escolher
   as que o produto cumpre de verdade e escrever várias respostas pra "como o produto ajuda a ___?".
   As primeiras são óbvias; as boas vêm depois.
5. **Recurso → benefício → significado.** Pra cada recurso, perguntar "e daí? por que isso importa
   pra ela?" até chegar na emoção. A ponte é **"ou seja"**. Nada sai daqui que o produto não faça.
6. **O gancho e a promessa.** Antes do gancho, a **ideia da peça no post-it**: observação (o que se
   vê, o sintoma) → insight (por que acontece, a causa) → a ideia (a resposta). Escrever de 3 a 5
   candidatas; a melhor tem carga emocional, contraria uma crença comum, é simples e é fértil.
   "Precisa caber em um post-it" [WB p146, p151, p165]. A ideia da peça nasce da big idea da BASE
   (`mundo.md`); se a campanha pede um conceito novo, a direção é do `/branding` (modo DIREÇÃO).
   O gancho é uma história de uma frase que dá curiosidade. A promessa
   tem quatro partes: o **desafio** (a ação), o **prêmio** (o resultado), o **tempo** (só com
   origem) e o **exterminador** ("mesmo que…", tira a culpa da pessoa).
   O prêmio ganha força com os três elementos do glamour (`glamour.md` do `/branding`, §2):
   **translucidez** (dá pra enxergar a vida depois), **mistério** (fica algo pra descobrir) e
   **graça** (o esforço e a fricção ficam fora do quadro). Glamour é resultado, não processo: a
   promessa mostra o ser, não o tornar-se. Edita a cena, nunca o fato.
   **Pro gancho ser notado** (`referencias/linguagem-secreta.md` §4–§9): a atenção passa por
   perceber, pensar e agir. O cardápio do perceber é **primitivo** (rosto, comida), **afetividade**,
   **autorrelevância** (a identidade que a pessoa escolhe, nunca a condição dela) e **surpresa**.
   Escolher um ou dois, sempre ligados ao benefício: "não exagere nem perca o produto de vista",
   "1 surpresa de cada vez" [LS p104, p134]. O **mistério** segura a curiosidade, mas "quanto mais
   você fala, menos mistério você tem", e sempre com alguma indicação de ação [LS p150].
7. **Headlines por fórmula.** Gerar de 10 a 20 (número da casa, não do Jim) com as fórmulas de
   `referencias/formulas.md`, variando o tipo (como, pergunta, erro, aviso, promessa, gancho).
   Variar também pelos **oito tipos do curso** (`referencias/linguagem-secreta.md` §18): oferta
   direta, sugestiva, validação social, engajamento, ressignificação, mistério, proclamação e
   história. Pelo menos uma de cada tipo que caiba na BASE (proclamação e validação social em
   pergunta esbarram fácil na voz da casa e na regra da Meta; ver as Travas de lá).
   Escolher uma e guardar duas alternativas pra teste. A headline é a parte mais importante: o Jim
   gasta perto de metade do tempo do projeto nela [BR PT39]. Clara antes de esperta.
8. **O corpo.** Primeiro o rascunho rápido, em pedaços, seguindo a estrutura da peça (tipos
   abaixo); polir só depois. Editar é muito mais fácil que escrever [BR PT104–PT105].
   - A primeira linha depois da headline puxa a segunda (declaração, pergunta ou cena)
   - O miolo de venda segue uma das três fórmulas do Jim (`referencias/formulas.md`, seção 2b) [BR PT81–PT85]:
     **tráfego frio → Defina / Agite / Resolva**; **morno ou quente → Se quer [benefício] x3, faça
     isso**; desejo forte e fácil de imaginar → **Antes / Depois / Ponte**
   - **Tomar posição** contra um comportamento ou um jeito de fazer, nunca contra pessoa ou marca
     pelo nome: "isto é certo, aquilo é errado" [BR PT112–PT113; BR PT125–PT127]. Posição morna é
     erro letal [SCCMH #9]. A fórmula oculta do curso dá o caminho: verdade da marca + a "verdade"
     da monocultura → fricção → ação subversiva. "Não espelhe aspiração. Provoque-a." [WB p66–p67]
9. **Bullets.** Fórmula recurso + benefício + significado. Escrever de 10 a 12, ficar com os 5 ou
   6 melhores. Cinco incríveis vencem trinta bons.
10. **Prova e credibilidade.** Responder as três perguntas do comprador [BR PT160]: funciona? já
    funcionou pra alguém? vai funcionar pra mim? E dizer por que acreditar nesta solução (passo 7
    da carta). Prova que vale: o produto mostrado (demo, print, vídeo do produto), o teste grátis,
    depoimento real com nome e origem, dado com fonte. **Sem depoimento ainda** (#14 [BR PT78–PT80]):
    não inventar; marcar `[FALTA: depoimento]` e sugerir a ele os caminhos do Jim (dar acesso em
    troca de um depoimento honesto, pedir a gente do público, aval de alguém conhecido, estatística
    com fonte).
11. **A oferta.** O quê, como, quando, quanto, com o preço fácil de achar. Resumo do que a pessoa
    recebe logo antes do botão. Razão do preço (por que custa isso, por que está com desconto).
    Bônus só se existir, cada um tirando um obstáculo. Risco zero (garantia ou teste) perto do
    botão. Motivo pra agir agora **só se for verdadeiro**, por um dos três relógios do Honesty
    Clock (bônus, preço ou acesso, com prazo real [BLOG]); sem relógio real, o custo de não agir.
12. **CTA.** Dizer o que fazer, onde e o que ganha: "Começar meus 7 dias grátis" vence "Enviar".
13. **Polimento.**
    - **Caminho de passagem:** só headline, subtítulos, negritos e botões já contam a história?
    - **Tobogã:** cada bloco puxa o próximo, sem trecho que trava
    - **Teste do amigo:** a reação que serve é "onde eu compro?". "Tá legal" é reprovação
    - **Ler em voz alta** (prática da casa contra a cara de IA, não técnica do Jim): onde tropeça,
      reescreve
    - **Pico e fim:** o ponto-chave fica no momento mais emocional, no começo ou no fim, e a peça
      termina forte (CTA claro ou frase-soco), nunca em informação [LS p205, p217]
    - **Concretude:** cada promessa dá pra visualizar (cena, objeto, recurso). "Imagine que você
      paga 50 centavos por cada palavra" [LS p160–p168]
    - Em anúncio, criativo e vídeo: uma passada pelo **Checklist Anatomia da Atenção**
      (`referencias/linguagem-secreta.md` §16)
    - **Teste dos cinco segundos:** numa sala de gente distraída, com cinco segundos, a ideia
      seria entendida? Se não, simplificar [WB p293]
    - **Teste da troca de marca:** com o nome de um concorrente no lugar, a peça ainda funciona?
      Então ainda não é da BASE. A peça "nunca deve parecer que poderia ser para outra pessoa" [WB p388]
    - **Coerência com o mundo:** a peça segue as regras, os personagens e os ativos da BASE, e fala
      o mesmo que o anúncio e a página [WB p263]
    - Passar a lista "Sem cara de IA" (abaixo)
14. **Revisão separada.** Chamar o revisor-copy (modo REVISAR) com a peça pronta. Corrigir o que
    ele apontar. Peça da marca pessoal ou de um produto passa também pelo agente `revisor-marca`
    (a direção da marca; o `/branding` explica). Só depois mostrar pra ele.

### Por tipo de peça

**Landing page / página de vendas.**
- Primeiro, o tamanho. Teste 4D do Jim, um ponto cada: o preço pesa (**D**ollars)? há desconfiança
  (**D**oubt)? a pessoa tende a adiar (**D**elay)? precisa explicar a diferença (**D**ifference)?
  0–1 ponto: página curta; 2: híbrida; 3–4: longa
- Estrutura base: os 13 passos da carta, todos e nessa ordem (headline · declaração que quebra o
  transe · problema · agitar · solução · bullets · credibilidade · prova · resumo da oferta e preço
  · bônus · garantia · CTA com motivo pra agir · P.S.)
- Com vídeo no topo: headline → vídeo → botão → 5 bullets de curiosidade → garantia → resumo do que
  recebe → botão → encerramento → P.S.
- **Acordeão:** em cima, compacto (headline, promessa, prova, botão); o detalhe embaixo, pra quem
  ainda tem dúvida. A página para de falar quando o comprador para de se perguntar
- **Como os dois se juntam:** o topo do acordeão é o passo 1 (headline) com a promessa, uma prova
  e o primeiro botão. Abaixo dele, os passos 2 a 13 na ordem. Página curta (4D de 0–1) mantém os
  13, cada um em uma ou duas frases; nenhum some
- Uma página por temperatura, quando der. Anúncio frio leva pra uma abertura de problema; quente
  pode cair direto na oferta
- **Página que é código** (o site de um produto): entregar o texto novo em cada idioma que a
  página tem. Mudar a página é mudar o produto: demonstrativo (prints e o produto rodando local), ele
  aprova, sobe

**Anúncio Meta** (texto principal, título, descrição, criativo).
- O único trabalho do anúncio é o clique da pessoa certa. Emoção, depois curiosidade, depois CTA
  claro. AIDA não é o caminho aqui (o Jim rejeita pra anúncio online)
- **Antes do texto, duas escolhas** (`referencias/linguagem-secreta.md`):
  - o **objetivo** do anúncio pela etapa do funil (§3): vender, desejo, fama, relacionamento,
    ressignificar ou espetáculo. O anúncio é avaliado pelo objetivo que tem
  - o **modelo do criativo** (§17): analogia visual, situação extrema, consequência, competição,
    interação ou distorção, montado com os quatro elementos (benefício, característica, componentes
    e mediador)
- **Texto principal:** um dos tipos de legenda (§19). Reescrever pela régua dos pares antes e
  depois (§20): "você" no lugar de "nós", a cena no lugar da característica, o fato mais forte na
  primeira frase
- **Texto principal:** a primeira linha é o gancho (é o que aparece antes do "ver mais"). Pergunta
  quando estiver em dúvida, ou "isso parece com você?" com a frase real do cliente
- **Título:** a promessa curta. **Descrição:** o risco zero ou o motivo pra clicar agora (divisão
  da casa, não do Jim)
- **Criativo:** no feed, quem para o scroll é a imagem. Dar a ideia da cena e a frase que vai
  sobre a arte (na marca da BASE). Rosto prende mais que objeto [LS p100–p102]; uma surpresa por
  peça; em vídeo, a música também comunica [LS p299]. A frase e a imagem só fazem sentido juntas:
  "o texto NÃO pode fazer sentido sozinho nem a imagem" [WB p287]; a frase não descreve a foto.
  A cena, a técnica de direção de arte e o pitch do conceito são do `/branding` (modo DIREÇÃO):
  quando o criativo pede ideia visual nova, ele entra antes. Peça visual pronta é com o
  `/carrossel` ou o `/slide`; vídeo com animação, com o `/motion`
- **Continuidade:** o anúncio e a página falam a mesma coisa, com as mesmas palavras
- Volume: o Jim escreve de 10 a 50 anúncios até achar o que dá lucro. Entregar variações (gancho
  diferente, mesma oferta) e dizer o que cada uma testa: qual modelo de criativo, qual princípio
  de atenção, qual tipo de headline. Uma variável por teste
- **Regra da Meta (trava):** o anúncio não pode afirmar nem insinuar a situação financeira, a
  saúde ou outro atributo pessoal de quem lê. "Tá endividado?" está proibido. Descrever a
  situação ou o produto sem dizer que o leitor está assim. Do curso, esbarram nela a
  autorrelevância pela condição, a validação social em pergunta ("você tem medo de…?") e o antes e
  depois da pessoa. Conserto: antes e depois **do produto**, nunca da pessoa; autorrelevância pela
  identidade que ela escolhe; pergunta sobre um costume geral. Pergunta da página que fala da
  situação de quem lê não vira texto de anúncio (`referencias/linguagem-secreta.md`, Travas)
- Limites de caracteres variam por formato: conferir no guia oficial (link em `referencias/fontes.md`)
- Destino: `<BASE>/marketing/campanhas/`

**E-mail.**
- O e-mail existe pro clique; a venda acontece na página
- Seis partes: assunto (é a headline) · saudação · afirmação ou pergunta que prende · 2 a 4
  bullets de curiosidade · CTA específico · fechamento pessoal. Como pra um amigo
- Sequência de promoção (blog do Jim): antecipação · anúncio · prova · motivo pra agir · prazo
- Carrinho abandonado: bônus, não desconto
- **Esta skill escreve e revisa o texto do e-mail; o envio não é com ela.** E-mail pros clientes de
  um produto sai pela ferramenta de envio dele (a que estiver em `_memoria/ferramentas.md`)

**Roteiro de vídeo / VSL.**
- Até uns 2 minutos, **W.A.T.C.H.**: acordar (abrir com o gancho) · agitar o custo de não resolver
  · ensinar ou mostrar · confirmar com prova · passar a vez (o CTA)
- Mais longo, as 10 partes do Jim: declaração chocante · problema e por que importa · agitar ·
  piorar · solução · credibilidade · prova · exatamente o que recebe · razões pra agir agora ·
  fechamento
- As primeiras palavras são o gancho. Conferir no mudo: as legendas sozinhas contam a história?
- Vídeo de anúncio: o roteiro expandido com rubrica e os enredos do curso
  (`referencias/linguagem-secreta.md` §11 e §21). "Encontre o drama, não o problema" [LS p495]
- Formato de cena, texto falado e texto na tela em colunas. Roteiro de conteúdo (não de venda) é
  com o `/roteiro-post`

**Post.**
- Venda furtiva: primeiro o valor de verdade (é o pedágio), depois o "por falar nisso…" com o
  convite. Não formatar como anúncio
- Formas do Jim pra vender com conteúdo: dar algo útil que leva à compra natural; ensinar o quê e o
  porquê e vender o como (a ferramenta); desmentir um mito, corrigir um equívoco ou apontar um erro
- Na marca pessoal, o produto aparece como parte da rotina, nunca como anúncio
- **Carisma ou glamour** (`glamour.md` do `/branding`, §4), um registro por post. Vídeo falado é
  carisma: voz, franqueza, perto, gera lealdade. Foto e feed são glamour: imagem, distância, a vida
  pronta, gera desejo. Na legenda de foto, a frase curta e lírica segura o glamour; o ensaio longo
  e o bastidor puxam pro carisma (revelar os detalhes é uma das três formas de desfazer o glamour)
- **Bastidor com tensão.** "Ninguém quer ver um diário, querem se enxergar nele" [WB p83–p87].
  Documentar a semana sem tensão, história ou promessa vira ruído. O caminho do curso é
  **Semente > Raiz > Árvore > Fruto** (um insight, de onde ele veio, o que cresceu, o que a pessoa
  leva) (`worldbuilding.md` do `/branding`, §8)
- Carrossel e sequência de fotos: a lógica do editorial (`worldbuilding.md` do `/branding`, §32):
  plano aberto, médio, close e um inesperado; a primeira imagem dá o tom e é o gancho, a última
  fica com a frase-soco
- Carrossel com arte é com o `/carrossel`; esta skill entrega o texto e a revisão

### Saída

- Entregar a peça pronta, com a headline escolhida e duas alternativas, e uma linha por bloco
  dizendo o que ele faz (ex.: "agita o problema", "tira o risco")
- Listar o que ficou marcado `[FALTA: ...]` (prova, número, depoimento) pra ele resolver
- **Onde grava** (tabela de destinos do `CLAUDE.md`, sempre mostrando o caminho e esperando o ok;
  só depois do ok, `mkdir -p` da pasta):
  - Texto de peça: `<BASE>/marketing/conteudo/copy-<peça>-<tema>-<AAAA-MM-DD>/copy.md` (a peça,
    as alternativas, a linha por bloco e os `[FALTA]`), com a devolução do revisor ao lado, em
    `revisao.md`. `<peça>` é `landing`, `email`, `vsl` ou `post`; `<tema>` em minúsculas, com hífen
  - Anúncio: `<BASE>/marketing/campanhas/meta-<tema>-<AAAA-MM-DD>/anuncios.md` (cada variação com o
    que ela testa) e `revisao.md`
  - Página do produto: no código do produto (ver "Num produto, achar antes"), com demonstrativo. A versão
    em texto, pra ele ler antes do código, vai em `<BASE>/marketing/conteudo/copy-landing-<tema>-<AAAA-MM-DD>/`
  - Entregável pra ele revisar fora do workspace: a pasta que ele disser, só se ele pedir
  - Não coube: perguntar

---

## Modo REVISAR

**Quem escreveu não revisa** (regra do sistema: revisão separada antes de entregar).
Esta skill não dá nota no próprio texto: chama o agente **revisor-copy**.

1. **Passo 0** (pra quem é → BASE). Sem a BASE, o revisor não sabe qual voz conferir.
2. **Pegar a peça.** Arquivo, texto colado, página no ar (WebFetch) ou o código da página.
3. **Chamar o revisor-copy** com a ferramenta Agent (`subagent_type: revisor-copy`). Passar:
   - o texto inteiro (ou os caminhos dos arquivos, e no código, quais blocos são a copy)
   - a BASE e o caminho dela
   - o tipo de peça, a ação esperada e a temperatura do tráfego
   - onde estão a persona e a pesquisa
4. **O que volta:** nota de 0 a 2 por critério do checklist, as travas, os 5 problemas mais
   graves com a frase original e a reescrita, e o veredito (aprovada / ajustar / refazer).
5. **Mostrar pra ele** o veredito, os 5 problemas e as reescritas. Aplicar só com o ok. Página de
   produto no ar segue a regra do demonstrativo.
6. **Copy escrita nesta sessão** também passa pelo revisor antes de ele ver.
7. **Onde a revisão fica.** Por padrão, só na conversa. Se ele pedir pra guardar (ou a revisão
   acompanha uma peça que vai ser gravada), vai em `revisao.md`, na mesma pasta da peça (ver
   "Saída"). Revisão de página que já está no ar: `<BASE>/marketing/conteudo/revisao-<peça>-<AAAA-MM-DD>/revisao.md`.
   Sempre mostrando o caminho e esperando o ok.

Se a ferramenta Agent não estiver disponível: dizer isso com todas as letras, fazer a revisão
pelo `referencias/checklist-revisao.md` numa passada separada e avisar que não é revisão
independente.

---

## Travas (valem nos dois modos)

- **Nenhum número sem origem.** Preço, desconto, prazo, contagem de usuários, resultado, tempo
  até o resultado, depoimento, avaliação, "mais vendido": só com origem confirmada (o código, a
  plataforma de pagamento, ele). Faltou: `[FALTA: ...]`, nunca um número de exemplo. O próprio Jim: nunca invente
  uma recomendação de resultado
- **Nada que o produto não faça.** No produto, conferir cada recurso citado no README e, na
  dúvida, no código. Recurso em branch que ainda não subiu não entra na página do ar
- **Urgência e escassez só verdadeiras.** Prazo só se for cumprido (o cronômetro da página tem que
  bater com o prazo do código e com a plataforma de pagamento). Vaga limitada só se for limitada. Sem prazo
  real, usar o custo de não agir ("se não resolver, acontece isto")
- **Regra da Meta e o CDC.** Anúncio não insinua atributo pessoal do leitor (situação
  financeira, saúde). Publicidade não engana, nem por omissão (CDC, arts. 37 e 38)
- **Nunca culpar quem lê.** Ataca comportamento e prática, nunca pessoa nem concorrente pelo nome
- **A marca pessoal não entra em peça de produto**, e a voz dele não entra fora dela. Exceção só a
  escrita no design-guide da BASE (por exemplo, o produto usar a identidade **visual** da marca
  pessoal); nome, rosto e primeira pessoa dele continuam fora
- **Nenhum conector da conta da empresa.** Se o Claude e os conectores `claude_ai_*` são de uma
  empresa (o `_memoria/ferramentas.md` diz de quem são), pesquisa de concorrente, biblioteca de
  anúncios, Canva, Drive, Figma e Docs da marca pessoal ou de produto não passam por eles. Pesquisa
  de internet com WebSearch e WebFetch. Dúvida de acesso: `_memoria/ferramentas.md`
- **O que o curso usa e a casa não.** Apelo sexual, choque, violência, palavrão de campanha,
  proclamação apocalíptica, bizarro grotesco e competição contra marca pelo nome aparecem no curso
  como técnica. Nas BASEs da casa não entram; da surpresa, fica a quebra de padrão limpa. Os
  números dos exemplos do curso nunca migram pra peça. Detalhe e conserto de cada um nas Travas de
  `referencias/linguagem-secreta.md` e nas do `/branding`
- **Glamour edita a cena, não o fato.** Escolher o que fica no quadro pode; prometer o que o
  produto não faz, não

## Sem cara de IA

É o que mais denuncia texto de máquina (está no "O que evitar" de `_memoria/preferencias.md`). Os
recursos do Jim ("CUIDADO:", "Você sabia…?", pergunta no anúncio) valem
**uma vez, escolhidos de propósito e com um fato atrás**. Empilhados, viram cara de IA.

Cortar:

- **"Não é X. É Y."** encenado, e as variações ("não é só X, é Y", "menos X, mais Y")
- **Lista de negações:** "sem X, sem Y, sem Z". Uma ausência que importa ("sem cartão") vai uma
  vez, perto do botão
- **Pergunta retórica com resposta:** "O resultado? …", "O melhor? …"
- **Dois-pontos de revelação** e travessão em toda frase
- **Trinca automática:** três adjetivos ou três itens só porque três soa bem
- **Gerúndio pendurado no fim:** "…, garantindo que", "…, permitindo que"
- **Palavras de máquina:** descubra, desbloqueie, potencialize, eleve, mergulhe, transforme sua
  vida, jornada, revolucionário, solução completa, de forma simples e prática, sem complicação, na
  palma da sua mão, tudo isso e muito mais, chegou a hora, imagine só, o segredo que ninguém conta
- **Adjetivo sem fato:** incrível, poderoso, intuitivo, completo, inteligente. Troca pelo que faz
- **Emoji de enfeite** e ✅ como marcador
- **Moral genérica no fim:** "Porque você merece."
- **Texto liso demais**, todos os parágrafos do mesmo tamanho. Texto bom tem respiro e ritmo
- **Hype importado:** CAIXA ALTA gritando, "!!!", promessa de enriquecer, depoimento genérico

Conserto: reescrever a partir do fato (o que o produto faz, o que a pessoa sente), não trocar
sinônimo. Sinônimo cria outro vício.

## Falhou

Falar como gente: o que aconteceu, o que continua seguro, o próximo passo.

- **Sem pesquisa nem persona:** "não achei pesquisa dessa BASE; escrevi com o que o README diz e
  marquei onde faltam as palavras do cliente. Quer que eu faça a pesquisa antes?"
- **Recurso citado que não achei no README:** tirar da peça e avisar qual
- **Revisor reprovou duas vezes:** parar, mostrar o que ele aponta e perguntar o rumo
