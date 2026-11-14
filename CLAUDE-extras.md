## Extras · skills, agentes e robôs do Bernxrdi

> Bloco acrescentado pelo `INSTALAR.md` dos extras, por cima do MazyOS. As skills dos extras citam
> os blocos daqui pelo nome ("Passo 0", "Tabela de destinos", "Robô e recall").

### Regras dos extras

- Antes de executar uma tarefa, ver se existe skill pra ela. Se existe, seguir a skill.
- Falhou alguma coisa: falar como gente. O que aconteceu, o que continua seguro, qual o próximo passo.
- Antes de salvar um arquivo, criar a pasta (`mkdir -p`). Pasta que nasce vazia leva `.gitkeep`.
- Com o dono, o Claude fala como `_memoria/preferencias.md` manda. Peça de um produto fala com a voz
  e a marca do produto (o `mundo.md` e o design-guide dele). Não se misturam.
- **Conta e conector certos pra cada frente.** Se o Claude ou o computador são de uma empresa, o
  trabalho dela usa as contas dela; projeto pessoal e produto nunca usam conta, conector ou chave da
  empresa. O que vale aqui está em `_memoria/ferramentas.md`.
- **GitHub é só pra coisa do site.** Sobe o código de cada produto, no repositório dele. O workspace
  (memória, marca, conteúdo) fica só no computador.
- **Boot:** além do que o MazyOS já lê, ler `_memoria/agora.md` (onde paramos, pendências).

### Começo da sessão (por cima do `/abrir` do MazyOS)

Quando ele abrir a sessão (`/abrir`, "bora", "onde a gente parou"), depois do que o `/abrir` dele já
faz, acrescentar em poucas linhas, cada script imprimindo pouco:

1. `uv run --quiet --script scripts/esteira.py estado`: o que a esteira deixou pronto ou devido. A
   linha "Pra esta sessão" diz o que fazer agora.
2. `uv run --quiet --script scripts/resumo-canal.py`: a linha do canal do YouTube (o que espera ele
   assistir, o que está em edição, o que falta o pós ou o multiplicar).
3. Recados novos em `_memoria/recados/` e diário de outra origem de hoje (`_memoria/diario/<hoje>-*.md`).
4. **Domingo:** `uv run --quiet --script scripts/semana-conteudo.py` (a semana em poucas linhas e
   quantas ideias de ensinar esperam a triagem) e, pra cada produto com lote de criativos devido, o
   agente `criativos-validados` em segundo plano, um por produto (`marketing/esteira.md`). Depois,
   oferecer o `/semana`.

### Mapa dos extras (pra saber X, leia Y)

