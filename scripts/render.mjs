// Tira um PNG de cada peça de um HTML, no tamanho da própria peça.
// Uso: PLAYWRIGHT_CORE=<pasta do playwright-core> node render.mjs <pagina.html> <seletor> <pasta> [prefixo]
// Cada elemento que casa com o seletor vira <pasta>/<data-peca>.png (ou <prefixo>-01.png, -02...).
// Quem chama é o render.py, que acha o node e o playwright-core sozinho.

import { createRequire } from "node:module";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_CORE);
const [html, seletor, pasta, prefixo = "peca"] = process.argv.slice(2);

const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 2400, height: 2400 }, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(html).href, { waitUntil: "load" });
  await page.evaluate(async () => {
    await document.fonts.ready;
    await Promise.all([...document.images].map((i) => (i.complete ? null : i.decode().catch(() => null))));
  });
  const pecas = await page.locator(seletor).all();
  if (!pecas.length) throw new Error(`nenhum elemento com o seletor ${seletor}`);
  for (const [i, peca] of pecas.entries()) {
    const nome = (await peca.getAttribute("data-peca")) || `${prefixo}-${String(i + 1).padStart(2, "0")}`;
    const png = join(pasta, `${nome}.png`);
    await peca.screenshot({ path: png });
    const caixa = await peca.boundingBox();
    console.log(`${png} (${Math.round(caixa.width)}x${Math.round(caixa.height)})`);
  }
} finally {
  await browser.close();
}
