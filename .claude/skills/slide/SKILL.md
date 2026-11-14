---
name: slide
description: >
  Cria um slide ou card visual único em HTML (e PNG via Playwright) pra apresentação, deck, story,
  thumbnail ou post avulso, com a identidade visual da BASE. Use quando ele pedir "faz um slide",
  "cria um card", "quero um visual pra apresentação", "frame pra deck", "capa de reels",
  "thumbnail", ou um slide sobre um tema. Pra sequência de slides de Instagram, é o /carrossel.
---

# /slide · slide ou card visual

## Passo 0 · Pra quem é? (antes de qualquer outra coisa)

Regra completa no `CLAUDE.md`, Passo 0. Perguntar:

> **Pra quem é?** 1) a marca pessoal (o @ dele) 2) um produto

| Resposta | BASE |
|---|---|
| marca pessoal | raiz do workspace |
| Produto | `projetos/infoprodutos/<produto>/` |

**Trava de marca:** BASE com `<BASE>/identidade/design-guide.md` stub → não produzir peça, dizer o
que falta. A marca pessoal nunca entra em peça de produto.

## Passo 1 · Entender o que ele quer

Só o que não estiver claro:
1. Tema ou conteúdo
2. Formato: card 1:1 (1080×1080) · slide 16:9 (1920×1080) · story/capa de reels 9:16 (1080×1920) ·
   feed 4:5 (1080×1350) · thumbnail YouTube (1280×720)
3. Tipo: dado/número, texto/frase, diagrama/fluxo, ou foto

## Passo 2 · Ler o design-guide da BASE

Cores, fonte, tema (claro ou escuro), regras do que nunca fazer. O tema de cada formato (o padrão e
o que muda em capa de reels, story e thumbnail) é o que o design-guide disser. Na marca pessoal,
foto real de `identidade/fotos/`, nunca repetida em peças próximas.

## Passo 3 · Gerar o HTML

Um arquivo, CSS inline, só Google Fonts de fora, tudo visível na área (funciona como screenshot).

- **Número:** numeral grande (80-120px, peso 800, tabular) + rótulo pequeno embaixo
- **Frase:** caixa baixa, peso leve, a palavra-chave em negrito na cor de destaque, dentro da frase
- **Diagrama:** caixas e setas em CSS, horizontal ou vertical conforme o conteúdo
- **Foto:** foto real com a frase por cima, legível

## Passo 4 · Salvar e renderizar

`<BASE>/marketing/conteudo/slide-<tema>-<AAAA-MM-DD>/slide.html` + `slide.png`:

```bash
npx playwright screenshot --viewport-size=<L>,<A> "file://<caminho>/slide.html" "<caminho>/slide.png"
```

Mostrar o PNG.

## Regras

- Um slide por vez. Vários: um, confirma, o próximo
- **Nenhum número sem origem registrada**
- Nada do que o "nunca" do design-guide da BASE proíbe, e foto de banco nunca
