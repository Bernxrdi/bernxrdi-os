// Entra nos perfis do Instagram numa sessão própria (navegador separado, guardado fora do workspace)
// e devolve os últimos posts de cada um, com legenda, data e interações.
// Uso: PLAYWRIGHT_CORE=<pasta do playwright-core> node perfis-instagram.mjs <args.json>
// args.json: {modo: "entrar"|"checar"|"coletar"|"post", sessao, ua, canal, janela, perfis: [...], posts, pasta,
//             codigo, saida}
// coletar escreve <pasta>/<perfil>/dados.json ({perfil, posts, aviso}) e <pasta>/<perfil>/tela.png.
// post (um post ou reel solto, pro banco de referências) escreve <saida> ({post, aviso}).
// Quem chama é o perfis-instagram.py, que acha o node e o playwright-core sozinho.

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { join } from "node:path";

const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_CORE);
const a = JSON.parse(readFileSync(process.argv[2], "utf8"));

const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const acaso = (min, max) => espera(min + Math.random() * (max - min));
const APP_ID = "936619743392459"; // o mesmo que o instagram.com manda nas chamadas dele

async function abrir(headless) {
  const opcoes = {
    headless,
    viewport: { width: 430, height: 932 }, // largura de celular: a tela sai como no app
    deviceScaleFactor: 2,
    locale: "pt-BR",
    args: ["--disable-blink-features=AutomationControlled"],
    ...(a.ua ? { userAgent: a.ua } : {}),
  };
  try {
    return await chromium.launchPersistentContext(a.sessao, { ...opcoes, ...(a.canal ? { channel: a.canal } : {}) });
  } catch (e) {
    if (/user data directory is already in use|ProcessSingleton|SingletonLock/i.test(String(e))) {
      throw new Error("a sessão do Instagram já está aberta em outra janela; feche e rode de novo");
    }
    if (!a.canal) throw e;
    return await chromium.launchPersistentContext(a.sessao, opcoes); // sem o Chrome do Mac: Chromium
  }
}

const logado = async (ctx) =>
  (await ctx.cookies("https://www.instagram.com")).some((c) => c.name === "sessionid" && c.value);

async function api(page, caminho) {
  return page.evaluate(
    async ({ caminho, appId }) => {
      const csrf = (document.cookie.match(/csrftoken=([^;]+)/) || [])[1] || "";
      const r = await fetch(caminho, {
        headers: { "X-IG-App-ID": appId, "X-Requested-With": "XMLHttpRequest", "X-CSRFToken": csrf },
        credentials: "include",
      });
      const texto = await r.text();
      let json = null;
      try { json = JSON.parse(texto); } catch {}
      return { status: r.status, json };
    },
    { caminho, appId: APP_ID },
  );
}

// A imagem menor que ainda tenha 640 px de largura (dá pra ler e não pesa).
const melhor = (cands) => {
  if (!cands?.length) return null;
  const ok = cands.filter((c) => c.width >= 640).sort((x, y) => x.width - y.width);
  return (ok[0] || cands[0]).url;
};

function deFeed(it) {
  const tipo = it.media_type === 8 ? "carrossel" : it.product_type === "clips" ? "reel" : it.media_type === 2 ? "video" : "foto";
  const imagens = it.media_type === 8
    ? (it.carousel_media || []).map((c) => melhor(c.image_versions2?.candidates))
    : [melhor(it.image_versions2?.candidates)];
  return {
    codigo: it.code,
    data: it.taken_at,
    tipo,
    fixado: !!it.timeline_pinned_user_ids?.length,
    curtidas: it.like_and_view_counts_disabled ? null : it.like_count ?? null,
    comentarios: it.comment_count ?? null,
    plays: it.play_count ?? it.ig_play_count ?? it.view_count ?? null,
    duracao: it.video_duration ? Math.round(it.video_duration) : null,
    largura: it.original_width ?? null,
    altura: it.original_height ?? null,
    legenda: it.caption?.text || "",
    imagens: imagens.filter(Boolean).slice(0, 10),
    usuario: it.user?.username || it.owner?.username || null,
    videos: (it.media_type === 8 ? it.carousel_media || [] : [it])
      .map((c) => c.video_versions?.[0]?.url).filter(Boolean).slice(0, 3),
  };
}

