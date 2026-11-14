# scripts/ · os robôs e as ferramentas das skills

Scripts em Python, Node e shell que as skills chamam quando precisam fazer coisa fora do alcance da
IA pura (gerar imagem, abrir página, medir vídeo, publicar no Instagram, renderizar HTML em PNG).
Nenhum usa IA nem chave da Anthropic: o que precisa de IA acontece na sessão, com ele.

Caminho nenhum é fixo: cada script acha a raiz do workspace a partir do próprio arquivo, e o que é do
Mac mora em `~/.local/share/<nome>/` (fora de qualquer git).

## O que cada um faz

| quem chama | script | o que faz |
|---|---|---|
| ele, na instalação e quando algo falha | `conferir-mac.sh` | diz, ferramenta por ferramenta da tabela "O Mac" do `_memoria/ferramentas.md`, o que está instalado e o que falta, com o comando de instalar. Não instala nada |
| ele, com o sim de cada um | `robos.sh` | lista, liga e desliga os robôs do `_memoria/automacoes.md` como LaunchAgents do macOS (`lista`, `ligar <robo>`, `desligar <robo>`), um por vez |
| `/criativo`, `/carrossel` (foto IA), `/slide` | `gerar-imagem.py` | gera ou edita imagem **no próprio Mac** (mflux: FLUX.2 klein ou Z-Image Turbo), sem chave, sem conta e sem custo por imagem |
| `/criativo`, `/branding` | `referencias.py` + `referencias.mjs` | busca referência no Behance, Dribbble, Pinterest e Biblioteca de Anúncios da Meta e monta painéis numerados |
| `/branding` (REFERÊNCIAS), `/criativo` | `perfis-instagram.py` + `perfis-instagram.mjs` | entra nos perfis do Instagram da lista (sessão própria, aberta uma vez com `--entrar`), puxa os últimos posts com data e interações e monta a grade com ★, os carrosséis que mais renderam e o `dados.md` de cada perfil |
| robô da esteira, `/semana`, `/abrir` | `esteira.py` | o robô da esteira (`marketing/esteira.md`): banco de referências, perfis, anúncios dos concorrentes de cada produto na sexta (`sexta`), o `/abrir` pronto no domingo pro lote de criativos (`domingo`); `estado` dá a linha do `/abrir` |
| esteira, `/semana` | `banco-referencias.py` | o que ele manda no grupo do WhatsApp vira ficha em `marketing/referencias/`, com as medidas (duração, planos, os 3 primeiros segundos, fala, cores, views) |
| esteira, `/criativo`, rodada de criativos | `concorrentes.py` + `concorrentes.mjs` | o banco de anúncios de um produto: concorrentes e assuntos na Biblioteca de Anúncios, a print de cada anúncio, os dias no ar, as fichas e quem mais anuncia no nicho |
| `/criativo`, `/carrossel` (render PNG) | `render.py` + `render.mjs` | cada `<section data-peca>` (ou `--seletor .slide`) de um HTML vira um PNG no tamanho dele |
| `/publicar-instagram` | `instagram-publicador.py` | publica e agenda post, carrossel e story no Instagram de cada conta ligada, pela API oficial da Meta, com as travas contra restrição (a cada 10 min, pelo `robos.sh`) |
| `/abrir` | `resumo-canal.py` | a linha do canal do YouTube: o que espera ele assistir, o que está em edição, o que falta o pós ou multiplicar |
| `/abrir` de domingo, `/semana` | `semana-conteudo.py` | a semana em poucas linhas: os temas do grupo, o radar, as ideias guardadas, o que espera a triagem de ensinar e os vídeos que chegaram pelo AirDrop |
| `/editar-episodio`, à noite | `desligar-quando-terminar.sh` | desliga o Mac quando a edição termina e deixa o vídeo final pra abrir no QuickTime no próximo login |
| `/editar-episodio`, `/musica` | `marketing/youtube/scripts/reel/biblioteca-musica.py` | a biblioteca de música liberada (Mixkit) por clima; escolhe a faixa pelo tipo do vídeo, sem repetir na semana |

## Os robôs

Os quatro do `_memoria/automacoes.md` (radar, esteira de sexta, esteira de domingo, publicador do
Instagram) ligam e desligam pelo `robos.sh`, um por um, só com o sim dele. Cada um vira o LaunchAgent
`com.sistema.<robo>`, roda pelo `uv` e guarda o log em `~/.local/share/<robo>/`. Robô escreve só no
próprio diário, em recados e na área dele (`CLAUDE.md`, "Robô e recall").

## O que precisa estar no Mac

O `conferir-mac.sh` diz. A lista com o porquê de cada ferramenta está em `_memoria/ferramentas.md`
("O Mac"). Chave, quando uma ferramenta pede (a `OPENAI_API_KEY` do `--modelo gpt`, por exemplo),
mora no `.env` da raiz, que nunca vai pro git.
