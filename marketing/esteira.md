<!-- quem lê: o /semana, o /abrir e qualquer skill de conteúdo, pra saber onde ela entra. Mudou uma peça da esteira (skill, agente, robô, pasta): atualizar aqui. -->
# A esteira · o sistema de conteúdo e de criativos

> A ideia: unificar a criação de conteúdo, pra que no `/abrir` esteja tudo pronto. Vale pra todas as
> marcas: a **marca pessoal** (conteúdo) e **cada produto** em `projetos/infoprodutos/<produto>/`
> (conteúdo e criativo de venda). O jeito de criar está em `estrategia-conteudo.md`; a receita de cada
> tipo de vídeo, em `formatos.md`; o que está pronto agora, em `fila.md`.

## O ritmo

| quando | quem | o quê |
|---|---|---|
| **seg a sex** | ele | joga no grupo do WhatsApp do radar (o nome está em `youtube/radar.toml`) o tema que surgiu e a referência que chamou atenção (vídeo, criativo, perfil do Instagram, canal do YouTube; link, print ou o próprio vídeo). `#ref` força referência, `#tema` força tema. Take de lifestyle é opcional |
| **sexta, 22h** | robô do radar (`scripts/robos.sh ligar radar`) | lê o grupo (texto, foto e vídeo), separa referência de tema e acrescenta nas duas pilhas: o que gravar e o que vira criativo de um produto (`youtube/scripts/radar.py`). Mac dormindo: roda quando acordar |
| **no `/semana`, ou toda noite** | a coleta do banco (só script, sem IA) | guarda cada referência nova no banco, com as medidas (`scripts/banco-referencias.py coletar`, que o `/semana` roda). Quem quiser a coleta toda noite, com os perfis de referência uma vez por semana, liga a esteira da noite (`scripts/esteira.py instalar`, fora dos quatro do `robos.sh`) |
| **sexta, 19h** | robô (`scripts/robos.sh ligar esteira-sexta`) | os anúncios dos concorrentes e do assunto de cada produto que tem `marketing/concorrentes.md`, na Biblioteca de Anúncios: a print de cada um, os dias no ar, a ficha dos que estão há mais tempo, quem mais anuncia no nicho (`scripts/concorrentes.py`). Mac dormindo: roda quando acordar |
| **domingo, 6h ou quando o Mac acordar** | robô (`scripts/robos.sh ligar esteira-domingo`, só script) | com lote devido, abre o VS Code com o `/abrir` pronto na caixa do Claude; o Enter é dele |
| **domingo, no `/abrir`** | agente `criativos-validados`, em segundo plano | pra cada produto com lote devido, de 15 a 20 criativos estáticos na estrutura dos anúncios (imagem ou vídeo) há mais tempo no ar, numa pasta na Mesa pra ele excluir o que não sobe (não abriu no domingo: fica pro próximo, ou ele chama o agente) |
| **domingo, no `/semana`** | ele + Claude | a triagem do que a gente construiu e dá pra ensinar (`ensinar.md`): cada ideia sai com grava, guarda ou descarta; o que grava entra na pauta da semana |
| **qualquer dia** | ele | `/abrir`: o que está pra aprovar (criativos, vídeos), o que o robô fez |
| **domingo** | ele + Claude | `/semana`: lê o banco, mostra os criativos da semana, faz a pauta dos temas, a lista do que gravar; ele grava tudo; a máquina edita, faz o pós, multiplica e fecha o calendário |
| **semana seguinte** | ele, ou o publicador | sobe o YouTube e agenda o Instagram pelo calendário (`/publicar-instagram`) |

Os robôs ligam um por um, só com o sim dele (`scripts/robos.sh`), e o que está ligado fica no
`_memoria/automacoes.md`.

## Quem faz o quê

