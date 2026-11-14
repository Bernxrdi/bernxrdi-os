---
name: multiplicar
description: >
  Transforma o episódio aprovado do canal do YouTube da marca pessoal na semana do Instagram:
  escolhe 2 ou 3 cortes com gancho (e diz por quê), gera os verticais 9:16 com legenda queimada, faz
  o carrossel e o story pelo /carrossel e pelo /slide, e monta o calendário da semana com as
  legendas. Use quando ele chamar /multiplicar, ou disser "faz os cortes", "cortes pro instagram",
  "reels do vídeo", "semana do instagram", "calendário da semana", "carrossel do episódio",
  "fecha a semana".
---

# /multiplicar · os passos 9 a 11 do canal

O fluxo inteiro está em `marketing/youtube/CLAUDE.md`. Comandos rodam da raiz com
`uv run marketing/youtube/scripts/canal.py <comando>` (abaixo, só `canal.py`). Antes de tudo, ler
em `marketing/youtube/contexto/` o que existir: `padroes-multiplicacao.md`, `tom-de-voz.md`,
`aprendizados.md`. Precisa da `transcricao.json` do `/pos-episodio`.

## Passo 1 · Escolher os cortes
**O teto é 3 reels na semana, contando os que vieram da lista de gravação** (2 a 3 reels só, pra não
ficar pesado). Já tem 3: nenhum corte, segue pro carrossel. Senão, ler `transcricao.md` e escolher só
os que faltam:
- **até 90 s** (limite da API do Reels), uma ideia só
- **começa no gancho**, sem precisar de contexto do vídeo longo
- **termina na frase-soco**

Escrever `episodios/<ep>/cortes.json`, com os tempos tirados de `transcricao.json` (início da
primeira palavra menos 0,1 s; fim da última mais 0,3 s):
```json
[{"id": 1, "inicio": 12.4, "fim": 71.9, "gancho": "<primeira frase>",
  "porque": "<por que se sustenta sozinho>", "destaques": ["<palavra-chave>"],
  "legenda": "<texto do post>"}]
```
Uma palavra-chave por corte (no máximo duas), que aparece na cor de destaque na legenda queimada
(`LEGENDA_DESTAQUE` no `canal.py`).

## Passo 2 · Gerar e conferir
`canal.py vertical <ep>` gera `~/Movies/<o @ dele>/<ep>/cortes-instagram/corte-NN.mp4` com o rosto
centralizado sozinho. Juntar as prévias (`trabalho/vertical/cNN/previa.jpg`) numa imagem e ler:
rosto inteiro no quadro, legenda legível. Rosto fora: pôr `"centro_x": 0.0 a 1.0` no corte e rodar
`canal.py vertical <ep> --so <id>`.

## Passo 3 · Carrossel
Chamar o `/carrossel` com o Passo 0 já respondido (a marca pessoal) e o destino fixo
`marketing/youtube/episodios/<ep>/carrossel/` (mostrar o caminho, como a skill pede). A ideia
central do episódio, um slide por ideia; o último convida pro vídeo longo.

## Passo 4 · Story
Chamar o `/slide` (9:16, tema escuro), com um quadro do vídeo (`canal.py frame <ep> vN <tempo>`) e
uma frase convidando pro vídeo novo. Destino: `marketing/youtube/episodios/<ep>/stories/`. O link do
YouTube entra pelo adesivo de link, que ele põe no próprio Instagram.

## Passo 5 · Legendas e calendário
- Legenda de cada post na voz dele (`_memoria/preferencias.md`): até dois emojis, convite pro vídeo
  completo. Passar pelo agente `revisor-copy`; cortes, carrossel, story e legendas juntos passam
  pelo agente `revisor-marca` (a marca pessoal) antes do calendário
- `episodios/<ep>/calendario.md`: tabela com dia, hora, rede, peça, arquivo e legenda pronta.
  Ritmo de partida: vídeo e story no mesmo dia, Reels em dias alternados, carrossel no sábado.
  Na esteira, esta tabela entra no calendário único da semana (`marketing/semanas/<data>/calendario.md`)
  e cada peça vira linha na `marketing/fila.md` ("pra aprovar")
  Hora só se ele confirmou; senão, "a definir"

## Passo 6 · Entregar
Lista do que saiu e como postar: AirDrop dos cortes de `cortes-instagram/` pro iPhone e agendar no
próprio Instagram (conta Profissional) colando a legenda do `calendario.md`, ou pôr na fila do
`/publicar-instagram`, que posta sozinho na hora marcada.

## Passo 7 · Fechar a semana
O bruto, o `trabalho/` e as outras versões já saíram quando ele aprovou a versão (`/editar-episodio`,
passo 8). Aqui sobra o vídeo final: só sai se ele pedir
(`canal.py apagar-bruto <ep> --sim --tambem-editado`). Os cortes e o texto do episódio ficam.
