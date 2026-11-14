---
name: semana
description: >
  Começa a esteira de conteúdo do domingo (a marca pessoal e os produtos dele): puxa o que chegou no
  grupo do WhatsApp (temas e referências), lê a arquitetura das referências novas e guarda no banco,
  mostra os criativos de produto que a esteira fez na semana pra ele aprovar, faz a triagem do que a
  gente construiu e dá pra ensinar (marketing/ensinar.md), faz a pauta dos temas (e um questionário
  dirigido se ele gravou takes de lifestyle no meio da semana), a lista do que gravar (1 vídeo do
  YouTube + 2 ou 3 reels, cada um com o tipo), e, com tudo gravado, encadeia a máquina sem parar:
  /editar-episodio (com motion, voz e música pela receita do tipo), /pos-episodio (títulos e thumbs),
  /multiplicar (carrossel pelo /carrossel, story pelo /slide) até o calendário da semana seguinte, e
  mostra tudo pronto. Use quando ele chamar /semana, ou disser "bora a semana de conteúdo", "semana de
  conteúdo", "faz a pauta", "o que a gente grava hoje", "perguntas pra gravar", "fecha o conteúdo da
  semana", "calendário da semana que vem".
---

# /semana · a esteira do domingo

O sistema inteiro está em `marketing/esteira.md`; o jeito de criar, em `marketing/estrategia-conteudo.md`;
a receita de cada tipo de vídeo, em `marketing/formatos.md`. Esta skill pergunta, organiza e chama as
skills de cada passo, que mantêm as regras delas. **Sem meta de número.**

**O ritmo:** de segunda a sexta ele só joga tema e referência no grupo do WhatsApp dele (o nome em
`marketing/youtube/radar.toml`); a gravação é toda no domingo, o dia do `/semana`.

**Token com cuidado:** ler pelos scripts, que imprimem pouco; imagem só a que a ficha cita.

## 1. Abrir a semana

`marketing/semanas/<AAAA-MM-DD>/`, com a data do dia. Se já existe uma de até 2 dias atrás, continuar
nela. Semana em pausa (a linha "Onde parou" da `pauta.md` diz até quando): avisar e perguntar se volta.

## 2. Juntar (os robôs já fizeram a maior parte)

```bash
uv run --quiet --script scripts/esteira.py estado
python3 scripts/banco-referencias.py coletar      # o que chegou no grupo depois da noite
python3 -I scripts/semana-conteudo.py             # temas do grupo, radar, ideias, AirDrop
```

**O grupo em duas pilhas.** O radar (`marketing/youtube/scripts/radar.py`, toda sexta às 22h, sem
IA) lê o grupo e separa por palavra: o que é do produto (e print ou vídeo solto, sem legenda) vai pra
`projetos/infoprodutos/<produto>/marketing/do-grupo.md` (o produto de `[pilhas] produto` no
`radar.toml`; os criativos, passo 4); o resto (rotina, lifestyle, ideia, informação, roteiro) vai pra
`marketing/semanas/do-grupo.md`, que é a matéria-prima da pauta e da lista de gravação deste domingo.
Ler as duas desde a última semana aberta; foto da pilha só a que precisa. Caiu na pilha errada: mover
a entrada (recortar de um arquivo, colar no outro) e, se a palavra que faltou é recorrente, pôr no
`[pilhas]` do `marketing/youtube/radar.toml`. Sem produto configurado, tudo cai na de gravar.

## 3. O banco de referências

Cada linha "a analisar" de `marketing/referencias/banco.md`: escrever a arquitetura na ficha pelo
`marketing/referencias/COMO-LER.md` (é IA: acontece aqui, na sessão; o robô só coleta). Depois,
mostrar pra ele **em uma linha cada** o que as referências novas ensinam e onde vão entrar nesta
semana (no reel, na thumb, no criativo). É dali que sai o "como gravar" do passo 7.

## 4. Os criativos da semana (cada produto)

