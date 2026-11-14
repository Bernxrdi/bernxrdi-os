<!-- quem lê: o Claude, ao escrever "A arquitetura" de cada ficha do banco (no /semana, na sessão: robô não usa IA). -->
# Como ler uma referência · a arquitetura

De cada referência, guardar **o que faz ela chamar atenção pra ele**, os elementos da imagem, do
vídeo, do canal. Não é descrever a peça: é **desmontar** em partes que dá
pra reusar. A ficha (`ref.md`) já traz as medidas do script; aqui é a leitura.

**O que olhar:** as imagens da pasta (`gancho.jpg`, `quadros.jpg`, `capa`, `slide-NN`, `thumb`,
`painel*.png`), a `fala.txt` e a `legenda.txt`. Uma imagem de cada vez, só as que a ficha cita.

## O que escrever em toda ficha (no lugar do "a analisar")

1. **O que para o scroll**, numa frase: o elemento que pega no primeiro segundo
2. **Por que pega:** o que ele dispara (surpresa, desejo, identificação, tensão, curiosidade) e por quê
3. **As peças**, pelo tipo (abaixo), em lista curta. Contar quando der ("4 dos 6 slides têm uma palavra só")
4. **Pra nós:** o que transplantar, pra qual marca (a pessoal, um produto) e pra qual
   peça (reel, criativo, thumb, carrossel, story, motion, a grade); e o que **não** pegar (o "nunca" do
   design-guide, o mundo da marca, a voz: guru, choque, "fique rico")
5. **Atualizar** o topo (marca, pra quê), o comentário do topo pra `estado: analisada em <data>` e a
   linha do `banco.md` (o que pegar numa linha, a marca, "analisada")

## Imagem (criativo, post, carrossel, story, thumb)

- **Composição:** onde fica o foco, a grade, quanto espaço vazio
- **Hierarquia:** o que se lê primeiro, segundo, terceiro
- **Tipografia:** família aparente (serifa, grotesca, condensada, manuscrita), peso, caixa, tamanho
  relativo, como o texto senta na imagem
- **Cor:** a paleta (as medidas trazem as cores e quanto de cada), o contraste, o acento
- **Imagem:** foto, 3D, ilustração ou print; luz; enquadramento (aberto, médio, close); gente ou objeto
- **Texto na arte:** o gancho, quantas palavras, a fórmula (`/copywriter`, Jim)
- **A técnica** de direção de arte (`.claude/skills/branding/referencias/worldbuilding.md` §26) e, no
  anúncio, o modelo do criativo (Eslen §17, `/copywriter`)
- **Carrossel:** a capa, o miolo (uma ideia por slide?), o fecho; o que faz deslizar

## Vídeo (reel, short, YouTube, TikTok, vídeo do grupo)

- **O gancho:** os 3 primeiros segundos (`gancho.jpg`) e a primeira frase da `fala.txt`. O que se vê,
  o que se ouve, o que aparece escrito
- **O ritmo:** planos e segundos por plano (medidas); onde acelera e onde respira
- **A legenda:** estilo, posição, palavra destacada, tamanho
- **O motion:** tem? de que tipo (texto cinético, mockup de tela, número, zoom, B-roll, cena cheia)?
  quanto do vídeo? Parece de verdade ou de modelo pronto?
- **Câmera e luz:** enquadramento, movimento, cenário, cor do vídeo
- **Áudio:** fala por cima, música (o clima), efeito sonoro
- **A estrutura:** gancho → desenvolvimento → fecho; a duração; a chamada
- **O tipo** nos nossos formatos (lifestyle, treino, fala, explicativo, produto: `marketing/formatos.md`)

## Anúncio de concorrente (o banco de anúncios de um produto)

As fichas de `<BASE>/pesquisa/anuncios/fichas/`, que o `scripts/concorrentes.py` abre pros anúncios
há mais tempo no ar. Olhar a print (o cartão como aparece na Biblioteca) e a arte grande. Escrever
no lugar do "a analisar", nesta ordem:

- **O que é deles na imagem:** a marca, a cor, o rosto (celebridade, fundador, ator), a tela do
  produto, o elemento que só eles têm. É o que não dá pra pegar
- **Como funciona:** o modelo do criativo (Eslen §17: analogia visual, situação extrema,
  consequência, competição, interação, distorção), o gancho (as primeiras palavras da arte e do texto,
  pela fórmula do Jim), a promessa, a prova, a chamada e pra onde leva (WhatsApp, loja de app, site)
- **Por que converte** (hipótese, com o sinal): os dias no ar, as versões ("N anúncios usam esse
  criativo" = escalaram), o formato; a dor ou o desejo que pega, nas palavras da persona
- **Pra nós:** o que transplantar pro nosso produto e o que fugir: o coro do nicho (a promessa que
  todo concorrente repete), a regra da Meta (nunca afirmar atributo pessoal de quem lê: saúde,
  dinheiro, corpo), o ângulo que já tem dono
- **O que pega:** uma linha só, começando com `**O que pega:**` (é ela que aparece no `banco.md`)
- Trocar o comentário do topo pra `estado: analisada em <data>`

## Perfil do Instagram

As sete linhas de "O que tirar de cada perfil" do estudo de perfis
(`.claude/skills/branding/referencias/estudo-perfis.md`). Sem a sessão do Instagram, o painel só tem a
grade: ler o visual e dizer que o que rende fica pra coleta com a sessão.

## Canal do YouTube

- **Thumbs:** o padrão (rosto, texto, cor, layout, emoji) e o que muda nas que mais deram view (`painel.png`)
- **Títulos:** a fórmula dos que estouraram contra a mediana (`videos.md`)
- **Duração típica, ritmo de postagem, séries**
- **O mundo do canal** numa frase

## Regras

- Desmontar, não descrever. Cada linha é uma peça que dá pra usar ou evitar
- O número da referência é dela: não vira meta nem promessa nossa
- Referência é estudo: nenhuma imagem dela entra em peça
- Uma ficha cabe numa tela: de 12 a 25 linhas na arquitetura
