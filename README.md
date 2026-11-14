# Extras do Bernxrdi pro MazyOS

> As skills, os agentes e os robôs que eu construí por cima do MazyOS: máquina de conteúdo e de
> vídeo, marca, copy, criativo com imagem gerada no Mac e publicação no Instagram. Zerado: o
> contexto é seu e entra numa entrevista curta na instalação.

## Antes

Precisa de um **Mac com chip Apple (M1 ou mais novo)** e do **MazyOS já instalado e configurado**
(o `/instalar` dele rodado). Os extras entram dentro dele, sem apagar nada.

## Instalar

Abre o VS Code na pasta do seu MazyOS, abre o Claude Code e cola:

```
Clona o https://github.com/Bernxrdi/bernxrdi-os.git em ~/Downloads e segue o INSTALAR.md dele pra instalar os extras aqui neste MazyOS.
```

Ele mostra o que vai entrar, pergunta antes de trocar qualquer coisa que você já tem, acrescenta o
bloco dos extras no seu `CLAUDE.md`, faz umas 6 perguntas (o seu @ e os canais, os produtos, o grupo
do WhatsApp onde você joga ideia, os perfis de referência, um texto seu pra pegar a voz), confere o
que falta instalar no Mac e oferece ligar os robôs, um por um, só com o seu sim.

## O que vem

**Marca e copy**
`/branding` cria a marca do zero e cuida das que existem (público, posicionamento, mundo da marca,
direção de arte, estudo dos perfis de referência) · `/copywriter` escreve e revisa copy que vende
(Jim Edwards + o curso do Eslen Delanogare) · os agentes `revisor-marca` e `revisor-copy` revisam
tudo antes de chegar em você.

**Peças**
`/criativo` anúncio, post, story, thumb e banner, com referência e imagem gerada no próprio Mac (o
agente `criativos` faz as variações sozinho) · `/slide` · `/roteiro-post`.

**Vídeo e canal**
`/semana` a esteira de domingo: pauta, o que gravar e, gravado, a máquina inteira até o calendário
da semana seguinte · `/planejar-episodio` as ideias do canal · `/editar-episodio` corte, legenda e
motion · `/pos-episodio` títulos, descrição, capítulos e thumbs · `/multiplicar` o episódio vira a
semana do Instagram · `/motion` vídeo com animação · `/musica` · `/voz` voz limpa, tipo estúdio.

**Publicação e produto**
`/publicar-instagram` posta e agenda pela API oficial da Meta, sem tomar restrição · `/juntar`
junta o trabalho de dois chats no mesmo produto · `/faxina` a varredura do mês.

**Robôs** (sem IA e sem chave: o que precisa de IA acontece na sessão, com você)
o radar do grupo do WhatsApp · a esteira de sexta (anúncios dos concorrentes de cada produto) e a
de domingo (o que o `/semana` precisa pronto; o agente `criativos-validados` faz o lote de
criativos) · o publicador do Instagram. Liga e desliga em `scripts/robos.sh`.

**Memória a mais:** onde paramos (`agora.md`), decisões, diário, recados, ferramentas, robôs e infra,
com o mapa no bloco que entra no `CLAUDE.md`.