Pra cada produto com `marketing/concorrentes.md` (`<BASE>` = `projetos/infoprodutos/<produto>/`):

O banco de anúncios dos concorrentes (`<BASE>/pesquisa/anuncios/banco.md`) é coletado toda sexta às
19h, com a print de cada anúncio e os dias no ar. Primeiro, as fichas "a analisar" (o que é deles na
imagem, como funciona, por que converte), pela seção "Anúncio de concorrente" do
`marketing/referencias/COMO-LER.md`; depois `python3 scripts/concorrentes.py --base <BASE>
--refazer-fichas`. Em duas linhas pra ele: o que os concorrentes estão repetindo e o anúncio que está
há mais tempo no ar. Candidato novo em `anunciantes.md` que vende parecido: perguntar se entra na lista.

O que ele mandou no grupo sobre o produto (`<BASE>/marketing/do-grupo.md`, desde a última semana): em
uma linha cada, o que serve pra rodada (dor, ângulo, anúncio pra transplantar ou fugir). Isso entra
no briefing da rodada junto com o banco de anúncios.

`<BASE>/marketing/criativos-ativos.md`, "As rodadas":
- **Pra aprovar:** mostrar os PNGs de cada variação (uma imagem só, montada com as variações lado a
  lado), o que cada uma testa e o que os revisores disseram. Ele escolhe quais sobem; a rodada vira
  "aprovada (V1, V3)" e a linha da `marketing/fila.md` muda junto. Subir no Meta é dele
- **A rodada da semana ainda não saiu** (o `/abrir` de domingo dispara; se não disparou, atrasou ou
  parou): disparar agora o agente `criativos` em segundo plano, pelo "O lote de criativos do domingo"
  de `marketing/esteira.md`, enquanto a semana segue, e mostrar as peças na mesa (passo 9): no fim de
  semana, os criativos saem escritos e ele só aprova

Sem produto: o passo some.

## 5. A triagem do que dá pra ensinar

O que a gente construiu e funciona vira ideia de vídeo e passa por uma triagem todo domingo. As
ideias e as 7 perguntas estão em `marketing/ensinar.md`; a linha "Pra ensinar" do passo 2 diz quantas
esperam. Pra cada uma "na triagem" ou "guardada": responder as perguntas por conta própria (a prova se
confere no arquivo que a linha cita) e mostrar uma linha por ideia: **o que é · o veredito · por
quê** (e "vira produto?", quando couber). Ele decide em uma palavra por ideia:

- **grava:** vira pergunta da pauta (passo 6) e item da lista de gravação (passo 7), explicativo, com a
  tela pra gravar; conta dentro de 1 YouTube + 2 ou 3 reels, não soma
- **guarda** ou **descarta:** com o que falta ou o motivo

O estado muda em `ensinar.md` e o resultado vai pra `pauta.md` ("A triagem").
Nada esperando: o passo some.

## 6. A pauta

Uma mensagem só, com **de 5 a 7 perguntas** curtas, numeradas, uma linha cada:
- **Os temas do grupo** (passo 2): a opinião dele, o que viveu com aquilo, por que mandou
- **As ideias do inbox** (`marketing/youtube/ideias/inbox.md`) que ainda não viraram vídeo
- **O que saiu da triagem pra gravar** (passo 5): o que ele fez, por que fez, o que mudou desde que funciona
- **Takes de lifestyle no meio da semana** (vídeos no AirDrop): um **questionário dirigido** sobre
  eles, pra virar conteúdo: o que era, onde, por que gravou, o que quer contar daquilo, o que
  sentiu. Antes, importar e transcrever pelo `/editar-episodio` (local e grátis) e olhar uma folha de
  quadros por take
- O que andou nos produtos dele

Ele responde por voz, do jeito que vier. Gravar em `pauta.md`: perguntas e respostas **nas palavras
dele**, sem polir. A `pauta.md` é a origem de todo fato da semana: número, horário e resultado só
entram se estiverem lá.

