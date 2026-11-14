// Abre a Biblioteca de Anúncios da Meta (anúncios ativos no Brasil) por concorrente ou por assunto e devolve
// cada anúncio: o texto do cartão (página, data de início, corpo), a imagem, se é vídeo, e a print do cartão
// inteiro como aparece na Biblioteca (imagem + texto + página).
// Uso: PLAYWRIGHT_CORE=<pasta do playwright-core> node concorrentes.mjs <jobs.json> <pasta>
// jobs.json: [{"nome": "concorrente-a", "busca": "Concorrente A", "paginas": ["concorrente a"], "rolagens": 6, "prints": "<dir>",
//              "max_prints": 15, "ja_tem": ["<id>", ...]}]
// "paginas" vazio = busca por assunto (fica tudo). Escreve <pasta>/<nome>.json. Quem chama é o concorrentes.py.

import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { createRequire } from "node:module";
import { join } from "node:path";

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_CORE);
const jobs = JSON.parse(readFileSync(process.argv[2], "utf8"));
const pasta = process.argv[3];
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const MESES = { jan: 0, fev: 1, mar: 2, abr: 3, mai: 4, jun: 5, jul: 6, ago: 7, set: 8, out: 9, nov: 10, dez: 11 };
const inicio = (a) => {
  const m = a.texto.match(/Veiculação iniciada em (\d{1,2}) de (\w{3})\.? de (\d{4})/);
  return m ? new Date(+m[3], MESES[m[2].toLowerCase()] ?? 0, +m[1]).getTime() : Infinity;
};

const browser = await chromium.launch({ args: ["--disable-blink-features=AutomationControlled"] });
const contexto = await browser.newContext({
  viewport: { width: 1400, height: 1000 },
  deviceScaleFactor: 2,
  locale: "pt-BR",
  userAgent: "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
});

try {
  for (const job of jobs) {
    const page = await contexto.newPage();
    const saida = { busca: job.busca, url: null, anuncios: [], erro: null };
    try {
      saida.url = "https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=BR&media_type=all"
        + "&search_type=keyword_unordered&q=" + encodeURIComponent(job.busca);
      await page.goto(saida.url, { waitUntil: "domcontentloaded", timeout: 60000 });
      await espera(6000);
      for (let i = 0; i < (job.rolagens ?? 6); i++) {
        await page.mouse.wheel(0, 1800);
        await espera(1500);
      }
      saida.anuncios = await page.evaluate((paginas) => {
        const norm = (s) => (s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase()
          .replace(/[^a-z0-9]+/g, " ").trim();
        const rotulo = /^(Identificação da biblioteca|ID da biblioteca|Library ID):\s*\d+/;
        const marcas = [...document.querySelectorAll("span, div")]
          .filter((e) => e.children.length === 0 && rotulo.test(e.textContent.trim()));
        const vistos = new Set();
        const lista = [];
        for (const m of marcas) {
          const id = (m.textContent.match(/\d{6,}/) || [])[0];
          if (!id || vistos.has(id)) continue;
          vistos.add(id);
          // sobe até o cartão: o primeiro pai que tem o "Patrocinado" e a mídia do anúncio
          let c = m;
          for (let i = 0; i < 14 && c.parentElement; i++) {
            c = c.parentElement;
            const midia = c.querySelector("video") || [...c.querySelectorAll("img")].some((im) => im.naturalWidth >= 200);
            if (/Patrocinado|Sponsored/.test(c.innerText || "") && midia) break;
          }
          const linhas = (c.innerText || "").split("\n").map((l) => l.trim()).filter((l) => l && l !== "​");
          const i = linhas.findIndex((l) => l === "Patrocinado" || l === "Sponsored");
          const pagina = i > 0 ? linhas[i - 1] : "";
          if (paginas.length && !paginas.some((p) => p && (" " + norm(pagina) + " ").includes(" " + p + " "))) continue;
          const imgs = [...c.querySelectorAll("img")].filter((im) => im.naturalWidth >= 200)
            .sort((a, b) => b.naturalWidth * b.naturalHeight - a.naturalWidth * a.naturalHeight);
          const video = c.querySelector("video");
          c.setAttribute("data-anuncio", id);
          lista.push({ id, pagina, texto: (c.innerText || "").slice(0, 3000),
                       imagem: imgs[0]?.currentSrc || imgs[0]?.src || video?.poster || null, video: !!video });
        }
        return lista;
      }, job.paginas || []);
      // A print do cartão como aparece na Biblioteca, só dos que ainda não têm; os mais antigos no ar primeiro
      if (job.prints) {
        mkdirSync(job.prints, { recursive: true });
        const ja = new Set(job.ja_tem || []);
        let feitas = 0;
        for (const a of [...saida.anuncios].sort((x, y) => inicio(x) - inicio(y))) {
          if (ja.has(a.id) || feitas >= (job.max_prints ?? 15)) continue;
          try {
            const alvo = page.locator(`[data-anuncio="${a.id}"]`).first();
            await alvo.scrollIntoViewIfNeeded({ timeout: 5000 });
            await espera(700);
            await alvo.screenshot({ path: join(job.prints, `${a.id}.png`), timeout: 10000 });
            a.print = join(job.prints, `${a.id}.png`);
            feitas++;
          } catch {}
        }
      }
    } catch (e) {
      saida.erro = String(e.message || e).split("\n")[0];
    }
    writeFileSync(join(pasta, `${job.nome}.json`), JSON.stringify(saida, null, 1));
    console.log(`${job.nome}: ${saida.erro ? "erro, " + saida.erro : saida.anuncios.length + " anúncios"}`);
    await page.close();
    await espera(2000 + Math.random() * 2000);
  }
} finally {
  await browser.close();
}
