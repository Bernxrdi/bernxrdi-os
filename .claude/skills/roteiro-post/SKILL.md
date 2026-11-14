---
name: roteiro-post
description: >
  Transforma uma ideia, texto, link, áudio transcrito ou arquivo em roteiro de conteúdo: vídeo
  curto (Reels/TikTok), vídeo de YouTube, post de Instagram, thread (X/LinkedIn) ou newsletter.
  Calibra formato e tom ao canal e à voz da BASE. Use quando ele pedir "faz um roteiro",
  "roteiro de vídeo", "transforma isso num post", "o que eu falo nesse reels", "cria uma thread",
  "roteiro pro youtube", "faz uma newsletter sobre isso", ou /roteiro-post.
---

# /roteiro-post · roteiro de conteúdo

## Passo 0 · Pra quem é? (antes de qualquer outra coisa)

Regra completa no `CLAUDE.md`, Passo 0. Perguntar:

> **Pra quem é?** 1) a marca pessoal (o @ dele) 2) um produto

| Resposta | BASE |
|---|---|
| marca pessoal | raiz do workspace |
| Produto | `projetos/infoprodutos/<produto>/` |

Mostrar o destino final e confirmar antes de gravar.

## Passo 1 · Entender o pedido

1. **A fonte:** ideia, link (buscar com WebFetch), texto, arquivo, transcrição ou assunto livre
2. **O formato:** vídeo curto · YouTube · post · thread · newsletter. Se não estiver claro:
   *"Pra qual formato? (reels, youtube, post, thread, newsletter)"*

## Passo 2 · Ler o contexto

- `<BASE>/_memoria/empresa.md` e `<BASE>/_memoria/preferencias.md` (na raiz, os da raiz)
- Na marca pessoal: também `marketing/estrategia-conteudo.md` (pilares, canais, o que funciona)

## Passo 3 · Escrever

**Vídeo curto (Reels/TikTok, até 60s):**
- 0-3s: o gancho. **Sem introdução** ("fala galera", "hoje eu vou falar"): o primeiro segundo já
  é o assunto
- 4-45s: o miolo, em tópicos de fala, **não em texto corrido**. Ele fala livre em cima deles
- último: a frase-soco, isolada, dita mais devagar. Corta
- Marcar só o que ele **decora**: o gancho e a frase-soco. O resto é roteiro de apoio; roteiro
  decorado inteiro soa lido
- Frase curta, uma ideia por vídeo. Tem duas? São dois vídeos
- Sugerir o take (onde gravar, o que aparece, tirado da rotina dele) e o texto na tela, se houver

**YouTube:**
- Título (3 opções) + ideia de thumbnail (o tema de thumbnail do design-guide, rosto, até 4 palavras)
- Gancho dos primeiros 30s: o que a pessoa vai ver e por que ficar
- Blocos em ordem, cada um com o que mostrar e os tópicos de fala
- Fechamento com a frase-soco

**Post (Instagram/LinkedIn):**
- Gancho nas 2 primeiras linhas (antes do "ver mais")
- Parágrafos de uma ou duas linhas, com respiro
- Fecha com frase-soco. CTA só se fizer sentido (salvar, comentar)
- Hashtag pela fórmula de `templates/referencia-peca-social.md`

**Thread (X/LinkedIn):** post 1 que para o scroll · um ponto por post · final com a frase-soco.

**Newsletter:** assunto + pré-header (duas opções cada) · abertura pessoal curta · seções curtas ·
fechamento.

## Passo 4 · Salvar

`<BASE>/marketing/conteudo/roteiro-<tema>-<AAAA-MM-DD>/roteiro.md` (mostrar o caminho antes).

## Regras

- Tom segue `preferencias.md` da BASE à risca. Na marca pessoal: a primeira pessoa e a voz dele,
  como a preferência descreve; emoji, quantos e quais, também é ela quem diz
- **Nenhum número sem origem.** Horário que acorda, quanto treina, quanto ganha, quanto economizou:
  só entra o que ele confirmou. No lugar, deixar `[confirmar: ...]`
- Nada de fórmula de youtuber ("não esquece de dar like"), nada de clichê de criador
- Texto com cara de IA é o erro número um. Perfeição lisa demais soa menos ele
- Na marca pessoal, o produto dele aparece como parte da rotina ("o que eu fiz pra..."), nunca como
  anúncio
