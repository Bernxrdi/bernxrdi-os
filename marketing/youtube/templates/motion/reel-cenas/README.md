# Cenas de reel que funcionaram

Pra usar com o `reel-base.template.html` (cada pasta tem `reel.json`, `cenas.html`, `cenas.css` quando
precisa, e `roteiro.js`, do jeito que o `scripts/reel/montar-motion.py` lê de `episodios/<ep>/motion-fonte/`).
Os tempos vêm das deixas (palavras da fala): copiar a cena, trocar as deixas e os textos. Os textos daqui
são placeholder; as cores vêm do `:root` do modelo base (trocar pelo design-guide).

- `chat-e-resultado/` · **o padrão** (explicativo e completo). Chat com a mensagem sendo digitada e o
  cursor enviando; o cartão do resultado com a barra enchendo; final em motion. Tem também o modelo do
  `trechos.json` (como os trechos são escolhidos e cortados) e o da legenda do post (`legenda.md`)
- `lista-e-cartoes/` · lista que acende item por item e vira a frase de junção; dois cartões
  ("01 / 02") trocando de lugar, o segundo ganhando o selo
- `passos-com-check/` · passos numerados que acendem com check

Cada cena nova que ele aprovar entra aqui, numa pasta com nome do que ela faz (não do tema do reel), e
ganha uma linha neste README.

Não fazer: caixa de texto por cima do rosto (motion é cena cheia) e reel curto demais, sem a ideia
fechar. Ajustes dele: `contexto/aprendizados.md`.
