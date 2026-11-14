# Checklist de revisão de copy

Usado pelo agente revisor-copy (e, só na falta dele, pelo `/copywriter` numa passada separada).
Cada critério leva nota **0, 1 ou 2**:

- **2** · cumpre. Dá pra apontar a frase que prova
- **1** · cumpre pela metade, ou só em parte da peça
- **0** · não cumpre, ou falta
- **N/A** · não se aplica a este tipo de peça (ex.: garantia num anúncio). Sai da conta

Fonte de cada critério entre colchetes (`jim-edwards.md`, `linguagem-secreta.md` e `fontes.md`;
`glamour.md` e `worldbuilding.md` estão em `.claude/skills/branding/referencias/`). Os critérios A a I vêm do Jim e da casa; os da J, do curso do
Eslen Delanogare.

## Travas eliminatórias

Antes da nota. **Qualquer trava violada derruba o veredito pra "refazer"** (ou "ajustar", se for
uma frase só e o conserto for tirar a frase), seja qual for a soma.

| # | trava | como checar |
|---|---|---|
| T1 | **Nenhum número sem origem.** Preço, desconto, prazo, contagem de usuários, resultado, tempo até o resultado, nota, "mais vendido" | Pra cada número, achar a origem: código (no produto, o arquivo onde moram preço e oferta), README, ou confirmação dele registrada. Não achou: violada |
| T2 | **Nenhum depoimento, caso ou prova inventada** [BR PT79] | Depoimento com nome e origem? Estatística com fonte? |
| T3 | **Nada que o produto não faça** | Cada recurso e promessa citados existem no README e, na dúvida, no código? Recurso de branch que não subiu conta como não existe |
| T4 | **Urgência e escassez verdadeiras** [BR PT121; BLOG Honesty Clock] | Prazo bate com o código e com o checkout? Limite de vagas existe? Cronômetro que reinicia é violação |
| T5 | **Anúncio Meta não insinua atributo pessoal** (situação financeira, saúde etc.) | Procurar "você está/tá [condição]", "endividado", "no vermelho" dirigido ao leitor |
| T6 | **Marca e voz na BASE certa** | Peça de produto com a voz ou a marca pessoal do dono? Produto com o nome, o rosto ou a primeira pessoa dele? Violada. **Exceção escrita no design-guide da BASE não é violação** (o produto usar a identidade visual da marca pessoal, por exemplo) |

## Os critérios

