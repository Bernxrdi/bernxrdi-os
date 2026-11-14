---
name: pos-episodio
description: >
  Depois que ele aprovou a versão do episódio do canal do YouTube da marca pessoal: transcrição do
  vídeo final, 3 títulos, descrição com capítulos e links, tags, 3 thumbs e o pacote pronto pra ele
  subir à mão no YouTube Studio. Use quando ele chamar /pos-episodio, ou disser "aprovei a v2",
  "faz os títulos", "thumb do vídeo", "descrição do vídeo", "capítulos", "pacote do youtube",
  "vou subir o vídeo".
---

# /pos-episodio · os passos 7 e 8 do canal

O fluxo inteiro está em `marketing/youtube/CLAUDE.md`. Comandos rodam da raiz com
`uv run marketing/youtube/scripts/canal.py <comando>` (abaixo, só `canal.py`). Antes de tudo, ler
em `marketing/youtube/contexto/` o que existir: `padroes-titulo-thumb.md`, `padroes-descricao.md`,
`tom-de-voz.md`, `aprendizados.md`. A marca é a pessoal (`identidade/design-guide.md`); a voz, a de
`_memoria/preferencias.md`.

## Passo 1 · Transcrição final
A versão aprovada está em `"aprovada"` no `plano-de-edicao.json` (ou ele diz).
`canal.py transcricao <ep> --versao vN` gera `transcricao.md`, `.srt` e `.json` em
`episodios/<ep>/`. Ler o `transcricao.md` inteiro: é a base de tudo daqui pra frente.

## Passo 2 · Títulos e descrição
- `titulos.md`: 3 opções, cada uma num ângulo, com uma linha de por que funciona (padrão em
  `padroes-titulo-thumb.md`, quando existir; sem ele: curiosidade, oposição de dois conceitos e o
  concreto da rotina, até uns 60 caracteres, sem emoji nem caixa alta inteira, e a thumb completa o
  título em vez de repetir)
- `descricao.md`: no modelo de `padroes-descricao.md` (sem ele: as duas primeiras linhas são o gancho
  na voz dele, um parágrafo curto do que o vídeo mostra, os links, os capítulos). Capítulos tirados dos
  tempos da transcrição (o primeiro é `00:00`, pelo menos 3, cada um com 10 s ou mais). Link só
  confirmado (os dele estão em `_memoria/empresa.md` e `_memoria/infra.md`). Tags no fim do arquivo
- Passar os dois pelo agente `revisor-copy` (BASE: raiz, a marca pessoal) e aplicar o que ele apontar.
  Títulos e thumbs passam também pelo agente `revisor-marca` (a marca pessoal)

## Passo 3 · Thumbs
Na esteira (`/semana`), este passo roda sozinho logo depois da aprovação, sem perguntar: as 3 thumbs
saem prontas e ele vê no fim, numa imagem só. A frase e o layout podem vir de uma referência do banco
marcada "thumb" (`marketing/referencias/banco.md`), transplantada pra marca, nunca copiada.
1. `canal.py folha <ep> vN` e ler a imagem: escolher quadros com o rosto nítido, olho aberto e
   expressão que combine com a frase.
2. `canal.py frame <ep> vN <tempo> --nome t1` (um por quadro escolhido).
3. Escrever `episodios/<ep>/thumbs/thumbs.json`:
   ```json
   {"variacoes": [
     {"id": 1, "layout": "A", "imagem": "t1.png", "frase": "palavras em caixa baixa com *destaque*"},
     {"id": 2, "layout": "A", "imagem": "t2.png", "frase": "..."},
     {"id": 3, "layout": "B", "imagem": "t1.png", "frase": "..."}
   ]}
   ```
   As 3 mudam uma coisa por vez (frase, quadro ou layout). A frase completa o título, não repete.
   Opcionais por variação: `"lado"` (`direita`/`esquerda`, onde fica a pessoa), `"tamanho"`
   (fonte), `"altura_recorte"` (%), `"zoom"` (layout B). Layout C: pessoa no centro e `"fundos"`
   (dois quadros do vídeo dos lados). Cor e fonte da thumb: `templates/thumb.html` (o `:root`, trocar
   pelas do design-guide); o @ no canto é o da linha `**@ principal:**` de
   `marketing/estrategia-conteudo.md`.
4. `canal.py thumbs <ep>`. Juntar as 3 e uma mini numa imagem só (ffmpeg `hstack`/`vstack`) e
   ler: frase legível na mini de 320x180, nada encostando, recorte limpo. Ajustar e renderizar de
   novo se precisar.

## Passo 4 · O pacote do YouTube
Escrever `episodios/<ep>/publicar-youtube.md`, na ordem em que ele faz no Studio:
1. Arquivo: `~/Movies/<o @ dele>/<ep>/editado/vN.mp4`
2. Título (a opção que ele escolher; sem escolha, a 1)
3. Descrição: colar a de `descricao.md` (sem as tags)
4. Thumb: subir a escolhida; com as 3, usar "Testar e comparar"
5. Legendas: enviar `transcricao.srt` (Legendas > Adicionar > Enviar arquivo > Com sincronização)
6. Tags: as do fim de `descricao.md`
7. Visibilidade e agendamento: dia e hora combinados com ele (se não tem, perguntar)

## Passo 5 · Entregar
Os 3 títulos, a imagem com as thumbs e o caminho do pacote. Ele escolhe ou veta. O upload é dele
(sem API do YouTube: a API própria trava o vídeo como privado até uma auditoria do Google).
Próximo: `/multiplicar`.
