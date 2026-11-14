---
name: publicar-instagram
description: >
  O processo padrão pra postar e agendar no Instagram de qualquer conta da casa sem tomar restrição: API
  oficial da Meta, um app por marca, e o robô scripts/instagram-publicador.py publicando post, carrossel e
  story na hora marcada (a marca pessoal e cada produto entram pelo mesmo caminho, cada conta ligada
  uma vez). Três modos: LIGAR (conta nova: perfil profissional, app na Meta, testador, token, teste e
  agendamento), PROGRAMAR (a leva vira agenda.json, conferida e posta na fila) e POSTAR AGORA.
  Use quando ele chamar /publicar-instagram, ou disser "posta isso", "publica no instagram", "programa a
  leva", "agenda os posts", "sobe os stories", "liga o instagram do X", "conecta a conta no app da Meta",
  "cria o app da Meta", "o token venceu", "por que não postou".
---

# /publicar-instagram · postar e agendar no Instagram

O padrão saiu de uma conta de verdade: a leva inteira saiu sozinha, sem nenhuma restrição na conta.
Vale pra toda conta. O robô é `scripts/instagram-publicador.py` (na raiz, sem IA, de graça), as contas
ligadas moram em `~/.local/share/instagram-publicador/contas/` (fora de qualquer git) e cada conta tem a
página dela em `<pasta do Instagram>/PUBLICADOR.md`.

## Passo 0 · De quem é a conta?

Esta skill **publica de verdade**. Errar o mundo aqui é post no perfil errado.

> **De quem é esse post?** 1) a marca pessoal (o @ dele em `_memoria/empresa.md`) 2) um produto

| Resposta | conta no robô | pasta do Instagram |
|---|---|---|
| Marca pessoal | o @ dele, sem o @ | `marketing/instagram/` |
| Produto | o @ do produto, sem o @ | `<BASE>/marketing/instagram/` |

`python3 scripts/instagram-publicador.py --checar` mostra as contas ligadas. A conta não está lá: modo
LIGAR. Antes de qualquer publicação, dizer em qual @ vai sair e esperar o ok.

## As regras que seguram a conta

O robô já cumpre as que são de código; as outras a sessão cumpre. Nenhuma se negocia.

| regra | por quê |
|---|---|
| **Só a API oficial** (Instagram API com login do Instagram). Nada de login automático no navegador, biblioteca não oficial ou ferramenta que pede a senha da conta | é isso que a Meta derruba: login de fora parece invasão. Pela API, quem publica é um app que ele mesmo autorizou |
| **O robô só publica.** Seguir, curtir, comentar e mandar direct em massa ficam fora | é o que mais gera restrição em conta nova |
| **Um app por marca**, no portfólio da própria marca, na conta pessoal dele. **Nunca a BM de uma empresa** | problema num app não respinga na outra marca nem na empresa. Se a conta dele enxerga portfólio de empresa ou de cliente: não tocar |
| **O app fica em Desenvolvimento**, com a conta como testadora. Não vai pra revisão nem pra Live | pra publicar na própria conta, a Meta não pede revisão. Live pede verificação e política e não acrescenta nada |
| **Conta profissional** (Criador ou Empresa) | a API não publica em conta pessoal |
| **Token não passa pelo chat.** Ele copia no painel e a sessão roda `--colar-token`: lê a área de transferência, confere de quem é o token, guarda fora do git e limpa | token colado no chat fica exposto na conversa |
| **Teto: 25 publicações por conta em 24 h** (a Meta deixa 100) e **1 minuto entre uma e outra** | rajada é cara de robô; com folga, o ritmo parece de gente. Story conta |
| **Atrasou mais de 6 h, não sai sozinho:** vira "atrasado" e deixa recado | Mac desligado por dias soltaria a semana inteira de uma vez |
| **A Meta reclamou** (limite de chamadas, de posts, bloqueio temporário): a conta para 24 h sem tentar de novo, e o robô deixa recado | insistir depois do aviso é o que transforma aviso em restrição |
| **Erro comum: 3 tentativas** e para naquele item, com recado | não martelar a API com a mesma coisa quebrada |
| **Legenda com até 5 hashtags** e 2.200 caracteres; feed de 4:5 a 1.91:1, story 9:16; carrossel de 2 a 10. O `--programar` confere e não deixa entrar | a Meta recusa o que foge disso, e hashtag demais tem cara de spam |
| **Conta nova: a primeira publicação é um story**, ele confere no celular, e só depois a leva | se algo estiver errado, aparece num story, não num post do feed |

## LIGAR · conta nova (uma vez por conta)

O clique a clique do que é dele está em `referencias/ligar-conta.md`. A sessão adianta o que é dela e
entrega a parte dele numa lista só.

1. **A sessão:** `python3 scripts/instagram-publicador.py --ligar <conta> --pasta <pasta do Instagram>`
   (cria o arquivo do token em `~/.local/share/instagram-publicador/contas/`, fora de qualquer git, e a pasta)
2. **Ele** (uns 15 min, o Instagram no celular e o painel da Meta no computador): conta profissional,
   portfólio da marca, o app, o testador, gerar o token e **copiar**. Ele diz "copiei"
