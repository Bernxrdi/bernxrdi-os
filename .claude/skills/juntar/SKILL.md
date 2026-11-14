---
name: juntar
description: >
  Junta na main de um produto o trabalho feito em paralelo numa cópia separada (branch próprio)
  enquanto outro chat mexia no mesmo código: confere se o outro chat terminou, traz o que ele fez,
  resolve onde os dois mexeram, faz o que ficou combinado pra hora da junção, roda os testes e só
  manda pro ar com o ok dele. Também diz como abrir esse trabalho em paralelo. Use quando ele chamar
  /juntar, disser "o outro chat terminou", "aplica as mudanças daquele chat", "junta o que você
  fez", "pode juntar", "manda o branch pra main", ou quando dois chats forem mexer no mesmo produto
  ao mesmo tempo.
---

# /juntar · trazer o trabalho paralelo pra main

Dois chats no mesmo repositório se atropelam: um commit leva a mudança pela metade do outro, um
salva por cima do outro, os testes brigam pela mesma porta. Então o segundo chat trabalha numa
**cópia separada** do repositório (worktree, com branch próprio) e, quando o primeiro termina, junta.

**Juntar não é colocar no ar.** Juntar na main do computador é seguro. Mandar pro GitHub pode ser
colocar no ar: se a hospedagem do produto publica sozinha a cada envio (o README do produto diz),
todo push na `main` vira deploy. **Isso só com o ok dele.**

Com ele, sem jargão (igual ao `/salvar`): nada de rebase, merge, worktree, conflito na conversa.
"Cópia separada", "juntar", "os dois mexeram no mesmo arquivo", "mandar pro ar".

## Parte 1 · abrir o trabalho em paralelo

Sinal: ele diz que outro chat está no mesmo produto, ou `git status` na pasta do produto mostra
mudança que não é deste chat. Aí, antes de editar qualquer coisa (os comandos são de um produto em
Next.js com Prisma e banco local; outro jeito de rodar, o README do produto diz o equivalente):

```bash
cd projetos/infoprodutos/<produto>
git worktree add -b <tema> ../<produto>-<tema> main
cd ../<produto>-<tema>
ln -s ../<produto>/node_modules node_modules    # dependências sem reinstalar
cp -R ../<produto>/src/generated src/generated   # cliente do Prisma (fora do git)
cp ../<produto>/.env .env                        # fora do git, nunca sobe
npx next typegen                                  # tipos das rotas (PageProps, LayoutProps)
```

- **Trabalhar só na cópia.** A pasta principal é do outro chat: dá pra olhar o que ele está fazendo
  (`git -C ../<produto> status`, `git -C ../<produto> diff <arquivo>`), nunca editar, nunca `stash`,
  `checkout` ou `reset` lá.
- **Desviar dos arquivos que ele está mexendo.** O que depender deles vira item **"ao juntar"**.
- Commit no branch próprio. Main ganhou commit novo: `git rebase main` na cópia (seguro enquanto o
  branch não foi pro GitHub).
- **Rodar o app na cópia:** banco próprio e app próprio, nunca os do outro chat. Os outros chats seguem
  esta mesma skill, então **porta fixa colide**: escolher uma porta livre antes de subir.

  ```bash
  livre() { p=$1; while lsof -nP -iTCP:$p -sTCP:LISTEN >/dev/null 2>&1; do p=$((p+1)); done; echo $p; }
  DB=$(livre 5440); APP=$(livre 3140)
  PGLITE_DATA=<scratchpad>/pglite PGLITE_PORT=$DB nohup npx tsx scripts/dev-db.ts > <scratchpad>/db.log 2>&1 < /dev/null & disown
  ```

  **Antes de migrar, semear ou gravar qualquer coisa no banco:** conferir que quem escuta na porta é
  esta cópia (`lsof -a -p $(lsof -tiTCP:$DB -sTCP:LISTEN) -d cwd`). Se for a pasta de outro chat, o
  banco desta cópia não subiu: parar, não rodar nada. Aí sim
  `DATABASE_URL=postgresql://postgres:postgres@127.0.0.1:$DB/postgres npx prisma migrate deploy`.
  App: `DATABASE_URL=... nohup npx next dev --webpack -p $APP > <scratchpad>/app.log 2>&1 < /dev/null & disown`
  (o Turbopack recusa o `node_modules` em atalho). O `nohup ... & disown` é porque processo em
  segundo plano da sessão morre no fim da resposta ou depois de 30 minutos. Ao terminar, desligar só
  os processos cuja pasta (cwd) é esta cópia.
