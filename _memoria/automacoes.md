<!-- quem alimenta: o /atualizar, quando um robô é ligado, desligado ou mudado; a /faxina confere. Lido quando a sessão pede. -->
# Automações

> O que roda sozinho neste Mac. Robô escreve só no próprio diário, em recados e na área dele
> (`CLAUDE.md`, Robô e recall) e não usa IA. Liga um por um, com o sim dele: `scripts/robos.sh`.

| robô | o que faz | quando roda | onde mora | estado | desde |
|---|---|---|---|---|---|
| Radar do grupo | lê o grupo do WhatsApp dele (só leitura, só esse grupo) e separa em duas pilhas: o que gravar e o que vira criativo | sexta às 22h | `marketing/youtube/scripts/radar.py` + `radar.toml` | desligado | |
| Esteira de sexta | coleta os anúncios dos concorrentes de cada produto | sexta às 19h | `scripts/esteira.py sexta` | desligado | |
| Esteira de domingo | deixa o `/abrir` de domingo pronto quando o lote de criativos de um produto está devido | domingo às 6h | `scripts/esteira.py domingo` | desligado | |
| Publicador do Instagram | publica a fila de cada conta na hora marcada | a cada 10 min | `scripts/instagram-publicador.py` | desligado | |
