<!-- quem escreve: as skills da esteira e o robô (scripts/esteira.py), uma linha por peça, mudando o estado. Quem lê: o /abrir (o que está "pra aprovar") e o /semana. O que está "no ar" há mais de 14 dias sai pela /faxina. -->
# Fila · o que está sendo feito, o que espera ele, o que já saiu

> Uma fila só pra todas as marcas (a pessoal e cada produto). Cada peça uma linha: o que é, de qual
> marca, onde está o arquivo e o estado. O `/abrir` mostra o que está **pra aprovar**; ele aprova ou
> pede ajuste.

Estados: produzindo · **pra aprovar** · aprovada · agendada · no ar · descartada.

| peça | marca | tipo | arquivo | estado | desde |
|---|---|---|---|---|---|
