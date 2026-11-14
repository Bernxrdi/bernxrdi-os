# marketing/ · o conteúdo da marca pessoal

> **Esta pasta é da marca pessoal** (o @ dele, na linha "**@ principal:**" de `estrategia-conteudo.md`).
> Conteúdo de um produto **não** entra aqui: vai pra `projetos/infoprodutos/<produto>/marketing/`.
> Antes de gravar, toda skill de conteúdo resolve o "Passo 0" do `CLAUDE.md` (pra quem é?).

A mesma estrutura de `conteudo/` e `campanhas/` se repete dentro de cada BASE: a raiz (a marca
pessoal) ou a pasta de um produto.

## O que mora aqui

```
marketing/
├── esteira.md                  o sistema de conteúdo inteiro: o ritmo, cada skill, agente e robô
├── estrategia-conteudo.md      o objetivo, os pilares, os canais e as travas da marca pessoal
├── formatos.md                 a receita de cada tipo de vídeo (motion, mockup, música)
├── fila.md                     cada peça e o estado dela (o /abrir mostra o que está pra aprovar)
├── ensinar.md                  o que a gente construiu e dá pra ensinar (a triagem de domingo)
├── referencias/                o banco de referências (uma pasta por referência, ficha ref.md)
│   ├── banco.md                o índice
│   └── COMO-LER.md             como escrever a arquitetura de cada ficha
├── semanas/
│   ├── do-grupo.md             a pilha do grupo do WhatsApp pra gravar no domingo (o radar acrescenta)
│   └── <data>/                 a semana do /semana: pauta, lista de gravação, calendário
├── youtube/                    o canal: o fluxo (CLAUDE.md dele), o radar, os scripts, os modelos de motion
├── instagram/                  a conta da marca pessoal no publicador (PUBLICADOR.md, as levas, a fila)
├── conteudo/                   as peças: <tipo>-<tema>-<AAAA-MM-DD>/ (carrossel, slide, criativo, roteiro)
└── campanhas/                  campanhas de anúncio da marca pessoal, quando tiver
```

`instagram/`, `conteudo/`, `campanhas/` e `semanas/<data>/` nascem quando a primeira skill grava
neles. O vídeo nunca mora aqui: fica em `~/Movies/<o @ dele>/` (o texto de cada episódio fica em
`youtube/episodios/`).

## Como funciona

- **`/semana`** (domingo) lê o banco, o `semanas/do-grupo.md` e o `ensinar.md`, faz a pauta e a lista
  do que gravar em `semanas/<data>/` e encadeia a máquina de vídeo até o calendário
- **`/carrossel`, `/slide`, `/criativo`, `/roteiro-post`** gravam em `conteudo/<tipo>-<tema>-<data>/`
- **`/publicar-instagram`** programa as levas em `instagram/` e o robô publica na hora marcada
- **A esteira** (`scripts/esteira.py`) e o **radar** só escrevem nas áreas deles: o banco de
  referências, a `fila.md` e o `semanas/do-grupo.md` (`CLAUDE.md`, "Robô e recall")
