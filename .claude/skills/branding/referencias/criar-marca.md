<!-- quem lê: o /branding no modo CRIAR (marca ou canal do zero). Teto: ~130 linhas. -->
# Criar uma marca (ou um canal) do zero · o roteiro

O objetivo: reconhecer as informações necessárias pra fazer um bom brand e ir arquitetando, do
público ao design, chamando os agentes certos. Todas essas coisas têm que estar na ponta da língua.

## O que um bom brand precisa (o diagnóstico)

Preencher o estado de cada linha (tem, rascunho, falta) e de onde saiu. A ordem do trabalho é o que
falta, de cima pra baixo.

| # | peça | a pergunta | de onde sai |
|---|---|---|---|
| 1 | o produto | o que faz de verdade? quais os diferenciais? | o README, o produto rodando |
| 2 | o público | quem compra, onde está, como fala? | a pesquisa (abaixo) |
| 3 | o melhor público | onde os diferenciais valem mais? | o cruzamento (abaixo) |
| 4 | os concorrentes | o que dizem, onde anunciam, quanto cobram, qual o espaço vazio? | sites, lojas, Biblioteca de Anúncios |
| 5 | o posicionamento | a lacuna, a discordância, o oposto do que todos fazem | CONSTRUIR, passo 3 |
| 6 | a big idea e o mundo | a ideia, as regras, os personagens, os ativos | CONSTRUIR |
| 7 | a voz | como fala, as palavras do mundo, o que não diz | o mundo + a voz do cliente |
| 8 | a identidade visual | cor, fonte, texto na arte, foto, o que nunca fazer | `design-guide.md` |
| 9 | a cara no canal | usuário, foto, bio, destaques | a linha editorial |
| 10 | a linha editorial | pilares, formatos, ritmo, os 9 primeiros posts | a linha editorial |
| 11 | as referências | perfis e peças que inspiram | o banco e o modo REFERÊNCIAS |
| 12 | as provas | demonstração, dado público, depoimento real | só o que existe |

## Onde o público está (as fontes e como chegar)

| fonte | o que dá | como |
|---|---|---|
| busca na web | dado público (IBGE, órgãos e associações do setor, pesquisas), notícia | WebSearch; cada número com link e data |
| Reddit, fóruns, grupos | a dor nas palavras deles | WebSearch (`site:reddit.com ...`) e WebFetch da conversa |
| avaliações das lojas de app | o que irrita nos concorrentes, as palavras exatas | App Store e Google Play pelo site; copiar como está, com nota e data |
| comentários do YouTube e do Instagram | o que perguntam, o que elogiam | `yt-dlp --write-comments --skip-download` no vídeo do nicho; o post pelo `scripts/perfis-instagram.py --post` |
| Biblioteca de Anúncios da Meta | o que os concorrentes anunciam | `scripts/referencias.py --fontes meta`, buscando pelo nome |
| perfis e canais do nicho | o que rende pra esse público | `scripts/perfis-instagram.py` · `scripts/banco-referencias.py url <link>` |
| ele | a experiência dele com o produto e com o público | perguntar uma vez, no fim |

Toda afirmação sobre o público leva a fonte (link e data); sem fonte é `[HIPÓTESE]`. Se a BASE já
tem uma persona com fonte em `<BASE>/pesquisa/`, ela é o ponto de partida e o modelo da saída.

**Saída:** `<BASE>/pesquisa/publico-<AAAA-MM-DD>.md`, com quem é (até 2 personas, nome fictício), a
dor e o desejo nas palavras deles (com a fonte), onde estão on-line, as objeções com a resposta
verdadeira e as palavras que usam e não usam.

## O melhor público pelos diferenciais

Uma tabela: cada linha é um diferencial do produto (o README manda), cada coluna um segmento do
público. Em cada célula, quanto aquilo pesa pra esse segmento (alto, médio, baixo) e a prova (uma
avaliação, um dado). O público principal é a coluna com mais "alto" que dá pra alcançar com o
orçamento dele; o segundo vem logo atrás. Dizer também **quem não é** o público.

## A identidade visual (quando não existe)

1. **Moodboard:** de 6 a 10 referências do banco e do estudo de perfis ("imitar vários é moodboard")
2. **Cor:** os neutros e uma cor de destaque, em hex; texto com contraste de pelo menos 4,5:1
3. **Fonte:** Google Fonts, licença livre (OFL); uma família, dois pesos (fino e grosso); a regra do
   texto na arte (o método de peça: caixa baixa, a palavra-chave em negrito na cor de destaque)
4. **Imagem:** foto, 3D ou ilustração; a luz; o que nunca (gradiente, sombra pesada, foto de banco,
   segunda cor de destaque)
5. **Os ativos:** 2 ou 3 que se repetem em tudo (uma cor, um objeto, um enquadramento)
6. **O teste:** 3 peças pelo `/criativo` (um post, um story, uma capa), o `revisor-marca` e o ok dele.
   Só então o `design-guide.md` nasce (a estrutura do `identidade/design-guide.md` em branco; exemplos
   preenchidos em `templates/identidade/exemplos/`)

## A linha editorial de um canal (o modelo do arquivo)

`<BASE>/marketing/linha-editorial-<canal>.md`:

```
<!-- linha editorial · <marca> no <canal> · <data> · estado: rascunho | aprovada em <data> -->
# Linha editorial · <marca> no <canal>

## O papel do canal (uma frase)
## O público (o principal) e o que ele ganha seguindo
## Os pilares (de 3 a 5): o que entra, o formato, quantos por semana, um exemplo
## O ritmo da semana
## A cara: usuário, nome, foto, bio (até 150 caracteres), link, destaques
## A grade de abertura: os 9 primeiros posts (tipo, ideia, gancho, a referência do banco)
## O que medir (sem meta de número se ele não pediu)
## Não fazer
```

## Os agentes que entram

- `revisor-marca`: cada bloco antes de chegar nele
- `revisor-copy`: bio, legendas e qualquer texto que sai
- `criativos`: o teste visual e o primeiro lote de peças
- `general-purpose`: pesquisa larga, quando uma passada só não cobre (custa token: só quando precisa)
