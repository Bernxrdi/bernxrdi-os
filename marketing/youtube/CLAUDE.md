# Canal do YouTube · a marca pessoal

Quem abre esta pasta de dentro do sistema: as regras da raiz continuam valendo.

## O que é
A máquina de conteúdo do canal do YouTube da marca pessoal (o @ dele na linha `**@ principal:**` de `marketing/estrategia-conteudo.md`): um
vídeo longo por semana (no máximo) vira cortes, carrossel e story pro Instagram. Fluxo de máquina de
conteúdo com Claude Code, adaptado a vlog. **Tipo:** conteúdo · **BASE:** raiz (Passo 0 já
respondido: a marca pessoal).

## Antes de agir
- Pra saber do projeto: `contexto.md` (o que foi combinado) e `andamento.md` (em que fase está).
- Antes de título, descrição, thumb, corte ou legenda: os padrões em `contexto/` (quando existirem)
  e a marca pessoal em `../../identidade/design-guide.md`. Texto que sai pra fora passa pelo agente
  `revisor-copy`.
- Antes de repetir um erro: `contexto/aprendizados.md` (nasce no primeiro ajuste). Todo ajuste que
  ele pedir entra lá, datado.
- Antes de salvar: a tabela abaixo. Fato novo e decisão vão pra `_memoria/` da raiz (o `/atualizar` cuida).

## O fluxo de um episódio
| passo | quem | como | sai em |
|---|---|---|---|
| 1. Captura | ele | manda a ideia no chat, no grupo do WhatsApp dele (o nome em `radar.toml`: links do X, notícia, vídeo) ou na nota "canal" do iPhone | `ideias/inbox.md` · radar do dia em `_memoria/recados/` |
| 2. Ideias | Claude | `/planejar-episodio`: guarda a ideia e, se ele pedir, sugere assunto. **Sem roteiro** | `ideias/inbox.md` |
| 3. Gravar | ele | solto, durante a semana, na hora que der: vários vídeos falando pra câmera. iPhone na horizontal, 4K 30 qps, HEVC, sem HDR. Errou: "pato amarelo" e repete | iPhone |
| 4. Mandar | ele | AirDrop (cai em Downloads, o Claude move) | `<video>/bruto/` |
| 5. Editar | Claude | `/editar-episodio`: abre o episódio, junta os vídeos da semana, acha o fio e o gancho, tira silêncio, gaguejada, repetição, palavra de erro e o que não leva a nada. Entrega direto o definitivo: corte, legenda e motion (quando cabe) numa versão só | `<video>/editado/v1.mp4` e `episodios/<ep>/lista-de-cortes.md` |
| 6. Revisar | ele | assiste a v1 e pede ajuste por texto; DaVinci só se a v1 vier fraca. Aprovou: o Claude apaga sozinho bruto, `trabalho/` e as outras versões | `v2`, `v3`... e `aprendizados.md` |
| 6b. Motion | Claude | dentro do definitivo, só onde o trecho pede: `/motion` em cena cheia, nunca caixa de texto por cima do rosto dele | `episodios/<ep>/motion-fonte/` |
| 6c. Música | ele escolhe | `/musica`: a faixa liberada automática pelo tipo, ou áudio em alta pelo app (reel orgânico) | `episodios/<ep>/musica.md` |
| 7. Pós | Claude, ele veta | `/pos-episodio`: transcrição final, 3 títulos, descrição, 3 thumbs | `episodios/<ep>/` |
| 8. YouTube | ele | upload manual com o pacote `publicar-youtube.md` (sem API do YouTube) | YouTube |
| 9. Multiplicar | Claude | `/multiplicar`: 2 ou 3 cortes, carrossel, story, calendário | `<video>/cortes-instagram/` e `episodios/<ep>/` |
| 10. Instagram | ele, ou o robô | agenda no app, ou `/publicar-instagram` com a fila | Instagram |
| 11. Fechar | Claude | o bruto já saiu na aprovação; o vídeo final só sai se ele pedir | |

No domingo, quem puxa os passos 2 a 9 em ordem é o `/semana` (pauta, perguntas pra câmera e o
calendário único em `marketing/semanas/<data>/`). O jeito de criar está em `../estrategia-conteudo.md`.

`<ep>` = `AAAA-MM-DD-slug`, data do dia em que o episódio foi aberto (não muda depois).
`<video>` = `~/Movies/<o @ dele>/<ep>/`, com `bruto/`, `editado/`, `cortes-instagram/` e `trabalho/`.
O nome da pasta sai da linha `**@ principal:**` de `marketing/estrategia-conteudo.md` (ou do
`_memoria/empresa.md`); os scripts leem de lá e param com aviso se o @ faltar.