| etapa | skill, agente ou robô | o que faz |
|---|---|---|
| entrada | **radar** (robô) | o grupo do WhatsApp classificado em `~/.local/share/radar/entrada.json` e nas duas pilhas (`semanas/do-grupo.md` e o `marketing/do-grupo.md` de cada produto) |
| entrada | **banco de referências** (`scripts/banco-referencias.py`) | cada referência vira pasta em `marketing/referencias/`: medidas (duração, planos, os 3 primeiros segundos, fala, cores, views) e a ficha; a arquitetura o Claude escreve pelo `COMO-LER.md` |
| entrada | `/planejar-episodio` | guarda a ideia que ele mandar no chat |
| entrada | `/atualizar` → **`ensinar.md`** | o que a gente construiu e funciona vira ideia de vídeo, pra triagem de domingo |
| entrada | **banco de anúncios** (`scripts/concorrentes.py`) | por produto, em `<BASE>/pesquisa/anuncios/`: os anúncios ativos dos concorrentes e do assunto, com a print, os dias no ar (o sinal de que vende), a ficha do que converte e os candidatos a concorrente; a lista em `<BASE>/marketing/concorrentes.md` |
| marca | **`/branding`** | cria marca do zero (público, posicionamento, visual, linha editorial) e cuida das que existem; estudo de perfis (REFERÊNCIAS); revisão pelo agente `revisor-marca` |
| direção | **`/semana`** | o maestro do domingo: junta, pauta, lista de gravação, chama a máquina, fecha o calendário |
| vídeo | `/editar-episodio` | 1 vídeo do YouTube + 2 ou 3 reels por semana; tipo de cada um pela `formatos.md`; corte, legenda, motion, voz e música no definitivo |
| vídeo | `/motion` | as cenas animadas (padrão Apple; mockup só quando a fala é sobre uma tela) |
| vídeo | `/voz` · `/musica` | voz limpa sempre; música pelo clima do tipo, da biblioteca liberada |
| vídeo | `/pos-episodio` | títulos, descrição, capítulos, 3 thumbs e o pacote do YouTube |
| vídeo | `/multiplicar` | completa os reels (até 3) com cortes do longo; carrossel pelo `/carrossel`, story pelo `/slide`; o calendário |
| imagem | `/carrossel` · `/slide` | carrossel e post de texto · card e story |
| venda | **`/criativo`** + agente **`criativos`** | peça com imagem, a partir de um briefing dele |
| venda | agente **`criativos-validados`** | o lote semanal de cada produto, que o `/abrir` de domingo dispara ou ele chama (`<BASE>/marketing/criativos-ativos.md`) |
| texto | `/copywriter` | o texto que vende (anúncio, página, legenda) |
| revisão | agentes `revisor-marca` e `revisor-copy` | toda peça que sai passa pelos dois antes de chegar nele |
| saída | `/publicar-instagram` | postagem e agenda pela API oficial, sem IA (`scripts/instagram-publicador.py`), em cada conta ligada |

## Sem chave, sem IA no robô

Nada da esteira depende de chave de API. **O robô só roda script**: radar, banco de referências
(coleta e medidas), perfis, anúncios dos concorrentes. **O que precisa de IA acontece na sessão**,
com ele: o `uv run --quiet --script scripts/esteira.py estado` diz na linha "Pra esta sessão" o que está
devido, e o `/abrir` dispara em segundo plano, sem perguntar.

### O lote de criativos do domingo

A ideia é o lote pronto na hora de abrir o Mac, mas criar as peças precisa de IA e robô não usa IA.
Por isso a sexta só coleta, e a produção começa no `/abrir` de domingo, o dia do `/semana`. Em dia
útil não dispara sozinho; ele pode chamar o agente quando quiser. No domingo às 6h, ou quando o Mac
acordar, o robô deixa o `/abrir` pronto no VS Code: falta só o Enter dele.

O `/abrir` chama o agente `criativos-validados` (ferramenta Agent, em segundo plano), um por produto
com lote devido, e ele não pergunta nada: confere a coleta, lista os anúncios há mais tempo no ar
(`scripts/concorrentes.py --base <BASE> --validados`), tira a estrutura de 8 a 12 deles, produz e
revisa de 15 a 20 peças, entrega numa pasta na Mesa e marca a rodada em `<BASE>/marketing/criativos-ativos.md`
e na `marketing/fila.md`.

O Mac precisa ficar aberto e na tomada enquanto ele roda (o gerador de imagem para abaixo de 5% de bateria).

As fichas do banco de referências (o que chegou no grupo) são lidas no `/semana`, passo 3.

## O que é dele

Mandar referência e tema no grupo · gravar no domingo · aprovar (vídeo, criativo, calendário)
no `/abrir` ou no `/semana` · subir o YouTube e o anúncio no Meta · agendar o Instagram (ou deixar
com o publicador). Deixar o Mac na tomada: de noite pro robô, e no domingo pra rodada de criativos.