## 7. A lista de gravação

Das respostas sai **o que gravar hoje: 1 vídeo do YouTube + 2 ou 3 reels**, não mais. Cada item:

> **Peça** (YouTube ou reel) · **tipo** (lifestyle, treino, fala, explicativo, produto: `formatos.md`) ·
> **perguntas pra câmera** (de 3 a 5 no longo, 1 por reel) · **como gravar** (cenário e
> enquadramento, tirados de uma referência do banco, com o número dela) · **tela** (se é explicativo
> sobre uma tela: gravar a tela também, pro mockup, sem chave, token nem senha à vista)

Pergunta, nunca roteiro. Lembrete em uma linha: iPhone na horizontal pro YouTube e em pé pro reel, 4K,
olhando pra lente, começa pela resposta, errou: "pato amarelo" e repete. Guardar a lista na
`pauta.md`. Ele grava tudo ali e manda por AirDrop.

## 8. A máquina (sem parar entre os passos)

Com os vídeos no AirDrop, encadear sem perguntar de novo. A lista de gravação vai junto: é ela que diz
qual vídeo é qual peça e de que tipo (o editor não adivinha tema).

1. `/editar-episodio`: o YouTube e os reels da lista, cada um pela receita do tipo (motion só onde a
   receita manda, mockup só quando a fala é sobre uma tela, voz pelo `/voz`, música pelo clima do tipo)
2. `/pos-episodio`: 3 títulos, descrição, capítulos e as 3 thumbs
3. `/multiplicar`: completa os reels até 3 com cortes do longo, o carrossel pelo `/carrossel` e o
   story pelo `/slide`
4. O calendário (passo 10)
5. Revisores: legendas e textos pelo `revisor-copy`; a semana inteira pelo `revisor-marca`

Cada peça pronta entra na `marketing/fila.md` como "pra aprovar". Sessão que acabou no meio: escrever na
`pauta.md` em que passo parou (`**Onde parou:**`). O `/abrir` mostra.

## 9. A mesa (mostrar tudo pronto)

Uma mensagem só, com o caminho de cada coisa: o vídeo do YouTube (vN), os reels, as 3 thumbs numa
imagem só, o carrossel, o story e o calendário. Ele assiste e aprova, ou pede ajuste por texto (com o
tempo da versão). Aprovado: a fila muda pra "aprovada".

## 10. O calendário

É a tabela do que posta em que dia na semana seguinte, YouTube e Instagram juntos:
`marketing/semanas/<data>/calendario.md`.

| dia | hora | rede | peça | arquivo | legenda | status |
|---|---|---|---|---|---|---|

Legenda na voz dele (`_memoria/preferencias.md`). Ritmo de partida: o vídeo e o story no mesmo dia,
os reels em dias alternados, o carrossel no sábado. Hora só se ele tiver uma preferida. O que é dele no
fim, em lista curta: subir o YouTube com o pacote do `/pos-episodio`, subir no Meta os criativos
aprovados e agendar o Instagram (ou pôr na fila do `/publicar-instagram`).

## 11. Fechar

Uma linha do que saiu (episódio, reels, carrossel, story, criativos aprovados) e oferecer o `/atualizar`.

## Regras

- Pergunta, nunca roteiro. Ele fala do jeito dele
- 1 YouTube + 2 ou 3 reels por semana, não mais
- Sem meta de número; a leitura do que funciona vem com o tempo (`estrategia-conteudo.md`)
- Nunca dado de cliente (nome, print, número), nem na pauta
- Produto aparece como parte da rotina na marca pessoal, nunca como anúncio. Criativo de venda é do
  produto, na marca dele, sem o nome nem o rosto do dono (a marca pessoal não entra em peça de produto)
- Referência é estudo: nenhuma imagem do banco entra em peça
- Texto em português, sem travessão. Número só com origem (a `pauta.md` conta como origem)