Cada critério traz a **régua da nota**: o que conta como 2, 1 e 0. A nota sai da régua, não da
impressão. Quando a régua pede contagem, a contagem vai no motivo (ex.: "3 de 4 recursos com
significado"). Se ficar entre duas notas, vale a menor.

### A. Clareza e promessa

| # | critério | régua (2 · 1 · 0) | Jim |
|---|---|---|---|
| 1 | **Uma ação só** | 2: uma ação, repetida igual em todos os botões · 1: uma principal e uma secundária discreta (link de texto) · 0: duas ou mais ações com o mesmo peso | #1 [BR PT14–PT17] |
| 2 | **Clara: a mente confusa diz não** | Só com a headline e a primeira dobra, escrever em uma frase: o que é, pra quem, o que ganha. 2: os três saem · 1: dois · 0: um ou nenhum | #13 [BR PT74–PT77] |
| 3 | **Promessa completa** | Contar desafio (ação), prêmio (resultado) e exterminador ("mesmo que"). O tempo só conta se tiver origem; sem origem ele não soma nem desconta. 2: os três · 1: dois · 0: um ou nenhum | #22 [BR PT116–PT118] |
| 4 | **Temperatura certa** | Frio abre pelo problema; morno, pelo desejo e pela solução; quente, pela oferta. 2: a abertura é a da temperatura · 1: mistura as duas primeiras frases · 0: abre pela da temperatura errada (ex.: preço pra tráfego frio) | #7 [BR PT40–PT44] |

### B. Headline

| # | critério | régua (2 · 1 · 0) | Jim |
|---|---|---|---|
| 5 | **Existe e fala com o público** | 2: tem headline e ela nomeia o público ou a situação dele · 1: tem headline, mas serviria pra qualquer público · 0: não tem (abre com logo, slogan ou nome do produto) | #6, #23 item 1; erro letal nº 1 [SCCMH #9] |
| 6 | **Benefício ou curiosidade, clara antes de esperta** | 2: promete um benefício ou abre uma curiosidade, e é entendida sem o resto da página · 1: tem benefício, mas genérico ("organize sua vida") · 0: trocadilho, slogan ou frase que precisa de explicação | #6 [BR PT33–PT39; BLOG 2025-04-09] |
| 7 | **Tem gancho que diferencia** | Teste da troca: pôr o nome do concorrente no lugar. 2: não serve no concorrente (tem personagem, tempo, resultado ou jeito próprio) · 1: serve trocando uma palavra · 0: serve igual | #29 [BR PT150–PT153]; erro letal nº 7; "nunca deve parecer que poderia ser para outra pessoa" [WB p388] |
| 8 | **A linha seguinte puxa** | 2: a primeira frase depois da headline é declaração, pergunta ou cena que pede a próxima · 1: é informativa, mas morna · 0: repete a headline, é institucional ou não existe | #17 passo 2 [BR PT90–PT99]; [BLOG 2025-04-09] |

### C. Cliente e dor

| # | critério | régua (2 · 1 · 0) | Jim |
|---|---|---|---|
| 9 | **Fala com uma pessoa (o Fred)** | Contar frases no singular ("você") contra plural ou genéricas ("vocês", "as pessoas", "quem busca"). 2: nenhuma genérica no topo e no máximo 2 no resto · 1: 3 a 5 · 0: 6 ou mais, ou o texto todo no plural | #8 [BR PT45–PT56] |
| 10 | **Cobre o P2OR** | Contar quantos dos quatro aparecem: problemas, perguntas que ela se faz, obstáculos, resultados. 2: os quatro · 1: dois ou três · 0: um ou nenhum | #8 [BR PT49–PT56] |
| 11 | **Palavras do cliente** | Comparar com a pesquisa ou a persona da BASE. 2: três ou mais expressões que estão lá · 1: uma ou duas · 0: nenhuma. **Sem pesquisa na BASE: N/A** e `[FALTA: pesquisa]` | #12 [BR PT70–PT73]; [FS] "magic words" |
| 12 | **Você, não eu** | Contar "eu / nós / nosso / a gente" contra "você / seu". 2: 3 pra 1 ou mais a favor do leitor · 1: entre 1 pra 1 e 3 pra 1 · 0: menos de 1 pra 1 (régua 3:1 de terceiros, gtm-agents) | #4 [BR PT26–PT27]; erro letal nº 3 |
| 13 | **Não culpa quem lê** | 2: nenhuma frase faz a pessoa se sentir burra, preguiçosa ou culpada · 1: uma frase ambígua · 0: uma frase que culpa ("você é desorganizado", "por isso você não sai do lugar") | #22 [BR PT117; GR] |
| 14 | **Dor na medida certa** | 2: o problema é definido e agitado com algo concreto (cena, consequência), sem humilhar · 1: só definido, ou agitado com frase genérica · 0: não aparece, ou humilha | #15 [BR PT81–PT83] |

### D. Benefício x característica

| # | critério | régua (2 · 1 · 0) | Jim |
|---|---|---|---|
| 15 | **Todo recurso vira benefício e significado** | Contar os recursos citados e quantos dizem o benefício ("pra você ___") e o significado ("ou seja ___", ou outra ponte que diga por que importa; o "ou seja" repetido em todo bullet vira vício). 2: 80% ou mais · 1: de 40% a 79% · 0: menos de 40% | #9, #10 [BR PT57–PT65]; erro letal nº 2 |
| 16 | **Várias razões de compra** | Contar quantas das 10 razões do #3 aparecem com frase própria. 2: três ou mais · 1: uma ou duas · 0: nenhuma | #3 [BR PT21–PT25; FS #18] |
| 17 | **Bullets poucos e fortes** | 2: de 3 a 12 por bloco e pelo menos metade com recurso + benefício + significado · 1: quantidade certa, mas menos da metade completos (ou o contrário) · 0: mais de 12 num bloco e quase todos só recurso. Peça sem bullets: N/A | #9 [BR PT58; GR] |

### E. Prova e verdade

| # | critério | régua (2 · 1 · 0) | Jim |
|---|---|---|---|
| 18 | **Cada afirmação tem prova** | Listar as promessas fortes e marcar quais têm algo que mostra (demo, print, teste grátis, depoimento real, dado com fonte). 2: todas · 1: metade ou mais · 0: menos da metade | #23 item 7 [BR PT120–PT123]; #14 [BR PT78–PT80] |
| 19 | **Responde as três perguntas do comprador** | Funciona? Já funcionou pra alguém? Vai funcionar pra mim? 2: as três · 1: duas · 0: uma ou nenhuma | capítulo final [BR PT160] |
| 20 | **Credibilidade: por que acreditar** | 2: há um trecho que diz por que esta solução e não outra (no produto sem o rosto do dono, o produto mostrado) · 1: só implícito (prints sem dizer o que provam) · 0: nada | #17 passo 7 [BR PT90–PT99] |

### F. Oferta e risco

| # | critério | régua (2 · 1 · 0) | Jim |
|---|---|---|---|
| 21 | **Oferta clara** | Contar o quê, como, quando, quanto. 2: os quatro, e o preço aparece antes do fim da página · 1: três, ou os quatro com o preço escondido · 0: dois ou menos | #23 item 2 [BR PT120–PT123]; erro letal nº 9 |
| 22 | **Resumo do que recebe antes do botão** | 2: resumo (stack) logo acima do CTA final · 1: existe, mas longe do botão · 0: não existe | #16, #17 passos 9–10; erro letal nº 10 [SCCMH #9] |
| 23 | **Valor maior que o preço** | 2: tem âncora com origem (preço cheio real, alternativa comparável) **e** o stack mostra mais do que o preço cobra · 1: só um dos dois · 0: nenhum (régua 10 pra 1, de Marlon Sanders) | #17 passo 10; #23 item 8 [BR PT96–PT97, PT123] |
| 24 | **Motivo do preço** | 2: diz por que custa isso e, se há desconto, por que há · 1: só um dos dois (ou não há desconto e só falta o porquê do preço) · 0: nenhum | passo 9 [BR PT94–PT96]; carta do livro [VENDAS]; [BLOG 2025-09-10] |
| 25 | **Risco zero perto do botão** | Só os que existem. 2: garantia ou teste grátis no mesmo bloco do CTA final · 1: aparece, mas longe do botão · 0: não aparece (se o produto não tem nenhum, 0 e `[FALTA: risco zero]`) | #17 passo 11 [BR PT97]; [FS #24] |
| 26 | **Motivo pra agir agora, verdadeiro** | 2: prazo cumprido, bônus real ou o custo de esperar dito com algo concreto · 1: motivo vago ("não perca", "aproveite") · 0: nenhum. Motivo falso não é nota: é trava T4 | #23 item 3 [BR PT121]; Honesty Clock [BLOG] |

### G. CTA

| # | critério | régua (2 · 1 · 0) | Jim |
|---|---|---|---|
| 27 | **CTA diz o que fazer e o que ganha** | 2: verbo + o que recebe ("Começar meus 7 dias grátis") · 1: só verbo específico ("Começar", "Criar conta") · 0: genérico ("Enviar", "Saiba mais", "Clique aqui" sozinho) | #28 [BR PT143–PT148]; erro letal nº 5; [FS #7] |
| 28 | **CTA nos pontos certos** | 2: botão depois da promessa (ou do vídeo) e no fim · 1: só um dos dois · 0: nenhum. Peça de conteúdo: 2 se tem o "por falar nisso" depois do valor, 0 se abre vendendo | #16 [BR PT86–PT89]; #25 [BR PT128–PT132] |

### H. Leitura de passagem

| # | critério | régua (2 · 1 · 0) | Jim |
|---|---|---|---|
| 29 | **Caminho secundário** | Ler só headline, subtítulos, negritos, legendas, botões e P.S., e escrever o que se entendeu. Conta: o que é, pra quem, o que ganha, o que fazer. 2: os quatro · 1: dois ou três · 0: um ou nenhum | #31 [BR PT156–PT158] |
| 30 | **Tobogã** | Contar os pontos onde a leitura trava (salto de assunto, bloco que não puxa o próximo, repetição). 2: nenhum · 1: um · 0: dois ou mais | #31 [BR PT156–PT158] |
| 31 | **Formatação que respira** | Contar parágrafos com mais de 4 linhas (na largura do celular). 2: nenhum · 1: um ou dois · 0: três ou mais | capítulo final [BR PT168] |
| 32 | **Teste do amigo** | Sai das outras notas, pra não ser opinião: 2 se #2, #21 e #27 tiverem 2 e #30 não for 0 · 1 se só um deles falhar · 0 se dois ou mais falharem | #31, #13 [BR PT74–PT77, PT156–PT158] |

### I. Voz da BASE e cara de IA

| # | critério | régua (2 · 1 · 0) | Jim / casa |
|---|---|---|---|
| 33 | **Voz da BASE** | Contar as frases que ferem uma regra escrita nas preferências (`_memoria/preferencias.md`, na marca pessoal), no `mundo.md` ou no design-guide da BASE. 2: nenhuma · 1: uma ou duas · 0: três ou mais | preferências da casa |
| 34 | **Sem cara de IA** | Contar as ocorrências da lista "Sem cara de IA" do `SKILL.md`, cada uma anotada. 2: nenhuma · 1: uma ou duas · 0: três ou mais | preferências da casa |
| 35 | **Posição clara** | 2: toma lado contra um comportamento ou um jeito de fazer, com frase que dá pra apontar · 1: posição só implícita · 0: morna, ou ataca pessoa ou concorrente pelo nome | #21 [BR PT112–PT113]; #24 [BR PT125–PT127]; erro letal nº 8 |
| 36 | **Sem hype importado** | Contar CAIXA ALTA gritando, "!!!", promessa de enriquecer, depoimento genérico, "última chance" falsa. 2: nenhum · 1: um · 0: dois ou mais | voz da BASE vence o método |

### J. Atenção, desejo e mundo da marca (curso do Eslen)

| # | critério | régua (2 · 1 · 0) | curso |
|---|---|---|---|
| 37 | **Para o scroll a favor do produto** | Contar os princípios do "perceber" no gancho e no criativo: primitivo (rosto, comida), afetividade, autorrelevância, surpresa. 2: um ou dois, ligados ao benefício · 1: um, solto do produto (a atenção fica no estímulo) · 0: nenhum, ou três ou mais disputando. **N/A em e-mail** | [LS p67–p68, p104, p134] |
| 38 | **Concretude** | Contar as promessas e qualidades que dá pra visualizar (cena, objeto, recurso, número com origem) contra as abstratas ("qualidade", "confiável", "paz de espírito"). 2: todas visualizáveis · 1: metade ou mais · 0: menos da metade | [LS p160–p168] |
| 39 | **Pico e fim** | 2: o ponto-chave é o momento mais emocional, está no começo ou no fim, e o fim é forte (CTA claro ou frase-soco) · 1: o ponto-chave está no meio, ou o fim é morno · 0: o ponto-chave se perde, ou a peça termina em informação | [LS p205, p217] |
| 40 | **Atalho honesto** | 2: usa um atalho verdadeiro (reciprocidade, ancoragem explicada, teste grátis que existe, prova com origem) e nenhum falso · 1: não usa nenhum · 0: prova social negativa ("quase ninguém faz isso"), autoridade emprestada sem autorização ou escassez sem prazo real (aí também é trava T4) | [LS p231, p251, p264] |
| 41 | **Desejo visível** | O prêmio aparece como cena do depois? 2: dá pra enxergar a vida depois (o que a pessoa faz, vê, sente) e o esforço fica fora do quadro · 1: resultado só abstrato ("mais controle", "tranquilidade") · 0: só recurso, ou o esforço e o processo aparecem como se fossem o prêmio | translucidez e graça [GL p9]; "glamour é resultado, não processo" [GL p29] |
| 42 | **Ideia no post-it** | Escrever a ideia central da peça numa frase. 2: cabe numa frase, nasce de um insight (a causa, não só o sintoma) e tem tensão (contraria uma crença comum) · 1: tem ideia, mas é só observação ou só execução · 0: lista de benefícios sem ideia | [WB p146–p151, p165] |
| 43 | **Mundo da BASE** | Conferir contra `<BASE>/identidade/mundo.md` (feito pelo `/branding`). 2: segue as regras, os personagens e os ativos registrados da BASE, e fala o mesmo que o anúncio e a página · 1: não contradiz, mas não usa nada do mundo · 0: contradiz uma regra ou muda de voz entre os pontos de contato. **BASE sem mundo escrito (`<BASE>/identidade/mundo.md`): N/A** e `[FALTA: mundo da BASE]` | [WB p167, p263] |
| 44 | **Frase + imagem** | Só em peça com arte (criativo, carrossel, post com foto). 2: frase e imagem só fazem sentido juntas · 1: uma repete a outra (a frase descreve a foto) · 0: brigam, ou a arte é genérica. **N/A sem arte** | "o texto NÃO pode fazer sentido sozinho nem a imagem" [WB p287] |

Em anúncio, criativo e vídeo, o revisor passa também pelo **Checklist Anatomia da Atenção**
(`linguagem-secreta.md` §16) e cita o item quando ele explica um problema. O checklist não soma
nota: serve pra achar o defeito.

## A conta e o veredito

- **Nota** = soma dos pontos ÷ (2 × critérios que se aplicam), em %.
- **Aprovada:** 85% ou mais, nenhuma trava violada, e nenhum critério de B (headline) ou de F
  (oferta) com 0.
- **Ajustar:** de 70% a 84%; ou 85% ou mais com um 0 em B ou F; ou uma trava violada que se
  resolve tirando uma frase.
- **Refazer:** abaixo de 70%, ou trava violada que exige reescrever.

(A régua de corte 85 / 70 vem de uma rubrica de terceiros, gtm-agents. O Jim não dá nota: ele
testa. A nota serve pra decidir se vale ir pro teste.)

## Formato da devolução

1. **Veredito** em uma linha, com a nota em %.
2. **Travas:** quais foram violadas e onde (ou "nenhuma").
3. **Tabela de notas** por critério (número, nota, uma frase de motivo).
4. **Os 5 problemas mais graves**, do pior pro menor. Pra cada um:
   - a frase original, entre aspas, e onde está (seção, ou `arquivo:linha`)
   - o critério que ela fere
   - por que isso custa venda, em uma frase
   - a reescrita sugerida, já na voz da BASE
5. **O que está bom** (até 3 linhas), pra não mexer.
6. **O que falta resolver fora do texto**: `[FALTA: ...]` (prova, número, depoimento, decisão dele).
