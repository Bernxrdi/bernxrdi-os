# Referência — como se constrói uma peça de social no MazyOS

> Molde de método, não de conteúdo. Vale para qualquer conta.
> Nasceu de um caso real: o re-feed do perfil de uma empresa, revisado pelo dono da conta.
> Aquilo foi a prova; isto é o que se repete.

---

## Por que existe

O re-feed que originou este método atravessou seis versões, um diagnóstico, um benchmarking e uma revisão do
dono mensagem a mensagem. O que sobrou dele é um sistema que funciona — de copy, de arte e de
processo. Refazer essa descoberta em cada cliente novo é desperdício.

**Ao abrir um projeto de conteúdo visual, ler este arquivo antes de desenhar a primeira peça.**

---

## 1 · O sistema de copy sobre a arte

A mudança que mais pesou, e a primeira a copiar:

**Saiu** a display condensada pesada em caixa alta, três palavras por slide.
**Entrou** caixa baixa com peso leve e **a palavra-chave em negrito na cor de destaque, dentro
da frase**.

> Nossa história começou muito antes da **primeira loja**.
> Feito à mão não é sinônimo de **demorado**.

Caixa baixa a 52–62 px acomoda três linhas onde a condensada a 100 px cabia três palavras. É o
que resolve a falta de conteúdo na peça — o problema real quase nunca é design, é que não há
o que dizer no espaço que sobrou.

**Cada slide de foto carrega, no mínimo:**

| Elemento | Função |
|---|---|
| **Eyebrow** com régua na cor de destaque | diz onde estamos antes de o olho ler a headline |
| **Headline** de 2 a 3 linhas, uma ênfase colorida | o argumento |
| **Parágrafo de apoio** de 2 linhas | o que sustenta o argumento |
| **Régua de 84×5 px** | assinatura visual, repetida em tudo |

**Uma ênfase colorida por peça, mais o CTA.** Se tudo é destaque, nada é.

### Dispositivos que valem a pena roubar

Todos vieram de benchmarking de contas do mesmo setor, não de invenção:

- **Ficha técnica no rodapé**, em colunas — `material · formato · status`. Só dado
  verificável. É o que faz a peça parecer de quem trabalha, não de quem posta
- **Pílulas de rótulo sobre a foto** — nomeiam o que se vê (`Costura à mão`, `Acabamento fosco`).
  Adicionam conteúdo sem poluir
- **Card de pergunta** — `A MARCA RESPONDE` → a pergunta que o cliente faz de verdade → a
  resposta em duas palavras. Funciona melhor que qualquer headline institucional
- **Chamada técnica com linha de indicação** — rótulo apontando para o detalhe que ele nomeia.
  Transforma foto de produto ou de bastidor em conteúdo educativo
- **CTA em passos com ícone e subtexto** — em vez de uma frase corrida. Foi o dono da conta
  quem desenhou isso, e ficou melhor do que estava
- **Lista numerada sobre foto escurecida** — usar em uma peça, no máximo duas. Repetido vira
  tique

### Regras de escrita

- **Traduzir tudo para o que o cliente do cliente entende.** Zero jargão técnico sem tradução
- **Nenhum número que não tenha origem registrada.** Sem medida, sem prazo, sem valor, sem
  "X clientes atendidos" enquanto não for confirmado. Quando o número existir, a peça fica bem
  mais forte — até lá, não se inventa
- **Número liberado é liberado só onde foi verificado.** Um *"até X% mais rápido"* verificado
  numa linha de produto vale para ela e para mais nada. Anotar essa fronteira por escrito

---

## 2 · O sistema visual

- **1080×1350 (4:5)** sempre. É o formato que ocupa mais tela no feed
- **Nenhum slide chapado.** Card de fundo liso é o sinal mais rápido de peça feita sem material.
  Todo slide tem imagem — inclusive o de fechamento e o de tabela comparativa
- **Nenhuma foto repetida.** No gerador, isso é uma asserção que quebra o build. Repetição de
  foto num carrossel é o que mais denuncia acervo curto
- **Gradiente, nunca painel sólido dominante.** Painel cheio na cor da marca foi testado e
  reprovado: a emenda reta corta o quadro em dois e engole a foto. Onde a copy precisa de fundo, é rampa.
  Uma faixa reta pode sobreviver, de propósito, como ponto de quebra da grade
- **O véu tem que ler na cor da marca.** Escurecer com preto puxa foto quente para o marrom.
  Usar uma rampa entre os tons escuros da própria paleta
- **Ajustar a altura do véu à quantidade de copy.** Véu que sobe demais lava a foto — e a foto
  costuma ser o assunto

### Arquétipos de capa

Um template único em 7 de 9 capas faz a grade ler como três faixas de texto na mesma altura.
A saída é ter **quatro ou cinco arquétipos** e distribuí-los para que nenhuma capa vizinha
— na horizontal ou na vertical — repita o do lado.

| | Arquétipo |
|---|---|
| **A** | foto plena, copy na base sobre gradiente |
| **A+** | foto plena, gradiente forte |
| **B** | foto plena, copy no topo, ficha na base |
| **E** | faixa sólida na base, foto limpa acima |
| **D** | split comparativo com rótulo |

**A posição do logo acompanha o arquétipo.** Onde o arquétipo se repete, quem separa é a
hierarquia interna.

### Seleção de foto por qualidade real

