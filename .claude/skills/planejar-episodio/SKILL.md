---
name: planejar-episodio
description: >
  Cuida das ideias do canal do YouTube da marca pessoal, sem roteiro: guarda a ideia que ele mandar
  no chat ou na nota "canal" do iPhone no inbox e, se ele pedir, sugere assuntos soltos pra ele
  falar na câmera durante a semana. Não escreve roteiro nem cria episódio (o episódio nasce quando os
  vídeos chegam, no /editar-episodio). Use quando ele chamar /planejar-episodio, ou disser "anota
  essa ideia pro canal", "ideia de vídeo", "ideia pro youtube", "o que eu falo essa semana", "sobre
  o que eu gravo", "puxa as ideias do canal", "o que tem no radar", ou quando o botão "Abrir no
  Claude" do pop-up do radar abrir o chat.
---

# /planejar-episodio · as ideias do canal (sem roteiro)

O fluxo inteiro está em `marketing/youtube/CLAUDE.md`. Passo 0 já respondido: é da marca pessoal,
BASE = raiz. Comandos rodam da raiz do workspace com `uv run marketing/youtube/scripts/canal.py
<comando>` (abaixo, só `canal.py`).

**O canal não tem roteiro.** Ele grava solto durante a semana, na hora que der, falando pra câmera
sobre o que estiver vivendo; quem acha o fio, o gancho e a frase-soco é o Claude, na edição. Esta
skill só guarda ideia e, se ele pedir, sugere assunto. Nunca devolve roteiro, cena a gravar ou fala
pronta.

## Guardar uma ideia
Ele mandou uma ideia no chat ("anota pro canal: ..."): acrescentar uma linha datada em
`marketing/youtube/ideias/inbox.md`, nas palavras dele, e responder em uma linha que guardou.

## Puxar as ideias do iPhone
`canal.py ideias`. Se o Notas não responder ou negar permissão, dizer em uma linha o que ele
precisa liberar (Ajustes do Sistema > Privacidade e Segurança > Automação > Notas) e seguir com o
inbox como está. Não existe a nota ainda: `canal.py ideias --criar`.

## O radar (o grupo do WhatsApp)
O robô do radar (`marketing/youtube/scripts/radar.py`, config em `marketing/youtube/radar.toml`) lê
só o grupo do WhatsApp dele (o nome em `grupo_whatsapp`) e separa o que chegou nas duas pilhas: pra
gravar, em `marketing/semanas/do-grupo.md`, e pro produto, no `do-grupo.md` dele. Com `so_grupo =
false`, também deixa o radar do dia em `_memoria/recados/AAAA-MM-DD-radar.md`, com o texto de cada link
e as notícias, newsletters e vídeos dos temas. O que vale gravar sai daqui, na sessão (o robô não usa
IA). Ler a pilha de gravar e o radar mais recente (não abrir o banco do WhatsApp à mão: o script já
filtra só o grupo). Assunto que ele escolher vira linha datada no inbox, com o link.

## Se ele perguntar "o que eu falo essa semana"
Ler `ideias/inbox.md`, a pilha `marketing/semanas/do-grupo.md`, o radar mais recente, o diário dos
últimos 7 a 10 dias (`_memoria/diario/`), `_memoria/agora.md` e as `transcricao.md` dos episódios que
já saíram (pra não repetir). Devolver de 3 a 5 assuntos, uma linha cada: o assunto e por que agora.
Só fato que ele viveu; número, horário ou valor só com origem. Nunca dado de cliente. Ele fala do
jeito dele.

## Lembrete de gravação (só quando ele perguntar como gravar)
iPhone na horizontal, 4K a 30 qps, formato Alta Eficiência, Vídeo HDR desligado. Errou e quer
fora: "pato amarelo" e repete. Tropeço pequeno fica. Vai falar de duas coisas (duas ferramentas,
antes e depois): ficar no centro do quadro, pra caber uma animação de cada lado.