## A máquina
- `scripts/canal.py`: um comando por passo (`uv run marketing/youtube/scripts/canal.py --help`):
  novo, ideias, importar, transcrever, plano, render, transcricao, folha, frame, recorte, thumbs,
  vertical, motion, estado, espaco, apagar-bruto. Os ajustáveis da edição estão em `PARAMETROS_PADRAO`;
  as cores da legenda queimada, em `LEGENDA_*` (trocar pelas do design-guide)
- `scripts/visao.swift`: rosto e recorte de fundo pela visão do Mac (vira `~/.local/bin/canal-visao`)
- `scripts/render.mjs`: HTML pra PNG com o Playwright do cache do npx
- `templates/thumb.html` (layouts A, B e C) e `templates/fontes/` (Manrope estática, licença OFL: a
  fonte de partida; a da marca entra no lugar)
- `templates/motion/`: modelos de cartela testados (numero, frase-lateral, fechamento), cartelas do
  motor próprio (hora, inscreva, intro-canal, fim-canal), o `reel-base.template.html` (reel 9:16 com
  legenda e cena cheia) e `reel-cenas/` (cenas que deram certo). Cores em placeholder neutro: trocar
  pelo design-guide. O método está na skill `/motion`; o HyperFrames é plugin do Claude Code (render
  com Chrome e ffmpeg, grátis). `templates/motion/motor/`: o motor próprio (página que pinta cada
  quadro, molas, grade de batidas, sons de interface, crítica com nota), pra peça só de desenho, print e texto
- `scripts/cartela.py`, `scripts/motion-sobre.py`, `scripts/inscreva.py`, `scripts/cartelas-hora.py`:
  renderizam as cartelas do motor próprio pra entrar no plano como item (`{"cartela": "<nome>"}`);
  `scripts/movimento.py` mede o movimento de cada take (escolher take de treino)
- `scripts/reel/`: o reel gravado em pé (`montar-plano.py`, `montar-motion.py`, `finalizar.py`);
  passo-a-passo no `/editar-episodio`
- Música: `/musica` (biblioteca liberada em `scripts/reel/biblioteca-musica.py`; pesquisa e uso em
  `contexto/musicas.md`; prévias com `scripts/reel/previas-musica.py`)
- Voz: `/voz` (Sidon, em `~/.local/share/voz/`: tira ruído e eco, como o "melhorar voz" do CapCut)
- `scripts/radar.py` + `radar.toml`: o robô do grupo (LaunchAgent `com.sistema.radar`, toda sexta às
  22h; liga só com o sim dele, pelo `scripts/robos.sh`). Lê só o grupo do WhatsApp dele, só leitura, e
  separa por palavra em duas pilhas: `marketing/semanas/do-grupo.md` (gravar no domingo) e o
  `marketing/do-grupo.md` do produto (`[pilhas] produto`, os criativos). Com `so_grupo = false`, puxa
  também o texto dos links, notícia, newsletter e YouTube dos temas, abre o pop-up ("Ver radar" ou
  "Abrir no Claude") e escreve o recado `_memoria/recados/AAAA-MM-DD-radar.md`; página e estado em
  `~/.local/share/radar/`. Sem análise por IA (robô não usa IA); o que vale gravar sai no `/semana`
- Ferramentas em `~/.local/bin`, sem Homebrew: ffmpeg, ffprobe, mlx_whisper, yt-dlp, auto-editor, uv
  (o que falta: `scripts/conferir-mac.sh`)

## Regras deste projeto
- **Vídeo nunca dentro do workspace** (pesa, e a pasta pode sincronizar com o iCloud). Aqui só texto e PNG leve.
- **Disco:** `canal.py espaco` antes de puxar bruto novo (bruto precisa de uns 3x o tamanho dele livre).
- **Token com cuidado.** Robô que roda sozinho não usa IA nenhuma: só script; o que precisa de IA
  acontece na sessão, com ele. Folha de quadros custa conta: só as necessárias. Se o Claude é de uma
  empresa, vale o que `_memoria/ferramentas.md` diz sobre uso pessoal.
- **Grátis primeiro.** Pago só com o ok dele, mostrando custo mensal e a alternativa grátis.
- **Conta é dele, pessoal.** O Claude não cria conta nem cola senha ou token: diz o que fazer.
- **Testar com arquivo real** antes de dizer que funciona.
- **Nunca dado de cliente** em vídeo, corte ou legenda: nome, print, número.
- Texto gerado em português, sem travessão. Número só com origem confirmada.