3. **A sessão:** `--colar-token <conta>` e depois `--checar --conta <conta>`. Tudo pronto: segue.
   Na primeira conta do Mac, o `--checar` também cobra onde as imagens ficam públicas por alguns
   minutos (`~/.local/share/instagram-publicador/supabase.json`; o passo a passo está em
   `referencias/ligar-conta.md`, "As imagens")
4. **O primeiro story:** o primeiro da leva com `--agora <id>`. Ele confere no celular
5. **O agendamento**, com o sim dele: `scripts/robos.sh ligar instagram-publicador` (o mesmo que
   `--instalar`: um agendamento só roda todas as contas). Já ligado: nada a fazer
6. **A página da conta:** `<pasta>/PUBLICADOR.md` pelo modelo do fim de `referencias/ligar-conta.md`
7. Avisar que entra no `/atualizar`: ferramentas, infra (app e portfólio), automações e a decisão

## PROGRAMAR · a leva

As peças chegam aprovadas (passaram pelo `revisor-marca` e, com texto, pelo `revisor-copy`). A sessão
monta a `agenda.json` dentro da pasta da leva:

```json
{
  "leva": "leva-01-AAAA-MM-DD",
  "itens": [
    {"id": "leva-01/story-bastidor-01", "quando": "AAAA-MM-DDT09:00:00-03:00", "tipo": "story",
     "arquivos": ["leva-01-AAAA-MM-DD/stories/bastidor-01.png"], "legenda": null,
     "grupo": "destaque-bastidor", "depois": "monta o destaque \"bastidor\" com os stories de hoje e põe a capa destaques/capas/bastidor.png"},
    {"id": "leva-01/01-ideia", "quando": "AAAA-MM-DDT19:00:00-03:00", "tipo": "carrossel",
     "arquivos": ["leva-01-AAAA-MM-DD/01-ideia/01.png", "leva-01-AAAA-MM-DD/01-ideia/02.png"],
     "legenda": "leva-01-AAAA-MM-DD/01-ideia/legenda.md"}
  ]
}
```

| campo | o que é |
|---|---|
| `id` | único e fixo. É ele que impede postar duas vezes; não trocar depois de programado |
| `quando` | data e hora com o fuso (`-03:00`), do calendário da leva |
| `tipo` | `post`, `carrossel` ou `story` (reel ainda não está no robô) |
| `arquivos` | PNG ou JPG, com o caminho a partir da pasta do Instagram da conta. O robô converte em JPEG |
| `legenda` | o `.md` da legenda (story vai `null`) |
| `grupo` e `depois` | opcionais: quando o último item do grupo sobe, o robô deixa recado com o `depois` (destaque, fixar) |

1. Mostrar a ele a leva em tabela (dia, hora, tipo, peça) e esperar o ok. **Esse ok vale pra leva
   inteira:** depois o robô solta sozinho, na hora de cada uma
2. `--programar <pasta da leva>` (a conta sai da pasta). Reclamou de alguma coisa: nada entrou; consertar
   a peça ou a agenda, nunca afrouxar a regra
3. `--fila --conta <conta>` e uma linha na tabela de levas do `PUBLICADOR.md` da conta
4. A data marcada vai pra linha da peça em `marketing/fila.md`

## POSTAR AGORA

`--agora <id> --conta <conta>`, com o item já na fila. Peça avulsa: uma `agenda.json` pequena numa pasta
`avulso-AAAA-MM-DD/`, `--programar` e `--agora`. O teto e o minuto de espaço valem aqui também.

## Quando algo não sai

| ele diz ou o recado diz | o que fazer |
|---|---|
| "por que não postou?" | `--checar`: conta, token, limite, fila e se o agendamento está rodando |
| agendamento "instalado, mas o macOS não deixa rodar" | é dele: Ajustes do Sistema > Geral > Itens de Início e Extensões > Permitir em segundo plano, ligar o do uv (aparece como "OpenAI OpCo, LLC", quem assina o uv). Esse liga também a esteira e o radar |
| itens "atrasado" | com ele: remarcar (`--retomar <id> --quando <nova hora>`), soltar já (`--agora <id>`) ou `--pausar <id>`. Vários atrasados: espalhar pelos próximos dias, não soltar todos |
| "erro" 3 vezes | ler o erro no `--fila`, consertar e `--retomar <id>` |
| conta "parada" (a Meta reclamou) | esperar as 24 h. A próxima leva sai mais leve (menos itens por dia, mais espaço entre eles) |
| token vencendo | o robô renova sozinho a 10 dias do fim. Não conseguiu: token novo no painel, ele copia, `--colar-token` |
| desligar tudo | `scripts/robos.sh desligar instagram-publicador` ou `--desinstalar` (para o agendamento de todas as contas; a fila fica guardada) |

## O que a Meta não deixa automatizar (fica no celular)

Montar o destaque e trocar a capa, fixar post, sticker de link no story (o story diz "o link está na
bio"), editar o perfil (bio, foto, link), música no post ou no story, e o reel (ainda não está no robô).
O robô deixa recado na hora certa pelo `grupo`/`depois`.

## Fora do padrão

- **TikTok e LinkedIn:** o padrão é só Instagram. Os scripts antigos (`scripts/publish-postforme.js`
  e `scripts/publish-graph-api.js`, desta skill) ficam guardados, sem uso; TikTok, só decidindo com ele antes
- **Nunca** publicar sem o ok dele, nunca postar com conta ou app de empresa
