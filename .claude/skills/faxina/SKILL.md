---
name: faxina
description: >
  Varredura periódica do sistema: arquiva o que envelheceu, avisa o que estourou o teto,
  procura segredo fora do lugar, arquivo órfão, pasta que o CLAUDE.md não cita, ferramenta e
  skill fora da lista, decisões que se contradizem, "onde paramos" descolado do diário, e coisa
  no diário que nunca foi promovida pro contexto. Só relata; não apaga nem adiciona sozinha.
  Use quando ele chamar /faxina, disser "faz uma faxina", "varre o projeto", "o que está
  apodrecendo", "audita o sistema", "o que ficou velho", ou uma vez por mês.
---

# /faxina · o que envelheceu, em frases

O `/atualizar` guarda a sessão e não olha o resto. A faxina olha o resto. Mensal ou quando ele
quiser; **escopo limitado por rodada**; fecha com um relatório curto em frases. **Nunca apaga,
nunca adiciona sozinha:** arquiva com etiqueta, avisa, pergunta.

## Passo 0 · escopo da rodada

Perguntar em uma linha: *"faxina completa, ou só a memória (diário, decisões, recados), só o
contexto (`_memoria/` + `identidade/`), ou só uma pasta (um produto, uma frente)?"*. Padrão,
se ele disser "tanto faz": memória + contexto.

Ler o `CLAUDE.md` inteiro (mapa, tabela, mapa de pastas): é a régua de tudo abaixo.

## Os checks

Rodar os que couberem no escopo. Cada um vira no máximo duas frases, e só aparece se achou algo.

1. **Arquivar o que passou de 90 dias.** Diário com data anterior a hoje menos 90 dias vai pra
   `_memoria/arquivo/AAAA/`. Decisão com mais de 90 dias **já substituída** (alguma mais nova diz
   `Substitui: <data dela>`) vai pra `_memoria/arquivo/AAAA/decisoes-substituidas.md`. Recado com
   mais de 30 dias: avisar, não mover. Mostrar a lista e mover só com o sim.
2. **Teto dos arquivos que carregam toda sessão.** `CLAUDE.md` (teto na primeira linha, se tiver) e
   os três do boot (teto no comentário do topo). Estourou: dizer quanto e propor o corte.
3. **Segredo fora do lugar.** `grep -rIl` por `sk-`, `ghp_`, `AKIA`, `-----BEGIN`, `password=`,
   `token=`, `api_key`, e CPF (`\d{3}\.\d{3}\.\d{3}-\d{2}`) em tudo que não é `.env`, ignorando
   `node_modules/` e `.next/`. Avisar arquivo e linha. Nunca apagar.
4. **O diário rende?** Diários dos últimos 30 dias contra o que mudou em `_memoria/` e nos
   andamentos no mesmo período. Diário crescendo e nada mais se movendo (3:1) é sinal de registro
   que ninguém promove. Uma frase.
5. **Pastas × `CLAUDE.md`.** Pasta na raiz ou produto em `projetos/infoprodutos/` que o mapa de
   pastas não cita; linha do mapa apontando pra pasta que não existe;
   arquivo em `_memoria/` que nenhuma linha cita. Perguntar: entra no mapa ou vai pro arquivo?
6. **Contexto × realidade.** `empresa.md` e `estrategia.md` batem com o que existe (produto novo
   que não está lá, prazo que já passou, prioridade que ninguém tocou em 60 dias)? O
   `design-guide.md` bate com as últimas peças feitas?
7. **Skills fora da lista.** Toda `SKILL.md` em `.claude/skills/` tem `name` e `description`? Skill
   que cita caminho que não existe mais?
8. **Ferramenta fora do `ferramentas.md`.** Cruzar os conectores ligados e os nomes de variável do
   `.env` (só o nome, nunca o valor) com as linhas de `_memoria/ferramentas.md`. Ligado e fora da
   tabela: **perguntar** se adiciona. "Última checagem" há mais de 90 dias: perguntar se ainda usa.
9. **Decisões que se contradizem.** Pares opostos sem `Substitui:`. Sugerir a entrada que resolve.
10. **`agora.md` × diário recente.** O "onde paramos" bate com as últimas 3 entradas do diário?
    Pendência que o diário diz que foi feita? Propor a correção.
11. **Memória → contexto.** Coisa repetida 3 vezes ou mais no diário ou nas decisões que não está
    no contexto. Propor a promoção (a linha pronta), aplicar só com o sim.
12. **Memória do Claude → sistema.** Ler a auto-memória deste projeto
    (`ls ~/.claude/projects/$(pwd | sed 's/[^A-Za-z0-9]/-/g')/memory/`, rodado da raiz). O que for fato de negócio mora
    no sistema: sugerir trazer, com a linha e o destino. Nunca trazer sozinha.

## O relatório

Frases, agrupadas por "fiz" / "precisa de você" / "só avisei":

> Faxina de outubro, escopo memória + contexto.
>
> **Fiz:** nada a arquivar ainda.
> **Precisa de você:** o `agora.md` diz que o domínio do <produto> está pendente, mas o
> diário de terça diz que foi comprado; corrijo? · o Canva aparece ligado e não está no
> `ferramentas.md`; adiciono?
> **Avisei:** o `empresa.md` está com 71 linhas, teto 60.

Tudo que precisa de sim é aplicado só depois do sim, um por vez ou "aplica tudo".

## Regras

- Nunca apagar. Arquivar é mover pra `_memoria/arquivo/AAAA/` com a lista mostrada antes.
- Nunca adicionar ferramenta, linha de contexto ou promoção sem o sim.
- Escopo limitado: melhor 5 checks bem feitos que 12 corridos.
- Relatório curto. Sistema em dia rende três linhas, e é isso.