| pra saber... | leia |
|---|---|
| onde paramos, pendências | `_memoria/agora.md` |
| por que algo foi decidido, ou antes de mudar uma decisão | `_memoria/decisoes.md` |
| o que aconteceu num dia | `_memoria/diario/` (mais de 90 dias: `_memoria/arquivo/`) |
| recado deixado por robô ou outra pessoa | `_memoria/recados/` |
| o que ele usa e como o Claude alcança (MCP, CLI, conta), e o que o Mac precisa ter | `_memoria/ferramentas.md` · `scripts/conferir-mac.sh` |
| que robôs estão ligados neste Mac | `_memoria/automacoes.md` · ligar e desligar pelo `scripts/robos.sh` |
| onde algo está hospedado (site, domínio, banco) | `_memoria/infra.md` |
| o mundo de cada marca (big idea, regras, personagens, ativos, o que não associar) | `identidade/mundo.md` (a marca pessoal) · `projetos/infoprodutos/<produto>/identidade/mundo.md` (cada produto) · skill `/branding` · revisão pelo agente `revisor-marca` |
| como escrever copy que vende | skill `/copywriter` (lê o `mundo.md` da BASE) · revisão pelo agente `revisor-copy` |
| um produto | `projetos/infoprodutos/<produto>/` (README + CLAUDE.md dele) |
| a estratégia de conteúdo da marca pessoal | `marketing/estrategia-conteudo.md` |
| o sistema de conteúdo inteiro: o ritmo, cada skill e agente, o que roda sozinho | `marketing/esteira.md` · robô `scripts/esteira.py` · o que está pronto ou pra aprovar em `marketing/fila.md` |
| a receita de cada tipo de vídeo (lifestyle, treino, fala, explicativo, produto) | `marketing/formatos.md` |
| a semana de conteúdo (pauta, lista de gravação, calendário) | skill `/semana` · `marketing/semanas/<data>/` |
| o que a gente construiu e dá pra ensinar em vídeo (a triagem de domingo, no `/semana`) | `marketing/ensinar.md` |
| as referências que ele manda (vídeo, criativo, perfil, canal) e o que faz cada uma chamar atenção | `marketing/referencias/banco.md` (uma pasta por referência, ficha `ref.md`) · leitura pelo `marketing/referencias/COMO-LER.md` · coleta em `scripts/banco-referencias.py` |
| o radar do grupo do WhatsApp (o grupo onde ele joga ideia e referência) e as duas pilhas | `marketing/youtube/radar.toml` (o grupo e as palavras em `[pilhas]`) · pra gravar no domingo: `marketing/semanas/do-grupo.md` · pros criativos de um produto: `projetos/infoprodutos/<produto>/marketing/do-grupo.md` · o grupo classificado em `~/.local/share/radar/entrada.json` |
| como postar e agendar no Instagram de qualquer conta, sem tomar restrição | skill `/publicar-instagram` · robô `scripts/instagram-publicador.py` · a página de cada conta em `<pasta do Instagram>/PUBLICADOR.md` |
| os anúncios dos concorrentes de um produto (print, dias no ar, por que converte) | `<BASE>/pesquisa/anuncios/banco.md` · a lista de concorrentes em `<BASE>/marketing/concorrentes.md` · coleta em `scripts/concorrentes.py` (pelo `scripts/esteira.py sexta`) · o lote de 15 a 20 criativos de domingo sai do agente `criativos-validados` |
| o canal do YouTube (fluxo, padrões, episódios) | `marketing/youtube/` (CLAUDE.md dele) · vídeo em `~/Movies/<o @ dele>/` |
| o método de peça de conteúdo | `templates/referencia-peca-social.md` |
| como fazer vídeo com animação (canal, vídeo de produto, reel) | skill `/motion` · modelos em `marketing/youtube/templates/motion/` |
| como fazer criativo com referência e imagem de IA (anúncio, post, story, thumb, banner) | skill `/criativo` (o briefing) · agente `criativos` (as variações) · imagem gerada no Mac (`scripts/gerar-imagem.py`, mflux) |
| os perfis do Instagram que servem de referência e o que eles ensinam | lista em `<BASE>/identidade/perfis-referencia.md` · estudos em `<BASE>/identidade/referencias/instagram-<data>/` · `/branding` (modo REFERÊNCIAS) · coleta em `scripts/perfis-instagram.py` |

### Gatilhos de ação

- **Antes de escrever texto ou peça que sai pra fora** (post, legenda, roteiro, página, anúncio):
  resolver o Passo 0, ler a marca da BASE e reler o resultado contra ela antes de entregar.
- **Antes de desenhar a primeira peça de um projeto novo:** `templates/referencia-peca-social.md`.
- **Vai criar ou mexer numa marca** (posicionamento, big idea, estética, direção de arte, conceito de
  campanha): `/branding`. Texto que vende é do `/copywriter`.
- **Antes de entregar qualquer coisa que sai da marca pessoal ou de um produto** (post, reel,
  carrossel, story, thumb, título, vídeo, pauta, página, anúncio, e-mail, campanha) **e antes de
  decisão que muda a cara de uma delas:** passar pelo agente `revisor-marca`. Peça com texto passa
  também pelo `revisor-copy`.
- **Antes de salvar qualquer arquivo:** a Tabela de destinos.
- **Perguntaram "por quê", ou vai mudar algo já decidido:** `_memoria/decisoes.md`.
- **Vai dizer "não consigo" ou "não tenho acesso":** `_memoria/ferramentas.md` primeiro.
- **Vai trabalhar num produto:** ler o README e o CLAUDE.md da pasta dele.
- **Terminou de construir algo que funciona e que outra pessoa poderia fazer** (robô, script, skill,
  app): avisar em uma linha que entra na trilha de ensinar. Vira ideia de vídeo "na triagem" em
  `marketing/ensinar.md`; a triagem é no domingo, no `/semana`.
- **Chegou material bruto** (transcrição, PDF, print): vai pra pasta do projeto certo, e o essencial
  é destilado lá, com a data e o caminho da fonte.

