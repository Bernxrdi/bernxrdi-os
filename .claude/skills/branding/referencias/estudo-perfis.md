<!-- quem lê: o /branding no modo REFERÊNCIAS; o /criativo e o agente criativos leem o estudo.md que sai daqui. Teto: ~140 linhas. -->
# Estudo de perfis do Instagram · o roteiro e o modelo

Pra que serve: ver, nos perfis que ele escolheu, o que dá pra **transplantar** pro mundo da marca
(o design do feed, os formatos, os ganchos, o ritmo) e o que **não** pegar. Ninguém é copiado:
"Imitar um é cópia; imitar vários é moodboard" [WB p193], e "não copie, transplante": a essência
levada pro contexto da marca [WB p216]. Estudar também forma o gosto: ter bom gosto é ter sido
"exposto a um milhão de coisas boas" [WB p231].

## A lista de perfis

`<BASE>/identidade/perfis-referencia.md`. Ele escolhe; o Claude sugere só se ele pedir. Formato
(o script lê o `@` da primeira coluna):

```
| perfil | o que olhar ali | lado | desde |
|---|---|---|---|
| @fulano | carrossel com foto dele e texto curto por cima; o ritmo | nicho | AAAA-MM-DD |
| @revista | a luz e o espaço vazio das fotos de casa | fora | AAAA-MM-DD |
```

**Lado:** nicho (o mesmo assunto) ou fora (outro assunto, a mesma sensação). Mistura boa: de 3 a 5
do nicho e de 1 a 3 de fora. Até uns 8 no total, pra não virar ruído.

## A leitura (economiza token)

1. `perfis.md`: a comparação entre todos, uma tabela
2. Por perfil: o `dados.md` (ritmo, formatos, o que rende, a primeira linha de cada legenda), o
   `painel-<perfil>.png` (a grade numerada, ★ nos que mais renderam), o `destaques-<perfil>.png` (os
   3 carrosséis que mais renderam, slide a slide) e o `tela.png` (bio, destaques, a grade como
   aparece no celular)
3. Um post sozinho (`<perfil>/posts/NN.jpg`, `<perfil>/slides/NN-SS.jpg`) só quando precisar do
   detalhe: o peso da fonte, a margem, onde o texto senta

Coleta sem sessão traz só a grade, sem data nem interações: serve pro visual, não pra dizer o que rende.

## O que tirar de cada perfil (sete linhas, não mais)

1. **O mundo dele numa frase:** a ideia que volta em quase todo post (os motivos recorrentes
   [WB p92–p93])
2. **Os ativos que se repetem** (2 ou 3): cor, objeto, enquadramento, tipografia, bordão. É o que faz
   reconhecer o post sem ver o nome [WB p94–p100]
3. **O sistema visual:** a grade (o que se repete e o que varia: "consistência em cada detalhe, não
   na repetição" [WB p251]); a paleta; a fonte e como o texto senta na arte (tamanho, caixa, onde
   fica, quanto texto); o sistema de fotos (aberto, médio, close e um inesperado [WB p441–p457]); a
   técnica de direção de arte que mais aparece (`worldbuilding.md` §26); no carrossel, a capa, o
   miolo e o fecho
4. **Formatos e ritmo:** o mix e os posts por semana (do `dados.md`)
5. **O que rende:** o que os ★ têm em comum que o resto não tem (formato, tema, rosto ou não, texto
   na capa, a primeira linha da legenda). **Contar, não achar:** "4 dos 5 ★ são carrossel com rosto
   na capa". O número é do perfil dele: não vira meta nem promessa nossa
6. **O registro e o desejo:** carisma (falado) ou glamour (imagem) [GL p93–p95]; aparecem a vida
   depois, o mistério e a graça? [GL p9, p29]
7. **Transplantar e não pegar:** a essência que serve pro nosso mundo; o que bate no "nunca" do
   design-guide, nas regras e no "com o que não associar" do mundo, na voz (guru, choque, ironia,
   "fique rico") ou no que ele não vive

## O cruzamento (é aqui que o estudo fica inteligente)

- **A convenção:** o que 3 ou mais perfis do nicho repetem. É o piso da categoria: seguir tudo é
  ficar igual. Dá pra cumprir a convenção no formato e ser distinto no resto (distintividade antes de
  diferença [WB p94–p95])
- **O que só um faz, e rende (★):** candidato a transplante, sempre misturado com outro perfil ou
  levado pra outro contexto
- **O espaço vazio:** o que nenhum faz e o nosso mundo pode ocupar, a lacuna do posicionamento
  [WB p90–p91]
- **O de fora:** o que o perfil de outro assunto traz e nenhum do nicho tem (a luz, a cena, o jeito
  de compor). "Tente encontrar 'coisas que não deveriam estar lá'" [WB p229]

## Os transplantes (de 4 a 8)

Cada um: **o quê** (a técnica ou o padrão) · **de onde** (perfil e números dos painéis: de pelo
menos dois perfis, ou de um só levado pra outro contexto) · **como fica no nosso mundo** (dentro do
design-guide e das regras; os nossos ativos continuam lá) · **em que peça entra** (post único,
carrossel, capa de reels, story, a grade inteira) · **o que testa**.

**O teste da troca ao contrário:** se a peça feita com o transplante passaria por post daquele
perfil (mesma composição, mesma cor, mesmo jeito de texto), é cópia. Refazer.

## O modelo do estudo.md

Grava em `<BASE>/identidade/referencias/instagram-<AAAA-MM-DD>/estudo.md`, ao lado dos painéis.

````
<!-- estudo de perfis · <marca> · <AAAA-MM-DD> · estado: rascunho | aprovado em <data> -->
# Estudo de perfis · <marca> · <data>

> Perfis: @a, @b, @c (nicho) · @d (fora). <N> posts de cada, painéis nesta pasta.
> Referência é estudo: nenhuma imagem daqui entra na peça.

## Em uma frase
O que aprendemos e pra onde isso leva o feed.

## Perfil a perfil
### @a · <o mundo dele numa frase>
- Ativos · Sistema visual · Formatos e ritmo · O que rende (com a contagem) · Registro e desejo
- Transplantar: … · Não pegar: …

## O cruzamento
- Convenção · Só um faz · Espaço vazio · O de fora

## Os transplantes
| # | o quê | de onde (perfil e nº) | como fica no nosso mundo | entra em | testa |

## Não pegar
- …

## A direção do feed (o pitch em cinco linhas [WB p296])
1. O tom: "Este conceito transmite …, como …"
2. Algo familiar com um toque: "Pense em …, mas com …"
3. A ideia numa frase
4. As referências (perfil e número no painel)
5. A impressão que fica

## As próximas peças
| # | formato | ideia | gancho | transplante | técnica | o que testa | quem faz |
(quem faz: /criativo pra post único, capa de reels e story · /carrossel · /motion)

## Pro design-guide (proposta; só muda com o ok dele)
- …

## Perguntas pra ele
- …
````

Antes de mostrar: o teste dos cinco segundos no pitch (numa sala de gente distraída, entenderiam?)
[WB p293] e a revisão do `revisor-marca`.
