<!-- o clique a clique de ligar uma conta do Instagram no robô · quem lê: o /publicar-instagram, modo LIGAR -->
# Ligar uma conta do Instagram no publicador

A sessão manda pra ele esta lista inteira de uma vez, com o nome da marca no lugar de `<Marca>` e o @ no
lugar de `<@conta>`. Tudo na **conta pessoal dele** no Facebook. Nunca no portfólio de uma empresa
(se a conta dele enxerga algum).

## A parte dele (uns 15 min)

**1. A conta profissional** (no celular, no app do Instagram, entrando com o `<@conta>`)
Configurações > Tipo de conta e ferramentas > Mudar para conta profissional. Pessoa: **Criador**. Produto:
**Empresa** (categoria Aplicativo, se for app). Os dois servem pra API. Já é profissional: pula.

**2. O portfólio da marca** (no computador, business.facebook.com)
Se a marca ainda não tem portfólio empresarial, criar um com o nome dela (`<Marca>`). Não precisa
verificar. Já tem: usar o dela.

**3. O app** (developers.facebook.com)
Meus apps > Criar app > nome **"<Marca> Publicador"** > caso de uso **"Gerenciar mensagens e conteúdo no
Instagram"** > tipo Empresa > conectar ao portfólio da marca. O app fica em **Desenvolvimento**: não
publicar, não pedir revisão.

**4. A conta no app**
No painel do app: Instagram > **Configuração da API com login do Instagram** > Gerar tokens de acesso >
Adicionar conta > entrar com o `<@conta>` e aceitar as permissões (a de publicar conteúdo é a que importa).
Se pedir: Funções do app > **Testadores do Instagram** > adicionar o `<@conta>`, e aceitar o convite no app
do Instagram (Configurações > Apps e sites > Convites de testador).

**5. O token**
Aparecem o ID da conta e o botão **Gerar token**. Gerar, **copiar** e não colar em lugar nenhum. Dizer
"copiei" na sessão.

## A parte da sessão

```
python3 scripts/instagram-publicador.py --ligar <conta> --pasta <pasta do Instagram>   # antes de mandar a lista
python3 scripts/instagram-publicador.py --colar-token <conta>                          # depois do "copiei"
python3 scripts/instagram-publicador.py --checar --conta <conta>
python3 scripts/instagram-publicador.py --agora <id do primeiro story> --conta <conta>  # com a leva já programada
scripts/robos.sh ligar instagram-publicador     # com o sim dele (o mesmo que --instalar)
```

O `--colar-token` recusa token de outra conta (confere o @ com a Meta) e limpa a área de transferência.
O ID da conta vem do próprio token: ele não precisa copiar.

**As imagens.** O Instagram busca cada imagem por um link público. O robô sobe a imagem num bucket
público (`instagram`) de um projeto do Supabase (uma pasta por conta), espera publicar e apaga. Um
projeto serve todas as contas, e o plano grátis basta. Uma vez por Mac:

1. **Ele** cria um projeto em supabase.com (conta pessoal; nunca o de uma empresa) ou usa um que já
   tem, e copia a URL do projeto e a chave secreta (no painel do projeto, nas chaves de API: a `service_role`
   ou a `sb_secret_...`)
2. **Ele** cola as duas, no próprio Mac, em `~/.local/share/instagram-publicador/supabase.json`:
   `{"url": "https://<projeto>.supabase.co", "service_key": "<a chave>"}`. A chave nunca passa pelo chat
3. **A sessão** roda `--checar`: o robô cria o bucket sozinho na primeira vez

Uma conta pode usar outro projeto: ganha um campo `"supabase"` no arquivo dela, com `url`,
`service_key` e `bucket`.

## Deu errado

| aparece | o que é |
|---|---|
| "esse token é do @outro" | ele entrou com a conta errada no passo 4: sair, entrar com o `<@conta>` e gerar de novo |
| "Insufficient permission" ou "(#10)" | a permissão de publicar não foi aceita: refazer o passo 4 |
| a conta não aparece pra adicionar | ainda é conta pessoal (passo 1) ou falta aceitar o convite de testador |
| "Invalid OAuth access token" | token copiado pela metade ou de outro app: gerar e copiar de novo |

## Modelo da página da conta (`<pasta do Instagram>/PUBLICADOR.md`)

```markdown
<!-- o publicador do Instagram do <@conta> · ligado em AAAA-MM-DD · quem lê: a sessão, no /publicar-instagram -->
# Publicador do Instagram · <Marca>

O processo é o padrão do `/publicar-instagram`. Aqui fica só o que é desta conta.

- **Conta:** <@conta> (Criador ou Empresa), id <id que o --checar mostrou>
- **App:** "<Marca> Publicador", em Desenvolvimento, no portfólio "<portfólio>", conta pessoal dele
- **Token:** gerado em AAAA-MM-DD; o robô renova sozinho
- **Comandos:** sempre com `--conta <conta>`

## As levas

| leva | agenda | estado |
|---|---|---|
```