### Passo 0 · "Pra quem é?" (toda skill de conteúdo)

`/carrossel`, `/slide`, `/criativo`, `/roteiro-post`, `/motion`, `/publicar-instagram`,
`/copywriter` e `/branding` **não gravam nada nem leem design-guide antes de saber de qual mundo é a demanda.**
Quase sempre é a marca pessoal; na dúvida, pergunta:

> **Pra quem é?** 1) a marca pessoal (o @ dele) 2) um produto

| Resposta | BASE |
|---|---|
| marca pessoal | raiz do workspace |
| Produto | `projetos/infoprodutos/<produto>/` |

Com a BASE: identidade em `<BASE>/identidade/design-guide.md` · mundo da marca em
`<BASE>/identidade/mundo.md` (quando existir) · conteúdo em
`<BASE>/marketing/conteudo/<tipo>-<tema>-<AAAA-MM-DD>/` · campanhas em `<BASE>/marketing/campanhas/`.

**Duas travas que não se negociam:**

1. **BASE sem design-guide calibrado → parar.** Produto sem marca definida não produz peça visual e
   não cai na marca pessoal; a skill diz o que falta. O `/branding` cria marca do zero.
2. **Confirmar o caminho antes de gravar.** Mostrar o destino final (`<BASE>/...`) e esperar o ok.

Três atalhos do método de peça: copy sobre a arte em caixa baixa com a palavra-chave em negrito
na cor de destaque · nenhum slide chapado e nenhuma foto repetida · **nenhum número sem origem
registrada** (horário, valor, resultado só entram quando ele confirmar).

### Tabela de destinos (aconteceu X, escreve em Y)

Quem escreve é o `/atualizar`, no fim da sessão. No meio da sessão o Claude anota e segue.

| aconteceu na sessão | escreve em |
|---|---|
| onde paramos, pendências | `_memoria/agora.md` |
| o que foi feito hoje | `_memoria/diario/AAAA-MM-DD.md` (acrescenta no fim) |
| decisão com motivo | `_memoria/decisoes.md` (acrescenta; `[projeto]` na linha) |
| ferramenta nova, acesso novo, "não alcanço isso" | `_memoria/ferramentas.md` |
| robô ligado, desligado ou mudado | `_memoria/automacoes.md` |
| algo passou a estar hospedado | `_memoria/infra.md` |
| robô quer propor ou reportar | `_memoria/recados/` (um arquivo por recado) |
| o mundo de uma marca | o `mundo.md` da marca (pelo `/branding`) |
| estudo dos perfis de referência do Instagram | `<BASE>/identidade/referencias/instagram-<data>/` |
| referência que ele mandou (grupo ou chat) | `marketing/referencias/` (pelo `scripts/banco-referencias.py`) |
| peça da esteira mudou de estado (produzindo, pra aprovar, aprovada, no ar) | `marketing/fila.md` |
| trabalho de um produto | a pasta do produto |
| construímos algo que funciona e dá pra ensinar | `marketing/ensinar.md` ("na triagem", com a prova) |
| não coube em nada | **pergunta.** Nunca inventar gaveta em silêncio |

Diário é `AAAA-MM-DD.md` (o dono) ou `AAAA-MM-DD-<origem>.md` (outra origem), sempre acrescentando.
Decisão é entrada nova, datada; mudou decisão velha, diz `Substitui: <data>`. Arquivar em vez de apagar.

### Robô e recall

- **Rotina, cron ou agente sem gente na frente** escreve só no próprio diário
  (`AAAA-MM-DD-<origem>.md`), em recados e na própria área de trabalho: a esteira
  (`scripts/esteira.py`) escreve no banco de referências, no banco de anúncios de cada produto, na
  pasta da rodada de criativos, no `criativos-ativos.md` e na `marketing/fila.md`; o radar só
  acrescenta nas duas pilhas do grupo (os `do-grupo.md`). Mudança em `_memoria/` vira recado, nunca
  edição. **Robô não usa IA** (nenhuma chave de API): o que precisa de IA acontece na sessão, com
  ele. A origem desta máquina está em `.origem` (fora do git).
- **Robô só liga com o sim dele**, um por um (`scripts/robos.sh`), e vai pra `_memoria/automacoes.md`.
- **Pergunta sobre o passado:** buscar no diário e nas decisões **antes** de responder. Não achou:
  dizer que não achou.
