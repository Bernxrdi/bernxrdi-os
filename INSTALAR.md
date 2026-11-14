# Instalar os extras dentro do MazyOS

> Roteiro pro Claude seguir. Quem pediu já tem o MazyOS instalado e configurado; os extras entram
> por cima dele, sem apagar nem passar por cima de nada.

Chamar de **WS** a pasta do MazyOS dele (onde o Claude Code está aberto) e de **EXTRAS** a pasta
onde este repositório foi clonado.

## 1. Conferir antes de copiar (silencioso)

- WS tem `CLAUDE.md`, `_memoria/empresa.md` e `.claude/skills/`? Não tem: parar e dizer que os
  extras vão dentro de um MazyOS já instalado; perguntar se ele quer instalar o MazyOS antes.
- `_memoria/empresa.md` está preenchido? Em branco: rodar o `/instalar` do MazyOS antes e voltar.
- Listar o que dos extras **já existe** no WS com o mesmo nome (skill, agente, script, arquivo).

## 2. Copiar (mostrar a lista antes, esperar o ok)

Mostrar em linguagem de gente o que entra: as skills, os agentes, os robôs e os arquivos de método.
O que já existe no WS com o mesmo nome: mostrar e perguntar, um por um, se troca (a versão do WS vai
pra `_memoria/arquivo/<hoje>-antes-dos-extras/`) ou mantém.

Do EXTRAS pro WS, mantendo o caminho:

- `.claude/skills/*` e `.claude/agents/*`
- `scripts/*` (os robôs e as ferramentas: `robos.sh`, `conferir-mac.sh`, a esteira, o publicador...)
- `marketing/*` (a esteira, os formatos, o banco de referências, o canal do YouTube com o radar e os
  modelos de motion)
- `identidade/mundo.md` e `identidade/perfis-referencia.md` (só se não existirem)
- `templates/referencia-peca-social.md`
- `_memoria/agora.md`, `decisoes.md`, `ferramentas.md`, `automacoes.md`, `infra.md` e as pastas
  `diario/`, `recados/`, `arquivo/` (só o que não existir; arquivo que existe ganha só a tabela que
  falta, acrescentada no fim)

Nunca copiar `README.md`, `INSTALAR.md`, `CLAUDE-extras.md` nem `.git/`.

## 3. O CLAUDE.md

Acrescentar o conteúdo de `CLAUDE-extras.md` **no fim** do `CLAUDE.md` do WS, sem mexer no que já
existe. Mostrar antes. Se o WS já tem uma regra igual com outra redação, manter a dele e não duplicar.

E acrescentar no fim do `_memoria/preferencias.md`, com o ok dele, o bloco:

> **De fábrica dos extras (sai se ele pedir):** adiantar o que dá e juntar o manual pra depois ·
> solução definitiva, não paliativo · produto no ar: demonstrativo, aprovou, sobe · revisor de marca
> e de copy antes de entregar · conteúdo com referência e variedade · material de estudo: ler
> inteiro · vídeo entregue numa pasta na Mesa, com a versão no nome, já aberto no QuickTime.

## 4. Entrevista curta (só o que o MazyOS não perguntou)

Uma pergunta por vez, em conversa. O que o `_memoria/` já responde, só confirmar.

1. **O @ e os canais:** "Qual o seu @ principal, e onde você publica (Instagram, YouTube, TikTok)?
   O que você posta, e o que quer postar?" Vai pro `marketing/estrategia-conteudo.md`, com o @ na
   linha `**@ principal:**` (os scripts leem o @ dali pra achar a pasta de vídeo
   `~/Movies/<o @ dele>/`, que nasce agora).
2. **Produtos:** "Tem produto seu (app, curso, infoproduto)? Nome, link e onde vende." Cada um ganha
   `projetos/infoprodutos/<produto>/` com um `README.md` e um `marketing/concorrentes.md` em branco
   ("quem vende parecido, pra coleta de sexta").
3. **O grupo do radar:** "Você tem um grupo no WhatsApp (pode ser só você nele) onde joga ideia de
   conteúdo e referência? Qual o nome exato?" E as palavras que separam "pra gravar" de "criativo de
   produto". Vai pro `marketing/youtube/radar.toml`: `grupo_whatsapp`, e em `[pilhas]` o `produto`
   (a pasta dele em `projetos/infoprodutos/`) e as `palavras_produto`. Sem grupo: sugerir criar; o
   radar fica desligado.
4. **Perfis de referência:** "Quais perfis do Instagram você usa de referência (3 a 10)?" Vão pro
   `identidade/perfis-referencia.md`; o estudo é o `/branding` REFERÊNCIAS, depois.
5. **A voz:** se o `preferencias.md` não tem um texto real dele, pedir um (legenda, post, mensagem)
   e calibrar a voz a partir dele.
6. **Este Claude é de quem?** Pessoal ou da empresa. Vai pro `_memoria/ferramentas.md`.

Gravar tudo de uma vez no fim, mostrando antes o que muda. Escrever também `_memoria/agora.md`
(pendências que ficaram), uma entrada em `_memoria/decisoes.md` ("extras instalados", com data) e o
diário de hoje. `.origem` na raiz: `dono`.

## 5. Preparar o Mac (cada coisa com o sim dele)

1. `scripts/conferir-mac.sh`: mostrar o que falta, agrupado pelo que cada falta impede ("sem ffmpeg,
   nada de vídeo"). Instalar **só com o sim daquela ferramenta**. Ficou pra depois: pendência no
   `agora.md` com o comando.
2. **Robôs:** `scripts/robos.sh lista`. Explicar cada um em uma linha (o que faz, quando roda, que
   não usa IA) e ligar **só com o sim daquele** (`scripts/robos.sh ligar <robo>`), registrando no
   `_memoria/automacoes.md`. O radar precisa do grupo configurado e de "Acesso total ao disco" pro
   Terminal (Ajustes do Sistema › Privacidade e Segurança).

## 6. Fechar

Conferir que nenhum arquivo do WS sumiu e que as skills novas aparecem. Dizer em poucas linhas o que
entrou e os próximos passos: `/branding` se a marca ainda não tem mundo, `/semana` no domingo,
`/atualizar` no fim de cada sessão. A pasta EXTRAS pode ser apagada depois (com o ok dele).

## Regras

- Nada é apagado nem sobrescrito sem o ok; o que sai vai pra `_memoria/arquivo/`.
- Nada é instalado nem ligado sem o sim daquilo.
- Nunca pedir senha, token ou chave no chat.
- Não inventar dado; campo sem resposta fica em branco.