- **Testes:** o banco de teste usa a porta 5499, fixa. Ocupada (o outro chat testando): cópia
  temporária de `tests/banco-de-teste.ts` com outra porta (5498) e um `vitest.*.config.ts` apontando
  pra ela. Apagar os dois antes do commit. **Nunca matar processo do outro chat.**
- **Ao terminar:** o `/atualizar` registra em `_memoria/agora.md` a pendência "juntar `<tema>`
  quando o outro chat terminar", com os itens "ao juntar". Os mesmos itens vão no `BACKLOG.md` do
  branch, que viaja junto com o código.

## Parte 2 · juntar

### 1. Achar o paralelo

```bash
cd projetos/infoprodutos/<produto>
git worktree list
git log --oneline main..<tema>    # o que a cópia tem e a main não
git log --oneline <tema>..main    # o que o outro chat fez desde então
```

Mais de uma cópia aberta: perguntar qual. Ler a pendência em `_memoria/agora.md` e os itens "ao
juntar" do `BACKLOG.md` do branch.

### 2. O outro chat terminou mesmo?

```bash
git -C projetos/infoprodutos/<produto> status --short
```

Pasta principal com mudança não salva = o outro chat ainda está no meio (ou largou pela metade).
**Parar:** *"o outro chat ainda tem mudança não salva em X e Y. Junto quando ele salvar. Se ele já
fechou, me diz se essas mudanças valem."* Nunca juntar por cima de mudança não salva.

### 3. Trazer o que o outro fez pra cópia

Na cópia: `git rebase main`. Onde os dois mexeram no mesmo arquivo:

- ler as duas versões e **manter as duas intenções**. Nunca ficar com a minha apagando a dele
- dicionário de idiomas (se o produto tem): chave nova que o outro criou num idioma falta nos
  outros. O TypeScript acusa; traduzir
- não deu pra entender a intenção do outro lado: `git rebase --abort`, explicar em uma frase e
  perguntar. O trabalho dos dois continua salvo

### 4. Fazer os itens "ao juntar"

Os combinados na pendência e no BACKLOG, um commit cada. Feito, sai do BACKLOG.

### 5. Conferir antes de juntar

```bash
npx next typegen && npx tsc --noEmit
npx eslint src
npm test          # ou a config temporária, se a 5499 estiver ocupada
```

Mudou tela: subir o app na cópia (Parte 1) e abrir as telas que mudaram. Vermelho não junta:
consertar primeiro.

Se o README do produto pede uma conferência a mais antes de juntar (um núcleo que não pode mudar,
um teste que vigia as contas), rodar e respeitar o veredito: quebrou, não junta.

### 6. Levar pra main do computador

Conferir de novo o passo 2 (pode ter mudado) e:

```bash
git -C projetos/infoprodutos/<produto> merge --ff-only <tema>
```

Só avanço limpo. Recusou: a main andou de novo, voltar pro passo 3.

### 7. Pro ar, só com ok

Dizer o que muda pra quem usa, em linguagem de gente, e perguntar: *"posso mandar pro ar? Vira
deploy em alguns minutos e o site pode piscar alguns segundos."* Com o sim: `git push` (nunca `--force`),
esperar e conferir que o site responde. Sem sim: fica na main do computador, e dizer que nada foi
pro ar.

### 8. Limpar

```bash
git -C projetos/infoprodutos/<produto> worktree remove ../<produto>-<tema>
git -C projetos/infoprodutos/<produto> branch -d <tema>
```

`worktree remove` recusou: conferir que sobrou só `.env`, `src/generated`, o atalho do
`node_modules` ou lixo de teste, e aí `--force`. Coisa de verdade não salva: parar e perguntar.
Branch só se apaga depois de estar na main. A pendência sai do `agora.md` pelo `/atualizar`, com o
motivo "juntado em <data>".

## Regras

- A pasta principal é do outro chat enquanto ele trabalha: só leitura.
- Nunca pôr no ar sem ok. Nunca `push --force`, `reset --hard` nem apagar branch que não está na main.
- Nunca matar processo, banco ou servidor do outro chat. Nunca gravar no banco dele: antes de migrar ou
  semear, conferir de quem é a porta.
- Falhou: falar como gente. O que aconteceu, o que continua seguro (o trabalho paralelo está no
  branch enquanto ele existir) e o próximo passo.