function deGraphql(n) {
  const tipo = n.__typename === "GraphSidecar" ? "carrossel" : n.product_type === "clips" ? "reel" : n.is_video ? "video" : "foto";
  const filhos = n.edge_sidecar_to_children?.edges?.map((e) => e.node.display_url) || [];
  return {
    codigo: n.shortcode,
    data: n.taken_at_timestamp,
    tipo,
    fixado: !!n.pinned_for_users?.length,
    curtidas: n.edge_liked_by?.count ?? n.edge_media_preview_like?.count ?? null,
    comentarios: n.edge_media_to_comment?.count ?? null,
    plays: n.video_view_count ?? null,
    duracao: n.video_duration ? Math.round(n.video_duration) : null,
    largura: n.dimensions?.width ?? null,
    altura: n.dimensions?.height ?? null,
    legenda: n.edge_media_to_caption?.edges?.[0]?.node?.text || "",
    imagens: (tipo === "carrossel" && filhos.length ? filhos : [n.display_url]).filter(Boolean).slice(0, 10),
  };
}

const perfilDe = (u) => ({
  id: u.id || u.pk || null,
  usuario: u.username,
  nome: u.full_name || "",
  bio: u.biography || "",
  link: u.external_url || "",
  categoria: u.category_name || u.category || "",
  seguidores: u.edge_followed_by?.count ?? u.follower_count ?? null,
  seguindo: u.edge_follow?.count ?? u.following_count ?? null,
  total_posts: u.edge_owner_to_timeline_media?.count ?? u.media_count ?? null,
  verificado: !!u.is_verified,
  privado: !!u.is_private,
  segue: !!(u.followed_by_viewer || u.friendship_status?.following),
});

// Acha, em qualquer JSON que a página recebeu, os posts (formato da API v1) e o perfil.
function varrer(o, nome, posts, achouPerfil, prof = 0) {
  if (!o || typeof o !== "object" || prof > 60) return;
  if (o.code && o.taken_at && (o.image_versions2 || o.carousel_media)) {
    const dono = o.user?.username || o.owner?.username;
    const junto = o.coauthor_producers?.some((c) => c.username === nome);
    if ((!nome || !dono || dono.toLowerCase() === nome || junto) && !posts.has(o.code)) posts.set(o.code, o);
    return;
  }
  if (o.username?.toLowerCase?.() === nome && (o.follower_count !== undefined || o.edge_followed_by)) achouPerfil(o);
  for (const v of Array.isArray(o) ? o : Object.values(o)) varrer(v, nome, posts, achouPerfil, prof + 1);
}