Antes de escolher, auditar dimensão e peso de todo o acervo e calcular o **fator de upscale**
para o formato final. Foto retrato costuma entrar sem ampliação; paisagem precisa.

**Foto ruim não vai para posição fixada.** No caso que originou este método, a capa da peça 1 — a mais vista do
perfil — ia usar uma imagem com ×1,88 de ampliação. Foi trocada.

**Eliminar por regra, sem discussão:** marca de terceiro no quadro, marca d'água de celular,
pessoa não identificada em primeiro plano.

---

## 3 · A grade, quando o entregável é um perfil inteiro

- **3×3 é uma peça única dividida em nove**, não um calendário
- **A faixa de cima é fixada.** O Instagram fixa até 3 posts — o tamanho exato de uma faixa.
  Com isso a grade não se desfaz no décimo post
- **Nada perecível na faixa fixada.** "Estamos de volta", "promoção de setembro", "feliz natal":
  um post fixado é a capa da empresa por tempo indeterminado
- ⚠️ **A ordem de publicação é invertida.** Os não fixados aparecem do mais recente para o mais
  antigo — então o que tem que cair embaixo é publicado primeiro. Errar isso desmonta a grade
- **Três atos, um por faixa:** quem somos · o que entregamos · o que fazemos

### Antes da primeira peça

Sempre, em qualquer conta: nome do perfil com palavra-chave indexável, bio que promete em vez
de listar serviço, link rastreado com origem na mensagem, arquivamento do que envergonha, e
**o baseline anotado**. Sem o retrato do antes, não há como provar o depois.

---

## 4 · A legenda

Estrutura que funcionou:

```
Abertura — a frase do dono, quando existir, palavra por palavra
O fato que sustenta
"O que é comum no mercado:"  → a dor, sem citar concorrente
"Como a <marca> trabalha:"   → a diferença, ancorada
Chamada de arraste apontando um slide específico
Assinatura curta
Hashtags
```

O bloco comparativo é o que mais rende: nomeia a dor sem atacar ninguém.

**A chamada de arraste tem que apontar o slide certo.** Quando a arte muda de versão, a
numeração muda junto — é o erro mais fácil de deixar passar.

### Hashtags — a fórmula

De 8 a 12 por peça, no fim da legenda:

| Camada | Quantas | Função |
|---|---|---|
| **Local** | 3–4 | é a camada que traz lead |
| **Método/assunto** | 3–4 | quem já pesquisa o tema |
| **Segmento** | 1–2 | o tipo de produto ou público |
| **Marca** | 1 | consolida o acervo |

Tag ampla de milhões de posts não ranqueia perfil pequeno e traz o público errado. Tag de marca
sem volume não distribui nada. **Nunca repetir o bloco idêntico em dois posts seguidos.**

---

## 5 · O processo

```
diagnóstico da conta  →  fundação do perfil  →  grade  →  peças (copy)
     →  artes  →  revisão do dono  →  versão final  →  entrega
```

### A revisão do dono tem duas naturezas, e a diferença importa

| | O que é | Como tratar |
|---|---|---|
| **Comentário** | ele escreve o que quer mudar | aplicar a copy, com liberdade de adaptar palavra e corrigir português |
| **Arte editada** | ele devolve a imagem já alterada | **a intenção está na imagem, não em texto** — ler o desenho e reproduzir a estrutura |

Arquivar os prints **na ordem cronológica da conversa** (a ordem dos arquivos costuma ser a da
rolagem, de baixo para cima) e mapear mensagem → peça → slide. Sem esse mapa, retorno de
WhatsApp vira boato duas semanas depois.

### A regra de tom, quando o dono escreve

**A voz do dono ganha do guia.** Se ele manda copy adjetivada e o guia da conta pede o oposto,
aplica-se a dele — e **registra-se a ressalva por escrito**. O guia continua valendo para tudo
que a marca escrever sem ele.

### O que fica registrado ao fim de um ciclo

1. **O que mudou por versão**, slide a slide, com o motivo
2. **O que foi reprovado no caminho** — vale tanto quanto o que foi aprovado, porque impede de
   testar de novo
3. **O que ainda depende do cliente**, separado do que depende de nós
4. **O custo assumido de cada decisão** (ex.: um zoom que estoura o teto de ampliação)

---

## 6 · Ferramenta

Gerador em **Python + Chrome headless**, feito no próprio projeto. Sem Node, sem Playwright (no
sistema, o `scripts/render.py` faz o mesmo papel com Playwright, e é o que o `/criativo` usa):

```bash
python3 gerar-artes.py /caminho/de/saida   # o gerador do projeto
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu \
  --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1350 \
  --screenshot=SAIDA.png "file:///caminho/SLIDE.html"
```

Com um índice `chave → caminho da foto` em JSON ao lado, o projeto inteiro é reconstruível a
partir de dois arquivos. **O script é a fonte de verdade da arte** — os `.md` de peça
descrevem a intenção e envelhecem; o gerador não.

**Story e capa de destaque:** mesma receita, `--window-size=1080,1920`. Capa de destaque
aparece como círculo de ~54 px no perfil — desenhar dentro de um círculo central de 660 px, e
manter as seis capas idênticas entre si. A uniformidade é o que faz o perfil parecer organizado
antes de alguém ler qualquer coisa.

---

## O que este método não cobre

Reels e vídeo (são do `/motion` e do `/editar-episodio`), publicação (é do
`/publicar-instagram`) e depoimento em vídeo (prova social se trata por protocolo separado).
