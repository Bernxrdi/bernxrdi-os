---
name: editar-episodio
description: >
  Edita o episódio do canal do YouTube e os reels do Instagram da marca pessoal: puxa os vídeos do
  AirDrop pro bruto, transcreve, monta o plano (corta silêncio, gaguejada, repetição e o "pato
  amarelo"), escolhe o trecho bom olhando quadros e entrega direto o vídeo definitivo (corte, legenda
  e, quando o trecho pede, motion em cena cheia pelo /motion), sem versão intermediária. Também refaz
  com os ajustes que ele pedir por texto. Use quando ele chamar /editar-episodio, ou disser
  "edita o vídeo", "mandei os vídeos", "já mandei por AirDrop", "faz a v1", "corta o vídeo",
  "ajusta a v1", "tira o trecho", "refaz o vídeo", "aprovei a versão".
---

# /editar-episodio · os passos 4 a 6 do canal

O fluxo inteiro está em `marketing/youtube/CLAUDE.md`. Comandos rodam da raiz do workspace com
`uv run marketing/youtube/scripts/canal.py <comando>` (abaixo, só `canal.py`). Antes de tudo,
ler `marketing/youtube/contexto/aprendizados.md` (nasce no primeiro ajuste) e a receita dos tipos,
`marketing/formatos.md`. Os scripts acham a pasta dos vídeos (`~/Movies/<o @ dele>/`) pela linha
`**@ principal:**` de `marketing/estrategia-conteudo.md` (ou do `_memoria/empresa.md`); vazia, eles
param e dizem o que preencher.

**O que sai por semana: 1 vídeo do YouTube + 2 ou 3 reels, não mais.** Cada peça tem um tipo
(lifestyle, treino, fala, explicativo, produto), e o tipo decide motion, mockup e música.

**Como o Claude edita:** não assiste nem ouve. Corta pela transcrição (palavra por palavra) e pelo
silêncio do áudio, e "vê" por folhas de quadros (`canal.py folha`), que ele lê como imagem. Folha
custa conta: uma por cena de rotina e uma da versão pronta, não mais.

**A fala dele:** pra escolher corte e escrever frase na voz dele, a seção "Na fala" de
`_memoria/preferencias.md`. Ainda vazia (primeira gravação): ler a transcrição inteira, anotar as
marcas da fala dele (sotaque, "tu" ou "você", bordão, muleta, jeito de abrir e fechar frase) e, no
fim, propor essas linhas pra "Na fala" (o `/atualizar` grava).

## Passo 1 · Achar o episódio e o espaço
**Quem diz qual vídeo é qual peça é a lista de gravação** (`marketing/semanas/<data>/pauta.md`, do
`/semana`): cada peça com o tema, o tipo e as perguntas. O editor segue a lista e não escolhe tema
sozinho. Chegaram vídeos sem lista (ele mandou solto): antes de cortar, transcrever e mostrar **o
mapa** numa mensagem só (cada clipe: o que ele fala em meia linha, o tema, o tipo e a peça
proposta: YouTube, reel 1, reel 2, fora) e esperar o ok, que pode ser de uma palavra.

Sem roteiro, o episódio nasce aqui: se não há episódio aberto pros vídeos que chegaram,
`canal.py novo <assunto>` (o assunto que ele disser; sem assunto, `semana`).
`canal.py estado <ep>` (o mais recente em `episodios/`, se ele não disser) e `canal.py espaco`.
Bruto novo precisa de uns 3x o tamanho dele livre. Faltou: dizer quais episódios antigos ocupam
espaço e perguntar se pode apagar o bruto deles (`/multiplicar`, passo 7).

## Passo 2 · Importar
`canal.py importar <ep>` lista os vídeos de `~/Downloads` (onde o AirDrop cai). Os que forem
claramente do episódio (gravados desde o último episódio fechado): mover com
`canal.py importar <ep> <arquivo> ...` e dizer quais foram. Ficou dúvida: perguntar.

