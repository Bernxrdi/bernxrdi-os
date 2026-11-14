// Abre páginas de referência no Chromium headless, rola, tira print e lista as imagens grandes.
// Uso: PLAYWRIGHT_CORE=<pasta do playwright-core> node referencias.mjs <jobs.json> <pasta>
// jobs.json: [{"nome": "behance", "url": "https://...", "rolagens": 4}]
//            ou {"nome": "painel-1", "html": "/abs/painel.html", "png": "/abs/painel-1.png"} (print da página inteira)
// Escreve <pasta>/<nome>-tela.png e <pasta>/<nome>.json ({url, final, titulo, imagens: [{src, alt, w, h, link}]}).
// Quem chama é o referencias.py, que acha o node e o playwright-core sozinho.

import { readFileSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_CORE);
const jobs = JSON.parse(readFileSync(process.argv[2], "utf8"));
const pasta = process.argv[3];

const ACEITAR = /^(aceitar|aceitar tudo|permitir todos os cookies|allow all cookies|accept all|accept|ok|entendi|got it)$/i;
const espera = (ms) => new Promise((r) => setTimeout(r, ms));

const browser = await chromium.launch({ args: ["--disable-blink-features=AutomationControlled"] });
const contexto = await browser.newContext({
  viewport: { width: 1440, height: 1000 },
  deviceScaleFactor: 1,
  locale: "pt-BR",
  userAgent:
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
});

try {
  for (const job of jobs) {
    if (job.html) {
      // Painel montado pelo referencias.py: página local, print da página inteira.
      const page = await browser.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 1 });
      await page.goto(pathToFileURL(job.html).href, { waitUntil: "load" });
      await page.screenshot({ path: job.png, fullPage: true });
      await page.close();
      continue;
    }
    const page = await contexto.newPage();
    const saida = { url: job.url, final: null, titulo: null, imagens: [], erro: null };
    try {
      await page.goto(job.url, { waitUntil: "domcontentloaded", timeout: 45000 });
      await espera(3500);
      // Banner de cookie ou de login que dá pra fechar sem entrar em conta.
      for (const b of await page.locator("button, [role=button]").all()) {
        const t = ((await b.textContent().catch(() => "")) || "").trim();
        if (ACEITAR.test(t) && (await b.isVisible().catch(() => false))) {
          await b.click({ timeout: 2000 }).catch(() => {});
          await espera(800);
          break;
        }
      }
      await page.keyboard.press("Escape").catch(() => {});
      for (let i = 0; i < (job.rolagens ?? 4); i++) {
        await page.mouse.wheel(0, 900);
        await espera(1200);
      }
      await page.evaluate(() => window.scrollTo(0, 0));
      await espera(800);
      await page.screenshot({ path: join(pasta, `${job.nome}-tela.png`) });
      saida.final = page.url();
      saida.titulo = await page.title();
      saida.imagens = await page.evaluate(() => {
        const maior = (img) => {
          const set = img.getAttribute("srcset") || "";
          let melhor = { src: img.currentSrc || img.src, w: 0 };
          for (const parte of set.split(",")) {
            const [u, d] = parte.trim().split(/\s+/);
            const w = parseInt(d) || 0;
            if (u && w > melhor.w) melhor = { src: new URL(u, location.href).href, w };
          }
          return melhor.src;
        };
        return [...document.images]
          .filter((img) => img.naturalWidth >= 200 && img.naturalHeight >= 150)
          .map((img) => ({
            src: maior(img),
            alt: (img.alt || "").slice(0, 140),
            w: img.naturalWidth,
            h: img.naturalHeight,
            link: img.closest("a")?.href || null,
          }))
          .filter((i) => i.src && i.src.startsWith("http"));
      });
    } catch (e) {
      saida.erro = String(e.message || e).split("\n")[0];
    }
    writeFileSync(join(pasta, `${job.nome}.json`), JSON.stringify(saida, null, 1));
    console.log(`${job.nome}: ${saida.erro ? "erro, " + saida.erro : saida.imagens.length + " imagens"}`);
    await page.close();
  }
} finally {
  await browser.close();
}