// Três caminhos, do mais completo pro mais simples: a API com a sessão (posts com números), o que a
// própria página carregou enquanto rolava, e só a grade (imagem e link, sem número nem data).
async function coletarPerfil(page, nome, comLogin) {
  const saida = { perfil: null, posts: [], aviso: null };
  const daPagina = new Map();
  let usuario = null;
  const achouPerfil = (u) => { usuario ??= u; };
  const ouvir = async (r) => {
    if (!/instagram\.com\/(graphql|api)\//.test(r.url())) return;
    try { varrer(JSON.parse(await r.text()), nome, daPagina, achouPerfil); } catch {}
  };
  page.on("response", ouvir);
  try {
    const resp = await page.goto(`https://www.instagram.com/${nome}/`, { waitUntil: "domcontentloaded", timeout: 45000 });
    await acaso(3000, 4500);
    if (/\/challenge\/|\/accounts\/suspended/.test(page.url())) {
      throw new Error("o Instagram pediu verificação da conta; entre pelo app e rode --entrar de novo");
    }
    if (resp?.status() === 404) throw new Error("perfil não existe");
    await page.keyboard.press("Escape").catch(() => {});
    await page.screenshot({ path: join(a.pasta, nome, "tela.png") }).catch(() => {});

    const info = await api(page, `/api/v1/users/web_profile_info/?username=${encodeURIComponent(nome)}`);
    if (info.json?.data?.user) usuario = info.json.data.user;
    for (const t of await page.evaluate(() =>
      [...document.querySelectorAll('script[type="application/json"]')].map((s) => s.textContent))) {
      try { varrer(JSON.parse(t), nome, daPagina, achouPerfil); } catch {}
    }
    if (!usuario) {
      if (info.status === 404) throw new Error("perfil não existe");
      if (comLogin && (info.status === 401 || info.status === 429)) throw new Error(`o Instagram limitou (${info.status}); esperar umas horas`);
      throw new Error(`a página não trouxe o perfil (${info.status}); olhe o tela.png`);
    }
    saida.perfil = perfilDe(usuario);
    const fechado = saida.perfil.privado && !saida.perfil.segue;
    if (fechado) saida.aviso = "perfil privado";

    // 1) A API, com a sessão.
    if (comLogin && saida.perfil.id && !fechado) {
      let max = null;
      while (saida.posts.length < a.posts) {
        await acaso(1500, 3000);
        const r = await api(page, `/api/v1/feed/user/${saida.perfil.id}/?count=12${max ? `&max_id=${encodeURIComponent(max)}` : ""}`);
        if (r.status !== 200 || !Array.isArray(r.json?.items)) {
          if (saida.posts.length) saida.aviso = `a lista parou no post ${saida.posts.length} (${r.status})`;
          break;
        }
        saida.posts.push(...r.json.items.map(deFeed));
        if (!r.json.more_available || !r.json.next_max_id) break;
        max = r.json.next_max_id;
      }
    }
    // 2) O que a página carregou (rolando, com a sessão, ela traz mais).
    if (!saida.posts.length && !fechado) {
      saida.posts = (usuario.edge_owner_to_timeline_media?.edges || []).map((e) => deGraphql(e.node));
      for (let i = 0, antes = -1; comLogin && daPagina.size < a.posts && daPagina.size !== antes && i < 8; i++) {
        antes = daPagina.size;
        await page.mouse.wheel(0, 2400);
        await acaso(1800, 2800);
      }
      if (daPagina.size > saida.posts.length) {
        saida.posts = [...daPagina.values()].map(deFeed)
          .sort((x, y) => (y.fixado - x.fixado) || (y.data - x.data));
      }
    }
    // 3) Só a grade.
    if (!saida.posts.length && !fechado) {
      const grade = await page.evaluate(() =>
        [...document.querySelectorAll('a[href*="/p/"], a[href*="/reel/"]')].map((el) => {
          const img = el.querySelector("img");
          return { href: el.getAttribute("href") || "", src: img?.currentSrc || img?.src || null, alt: img?.alt || "" };
        }).filter((x) => x.src));
      const vistos = new Set();
      for (const g of grade) {
        const codigo = g.href.split("/").filter(Boolean).pop();
        if (vistos.has(codigo)) continue;
        vistos.add(codigo);
        saida.posts.push({
          codigo, data: null, tipo: g.href.includes("/reel/") ? "reel" : "post", fixado: false,
          curtidas: null, comentarios: null, plays: null, duracao: null, largura: null, altura: null,
          legenda: "", alt: g.alt.slice(0, 200), imagens: [g.src],
        });
      }
      if (saida.posts.length) saida.aviso = `${comLogin ? "" : "sem sessão: "}só a grade (sem data nem interações)`;
    }
    saida.posts = saida.posts.slice(0, a.posts);
    return saida;
  } finally {
    page.off("response", ouvir);
  }
}

const ALFA = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
const idDoCodigo = (codigo) =>
  [...codigo.slice(0, 11)].reduce((n, c) => n * 64n + BigInt(ALFA.indexOf(c)), 0n).toString();

// Um post ou reel solto: a API com a sessão; sem ela, o que a página carregou; por último, as meta tags.
async function coletarPost(page, codigo, comLogin) {
  const daPagina = new Map();
  const ouvir = async (r) => {
    if (!/instagram\.com\/(graphql|api)\//.test(r.url())) return;
    try { varrer(JSON.parse(await r.text()), null, daPagina, () => {}); } catch {}
  };
  page.on("response", ouvir);
  try {
    await page.goto(`https://www.instagram.com/p/${codigo}/`, { waitUntil: "domcontentloaded", timeout: 45000 });
    await acaso(3000, 4500);
    if (/\/challenge\/|\/accounts\/suspended/.test(page.url())) throw new Error("o Instagram pediu verificação da conta");
    if (comLogin) {
      const r = await api(page, `/api/v1/media/${idDoCodigo(codigo)}/info/`);
      if (r.json?.items?.[0]) return { post: deFeed(r.json.items[0]), aviso: null };
    }
    for (const t of await page.evaluate(() =>
      [...document.querySelectorAll('script[type="application/json"]')].map((s) => s.textContent))) {
      try { varrer(JSON.parse(t), null, daPagina, () => {}); } catch {}
    }
    if (daPagina.has(codigo)) return { post: deFeed(daPagina.get(codigo)), aviso: null };
    const og = await page.evaluate(() => Object.fromEntries(
      [...document.querySelectorAll('meta[property^="og:"]')].map((m) => [m.getAttribute("property"), m.content])));
    if (!og["og:image"]) throw new Error("o post não abriu (privado, apagado ou pediu login)");
    return {
      post: { codigo, data: null, tipo: og["og:video"] ? "reel" : "post", fixado: false, curtidas: null, comentarios: null,
              plays: null, duracao: null, largura: null, altura: null, legenda: og["og:description"] || "",
              imagens: [og["og:image"]], usuario: null, videos: og["og:video"] ? [og["og:video"]] : [] },
      aviso: comLogin ? "só a capa e a descrição (a API não respondeu)" : "sem sessão: só a capa e a descrição",
    };
  } finally {
    page.off("response", ouvir);
  }
}

if (a.modo === "entrar") {
  mkdirSync(a.sessao, { recursive: true });
  const ctx = await abrir(false);
  const page = ctx.pages()[0] || (await ctx.newPage());
  await page.setViewportSize({ width: 1100, height: 900 });
  await page.goto("https://www.instagram.com/accounts/login/", { waitUntil: "domcontentloaded" });
  let ok = false;
  for (let i = 0; i < 300 && !ok; i++) {
    await espera(2000);
    ok = await logado(ctx).catch(() => false);
  }
  if (ok) await espera(4000); // deixa o Instagram terminar de gravar a sessão
  await ctx.close();
  console.log(ok ? "sessão ok" : "tempo esgotado (10 min) sem entrar na conta");
  process.exit(ok ? 0 : 2);
}

const ctx = await abrir(!a.janela);
try {
  const comLogin = await logado(ctx);
  if (a.modo === "checar") {
    console.log(comLogin ? "com sessão" : "sem sessão");
  } else if (a.modo === "post") {
    const page = ctx.pages()[0] || (await ctx.newPage());
    let saida;
    try {
      saida = await coletarPost(page, a.codigo, comLogin);
    } catch (e) {
      saida = { post: null, aviso: null, erro: String(e.message || e).split("\n")[0] };
    }
    writeFileSync(a.saida, JSON.stringify(saida, null, 1));
    console.log(saida.erro ? `post ${a.codigo}: erro, ${saida.erro}` : `post ${a.codigo}: ${saida.post.tipo}`);
  } else {
    const page = ctx.pages()[0] || (await ctx.newPage());
    for (const [i, nome] of a.perfis.entries()) {
      if (i) await acaso(2500, 5000);
      mkdirSync(join(a.pasta, nome), { recursive: true });
      let saida;
      try {
        saida = await coletarPerfil(page, nome, comLogin);
      } catch (e) {
        saida = { perfil: null, posts: [], aviso: null, erro: String(e.message || e).split("\n")[0] };
      }
      writeFileSync(join(a.pasta, nome, "dados.json"), JSON.stringify(saida, null, 1));
      console.log(`@${nome}: ${saida.erro ? "erro, " + saida.erro : saida.posts.length + " posts"}${saida.aviso ? " (" + saida.aviso + ")" : ""}`);
      if (saida.erro && /verificação|limitou/.test(saida.erro)) break; // não insistir
    }
  }
} finally {
  await ctx.close();
}