## Passo 3 · Transcrever e planejar
1. `canal.py transcrever <ep>`. Se avisar HDR, dizer uma vez pra desligar o Vídeo HDR no iPhone.
2. `canal.py plano <ep>` gera `plano-de-edicao.json` e `lista-de-cortes.md`.
3. Refinar o plano (editar o JSON):
   - **o fio (não tem roteiro):** ler a transcrição de todos os clipes e montar a ordem. Abre com
     o gancho (a frase mais forte que ele disse, nos primeiros 5 s), agrupa por assunto, tira o
     que não leva a lugar nenhum (volta, repetição, assunto que morreu no meio) e fecha numa
     frase-soco dita por ele. Assunto bom que não cabe no fio: marcar na lista de cortes como
     corte pro Instagram ou começo do próximo episódio
   - **erros:** conferir na lista se o texto apagado é mesmo o take errado
   - **take repetido inteiro:** fica o melhor (em geral o último); no outro, `"usar": false`
   - **rotina:** `canal.py folha <ep> <clipe>`, ler a imagem e escolher o trecho bom (estável,
     com luz, a ação visível; sem o começo e o fim tremidos), 3 a 8 s por cena. Pôr em `trechos`
     e tirar o `revisar`. Take de treino: medir o movimento antes (`python3
     marketing/youtube/scripts/movimento.py <ep> <clipe> ...`) e usar só o que tem ação
   - **gaguejada e repetição saem todas:** a transcrição comum esconde ("limpa" o "ele ele", o
     "né", o "hã..."). Pra achar: Whisper de novo com prompt de hesitação
     (`--initial-prompt "Então, é... né? hã... tipo, ele ele vai, o o cliente, tá?"`), palavra
     esticada (mais de 0,6 s numa palavra curta) e a energia do áudio. Trecho que tem muita: escolher
     outro. Recomeço ("ele vai ter... hã... ele vai ter esquecido"): fica só o recomeço. Depois de
     cortar, a mesma transcrição literal sobre a versão é a prova: tem que sair limpa
   - **tipo:** `"tipo"` no topo do plano (da lista de gravação ou do mapa). A receita do tipo vale pro resto
   - **música, automática pelo tipo:** `python3 marketing/youtube/scripts/reel/biblioteca-musica.py
     escolher <tipo> --ep <ep>` devolve o JSON que vai em `"musica"` no plano (faixa liberada da Mixkit, no
     clima do tipo, sem repetir na semana; o reel calibra pelo `abaixo_db`, o longo pelo `volume`). Ele troca
     se quiser (`/musica`). Pediu música famosa: sai sem música e o calendário diz qual pôr pelo app.
     Nunca gerar trilha
   - **voz:** o reel passa pelo Sidon no `finalizar.py`. No longo, o render ainda não aplica o `/voz`:
     até isso entrar no `canal.py`, rodar o `/voz` no áudio antes do definitivo (uns 3 s por segundo de áudio)
4. `canal.py plano <ep> --so-lista` reescreve a lista com os ajustes.

## Passo 4 · Renderizar o definitivo e conferir
**Uma entrega só: o vídeo definitivo.** Nada de versão só com corte, só com legenda ou só com motion
pra ele aprovar por partes: corte, legenda, motion (quando cabe) e áudio saem juntos na mesma vN.
Base interna pro acabamento (`canal.py render <ep> --versao base`) pode existir, mas não é entregue e
sai na aprovação.
`canal.py render <ep>` gera `~/Movies/<o @ dele>/<ep>/editado/vN.mp4` e o retrato da versão em
`episodios/<ep>/versoes/vN.json`. Conferir com `canal.py folha <ep> vN` antes de entregar: ordem
certa, nenhum quadro preto, nada cortado no meio de uma ação.

## Passo 5 · Entregar
Caminho do vídeo, duração e o resumo da lista de cortes (erros tirados, quanto saiu, o que ele deve
olhar com atenção). Pedir os ajustes por texto, com o tempo da versão que ele assistiu.

## Passo 6 · Ajustes
- O tempo que ele cita é da versão vN. Pra achar no bruto: em `versoes/vN.json`, o segmento com
  `saida_inicio <= t`; tempo no clipe = `inicio + (t - saida_inicio)`.
- Ajustar o plano e renderizar a próxima versão (`canal.py render <ep>` cria v2, v3...). **A versão
  nova apaga a anterior na hora** (o `canal.py render`, o `canal.py motion` e o `scripts/reel/finalizar.py`
  já fazem): no disco fica só a última entregue, o bruto e a base interna.
- **Todo ajuste vira linha** em `marketing/youtube/contexto/aprendizados.md`:
  `AAAA-MM-DD · <ep> · o que ele pediu → o que muda daqui pra frente`.
- Ajuste que se repete (corte seco demais, pausa curta demais) vira parâmetro: mudar em
  `parametros` do plano e propor mudar o `PARAMETROS_PADRAO` do `canal.py`.

## Passo 7 · Motion (dentro do definitivo, quando o tipo pede)
**Pelo tipo** (`marketing/formatos.md`): lifestyle, treino e fala vão sem motion (no máximo o fecho);
explicativo leva motion só nos picos (o número, a lista, o antes e depois, o passo que precisa ser
visto); produto leva o modo B. **Mockup** (a tela real num iPhone ou MacBook) só quando a fala é sobre
uma tela; explicação de ideia leva tipografia e número. O acabamento é o da receita (padrão Apple:
aparelho realista, movimento com mola, respiro, uma cor de destaque). Quando entra, é **cena cheia** (a tela inteira
vira a animação e volta pro rosto dele), nunca caixa de texto por cima do rosto. Por cima do rosto,
só a legenda. Seguir a skill `/motion` com os tempos das palavras da base interna; o vídeo sai junto,
no passo 4. Ajuste depois: refazer a base, recalcular os tempos e renderizar o definitivo de novo.

## Reel gravado em pé (Instagram)
Vídeo vertical pro Instagram passa pela mesma máquina: um episódio por reel (`canal.py novo
<assunto>`); vários reels do mesmo bruto, o bruto entra por link (`ln`, sem cópia). Gravação longa
(treinamento, conversa) rende vários reels: escolher os trechos mais limpos e com ideia que se
sustenta sozinha. Scripts em `marketing/youtube/scripts/reel/`:
1. `episodios/<ep>/trechos.json` (janela de cada emenda e o que "tirar" de dentro; modelo em
   `templates/motion/reel-cenas/chat-e-resultado/trechos.json`) →
   `uv run .../reel/montar-plano.py <ep>` (emenda e pausa pela energia do áudio, limiar −30 dB) →
   `canal.py render <ep> --versao base`
2. `episodios/<ep>/motion-fonte/`: `reel.json` (deixas, correções da legenda, destaques) e, se tiver
   motion, `cenas.html`, `cenas.css` e `roteiro.js` → `python3 .../reel/montar-motion.py <ep> reel base`
   (Whisper literal sobre a base, legenda e cenas no modelo `templates/motion/reel-base.template.html`)
3. `npx hyperframes render` no projeto (`trabalho/reel/`) → `python3 .../reel/finalizar.py <ep> reel vN base`
   (voz restaurada pelo Sidon, a `/voz`; música só se ele escolheu, calibrada; −14 LUFS): sai o
   definitivo `editado/vN.mp4` e a versão anterior some
Legenda a 620 px do pé, no peito (o vídeo sobe 140 px). Cenas que já deram certo:
`templates/motion/reel-cenas/` (o README diz o que é cada uma; `chat-e-resultado/` é o padrão:
explicativo e completo). **Final em motion:** `"outro": {"segundos": 2.6, "linhas": [...]}` no
`reel.json` liga a cena final de curtir e compartilhar, assinada com o @ dele.
**Gravação longa (treinamento, conversa):** antes de cortar, fazer o mapa do vídeo inteiro (horário, o que
ele fala, limpo ou com gaguejada, o que não pode entrar) e deixar ele escolher os trechos.

## Passo 8 · Aprovou
1. Gravar `"aprovada": "vN"` no topo do `plano-de-edicao.json`.
2. Na mesma hora, sem perguntar de novo: `canal.py apagar-bruto <ep> --sim --manter vN`. Sai o
   bruto, o `trabalho/` e as outras versões; fica a aprovada (e a base dela, se tiver motion), os
   cortes de `cortes-instagram/` e o texto do episódio. Dizer quantos GB liberou.
3. Episódio do YouTube: seguir pro `/pos-episodio`. Reel: entregar o arquivo final.

## Regras
- 1 vídeo do YouTube + 2 ou 3 reels por semana. A lista de gravação manda; sem lista, o mapa antes do corte
- O tipo de cada peça decide motion, mockup e música (`marketing/formatos.md`)
- Peça pronta entra na `marketing/fila.md` como "pra aprovar"; aprovada, muda lá também
- O bruto só sai na aprovação (passo 8), e aí sai sozinho. Antes dela, nunca: ajuste no corte
  precisa dele. "Aprovei" que vale é o dele, dito no chat, com a versão.
- Só dizer que está pronto depois de renderizar e olhar a folha da versão.
- Entrega é sempre o definitivo, uma versão só.
- Nada acumula no disco: versão nova apaga a anterior; quando o definitivo sai, sai também o arquivo
  de trabalho (cache do HyperFrames, animação intermediária, WAV, folha de conferência). Teste e
  prévia de conferência vão pra `trabalho/` e somem junto.
- Nada de caixa de texto por cima do rosto dele; motion é cena cheia, e só onde o trecho pede.
- Nunca dado de cliente no vídeo (nome, print, número): o trecho sai.
- DaVinci só se ele achar a v1 fraca (instalar é parte manual dele).
