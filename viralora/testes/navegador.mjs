// Usa o site num Chrome a sério. Correr: node testes/navegador.mjs [pasta para capturas]
import { createRequire } from "node:module";
import assert from "node:assert/strict";
import { iniciar } from "./servidor.mjs";
const { chromium } = createRequire(import.meta.url)("playwright");
const capturas = process.argv[2];
const { url, parar } = await iniciar();
const b = await chromium.launch();
let falhas = 0, total = 0;
const fila = [];
const teste = (...a) => fila.push(() => correr(...a));
async function correr(nome, f, errosEsperados = /^$/, podeTentarSair = false) {
  total++;
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, locale: "pt-PT" });
  const p = await ctx.newPage(); const erros = [], fora = [];
  const ponto = Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==", "base64");
  await p.route("**/imagens/produtos/teste.png", (r) => r.fulfill({ body: ponto, contentType: "image/png" }));
  p.on("pageerror", (e) => erros.push(e.message));
  p.on("console", (m) => m.type() === "error" && !/status of 404/.test(m.text()) && erros.push(m.text()));
  p.on("request", (r) => !r.url().startsWith(url) && !r.url().startsWith("blob:") && fora.push(r.url()));
  try {
    await f(p, ctx);
    assert.deepEqual(erros.filter((e) => !errosEsperados.test(e)), [], "erros na página"); if (!podeTentarSair) assert.deepEqual(fora, [], "pedidos a outros sites");
    assert.equal((await ctx.cookies()).length, 0, "cookies");
    console.log("ok     " + nome);
  } catch (e) { falhas++; console.log("FALHOU " + nome + "\n       " + e.message.split("\n").slice(0, 6).join("\n       ")); }
  await ctx.close();
}
const abrir = (p, c) => p.goto(url + c, { waitUntil: "networkidle" });
const hoje = new Date().toISOString().slice(0, 10);
const bom = { id: "produto-teste", nome: { pt: "Produto <b>teste</b>" }, descricao: { pt: "Só existe nos testes." }, categoria: "casa", imagem: "/imagens/produtos/teste.png", imagemAutorizada: true, imagemOrigem: "Teste", preco: 19.9, moeda: "EUR", mercados: ["PT", "ES"], vendedor: "Loja Teste", linkAfiliado: "https://loja.example/p?ref=1", estadoLink: "aprovado", ultimaVerificacao: hoje, destaque: true };
const comProdutos = async (p, lista, dominios = ["loja.example"]) => {
  await p.route("**/dados/vendedores.json", (r) => r.fulfill({ json: dominios.map((dominio) => ({ dominio })) }));
  await p.route("**/dados/produtos.json", (r) => r.fulfill({ json: lista }));
};
const paginas = ["/", "/catalogo.html", "/produto.html?p=exemplo-garrafa", "/sobre.html", "/contacto.html", "/privacidade.html", "/transparencia.html", "/adicionar.html", "/nao-existe"];

teste("sem produtos reais, o público não vê exemplos", async (p) => {
  for (const c of ["/", "/catalogo.html"]) { await comProdutos(p, []); await abrir(p, c); assert.equal(await p.locator(".cartao").count(), 0); await p.getByText("Ainda não há produtos publicados").waitFor(); }
  await abrir(p, "/produto.html?p=exemplo-garrafa"); await p.getByText("Este produto não está no catálogo").waitFor();
});
teste("menu do telemóvel leva a todas as páginas", async (p) => {
  await abrir(p, "/?demo=1");
  for (const [n, t] of [["Catálogo", "Catálogo"], ["Sobre", "Sobre a VIRALORA"], ["Contacto", "Contacto"]]) {
    await p.getByRole("button", { name: "Menu" }).click(); await p.locator("#menu").getByRole("link", { name: n }).click();
    await p.getByRole("heading", { level: 1, name: t }).waitFor(); assert.match(p.url(), /demo=1/);
  }
  for (const n of ["Transparência de afiliados", "Política de privacidade"]) { await p.locator("#rodape").getByRole("link", { name: n }).click(); await p.getByRole("heading", { level: 1, name: n }).waitFor(); }
});
teste("todos os links internos existem", async (p) => {
  const vistos = new Set();
  for (const c of paginas.slice(0, -1)) { await abrir(p, c); for (const h of await p.locator('a[href^="/"]').evaluateAll((a) => a.map((x) => x.pathname))) vistos.add(h); }
  for (const h of vistos) assert.equal((await p.request.get(url + h)).status(), 200, h);
});
teste("pesquisa no início, filtros juntos, limpar e voltar", async (p) => {
  await abrir(p, "/?demo=1"); await p.locator("#q").fill("termica"); await p.getByRole("button", { name: "Pesquisar" }).click();
  await p.getByText("1 produto", { exact: true }).waitFor();
  await p.getByRole("button", { name: "Limpar filtros" }).click(); await p.getByText("8 produtos").waitFor();
  await p.getByRole("button", { name: "Tecnologia" }).click(); await p.getByText("2 produtos").waitFor();
  await p.locator("#faixa").selectOption("25-50"); await p.getByText("1 produto", { exact: true }).waitFor();
  await p.getByRole("link", { name: "Carregador de três portas" }).click(); await p.getByRole("heading", { level: 1, name: "Carregador" }).waitFor();
  await p.goBack(); await p.getByText("1 produto", { exact: true }).waitFor(); assert.equal(await p.locator("#faixa").inputValue(), "25-50");
  await p.locator("#q").fill("zzz"); await p.getByText("Nenhum produto corresponde").waitFor();
  await p.locator(".vazio button").click(); await p.getByText("8 produtos").waitFor();
  await p.locator("#faixa").selectOption("mais-100"); await p.getByText("0 produtos").waitFor(); assert.ok(await p.locator("#nota-moeda").isVisible());
});
teste("categoria na página inicial abre o filtro certo", async (p) => {
  await abrir(p, "/?demo=1"); await p.locator(".corredores a").nth(3).click(); await p.getByText("2 produtos").waitFor();
  assert.equal(await p.getByRole("button", { name: "Fitness" }).getAttribute("aria-pressed"), "true");
});
teste("exemplos: assinalados e sem link de compra", async (p) => {
  await abrir(p, "/catalogo.html?demo=1"); assert.equal(await p.locator(".cartao .selo").count(), 8); assert.equal(await p.locator('a[target="_blank"]').count(), 0);
  await p.getByText("estes produtos não existem").waitFor();
});
teste("produto real: botão, identificação e só os aprovados", async (p) => {
  await comProdutos(p, [bom, { ...bom, id: "b", estadoLink: "pendente" }, { ...bom, id: "c", imagemAutorizada: false }, { ...bom, id: "d", exemplo: true }]);
  await abrir(p, "/catalogo.html"); assert.equal(await p.locator(".cartao").count(), 1);
  assert.equal(await p.locator("h3 b").count(), 0, "o HTML escrito num nome não pode ser executado");
  await p.getByText("Link comercial", { exact: true }).waitFor();
  await p.locator("h3 a").click(); const a = p.locator("a.botao");
  assert.equal(await a.getAttribute("href"), bom.linkAfiliado); assert.match(await a.getAttribute("rel"), /sponsored/); assert.equal(await a.getAttribute("target"), "_blank");
  await p.getByText("Portugal, Espanha").waitFor(); assert.match(await p.locator(".preco").innerText(), /19,90\s€/);
});
teste("aviso de preço antigo e produto sem preço", async (p) => {
  await comProdutos(p, [{ ...bom, preco: null, moeda: null, ultimaVerificacao: "2026-01-01" }]); await abrir(p, "/produto.html?p=produto-teste");
  await p.getByText("Preço no vendedor", { exact: true }).waitFor(); await p.getByText("há mais de 30 dias").waitFor();
});
teste("adicionar: recusa incompleto, cria, descarrega e edita", async (p) => {
  await comProdutos(p, [bom]); await abrir(p, "/adicionar.html"); await p.getByRole("button", { name: "Criar ficha" }).click();
  await p.getByText("Falta o nome.", { exact: true }).waitFor(); assert.ok(!await p.locator("#saida").isVisible());
  const v = { nome: "Lâmpada Nova", descricao: "Texto meu", imagem: "lampada.webp", origem: "Marca", preco: "29,90", mercados: "pt, es", vendedor: "Loja", link: "https://loja.example/x", data: hoje };
  for (const [k, x] of Object.entries(v)) await p.locator("#" + k).fill(x);
  await p.locator("#categoria").selectOption("casa"); await p.locator("#autorizada").check(); await p.locator("#estado").selectOption("aprovado");
  await p.getByRole("button", { name: "Criar ficha" }).click(); await p.getByText("vai aparecer no site").waitFor();
  const [d] = await Promise.all([p.waitForEvent("download"), p.getByRole("button", { name: "Descarregar" }).click()]);
  assert.equal(d.suggestedFilename(), "produtos.json");
  const { readFile } = await import("node:fs/promises"); const l = JSON.parse(await readFile(await d.path(), "utf8"));
  assert.equal(l.length, 2); assert.equal(l[1].id, "lampada-nova"); assert.equal(l[1].preco, 29.9); assert.deepEqual(l[1].mercados, ["PT", "ES"]);
  await p.locator("#preco").fill("1.299,00"); await p.getByRole("button", { name: "Criar ficha" }).click(); await p.getByText("O preço tem de ser maior").waitFor();
  await p.locator("#existente").selectOption("produto-teste"); assert.equal(await p.locator("#preco").inputValue(), "19,9");
  await p.locator("#estado").selectOption("expirado"); await p.getByRole("button", { name: "Criar ficha" }).click(); await p.getByText("guardado mas escondido").waitFor();
});
teste("lista avariada mostra uma mensagem", async (p) => {
  await p.route("**/dados/produtos.json", (r) => r.fulfill({ body: "[{," })); await abrir(p, "/catalogo.html").catch(() => {});
  await p.getByText("Não foi possível carregar os produtos").waitFor();
}, /SyntaxError/);
for (const width of [320, 360, 390, 768, 1024, 1440]) teste(`responsivo: nada sai do ecrã com ${width}px`, async (p) => {
  {
    await p.setViewportSize({ width, height: 844 });
    for (const c of paginas) {
      await abrir(p, c + (c.includes("?") ? "&" : "?") + "demo=1");
      const r = await p.evaluate(() => ({ s: document.documentElement.scrollWidth, c: document.documentElement.clientWidth,
        m: [...document.querySelectorAll("button, .botao, select, .menu a")].filter((e) => e.checkVisibility() && e.getBoundingClientRect().height < 44).map((e) => e.textContent) }));
      assert.ok(r.s <= r.c, `${c} a ${width}px: ${r.s} > ${r.c}`); assert.deepEqual(r.m, [], `botões pequenos em ${c} a ${width}`);
    }
  }
});
/* ---------- Ataques ---------- */
teste("ataque: código escrito nos campos do produto não corre", async (p) => {
  const mau = '<img src=x onerror="window.atacado=1"><script>window.atacado=1</script>';
  await comProdutos(p, [{ ...bom, nome: { pt: mau.slice(0, 48) }, descricao: { pt: mau }, vendedor: mau.slice(0, 48), imagemOrigem: mau }]);
  for (const c of ["/", "/catalogo.html", "/produto.html?p=produto-teste"]) {
    await abrir(p, c); assert.equal(await p.evaluate(() => window.atacado), undefined); assert.equal(await p.locator('main img[src="x"], main script').count(), 0);
  }
  assert.match(await p.locator("#produto").innerText(), /onerror/);
});
teste("ataque: código no endereço da página não corre", async (p) => {
  const mau = encodeURIComponent('"><img src=x onerror=window.atacado=1>');
  for (const c of [`/catalogo.html?demo=1&q=${mau}&categoria=${mau}&preco=${mau}`, `/produto.html?p=${mau}`, "/catalogo.html?demo=1&preco=__proto__", "/produto.html?p=__proto__"]) {
    await abrir(p, c); assert.equal(await p.evaluate(() => window.atacado), undefined); assert.equal(await p.locator('img[src="x"]').count(), 0);
  }
});
teste("ataque: endereço manipulado não desvia o visitante", async (p) => {
  for (const c of ["//burla.example/?demo=1", "//burla.example//?demo=1", "/%5C/burla.example/?demo=1"]) {
    await abrir(p, c); const fora = await p.locator("a").evaluateAll((l) => l.map((a) => a.origin).filter((o) => o !== location.origin)); assert.deepEqual(fora, [], c);
  }
});
teste("ataque: o navegador bloqueia scripts não autorizados", async (p) => {
  await abrir(p, "/");
  const r = await p.evaluate(async () => {
    const regras = []; document.addEventListener("securitypolicyviolation", (e) => regras.push(e.effectiveDirective));
    const junta = (tag, o) => { const n = document.createElement(tag); Object.assign(n, o); document.body.append(n); };
    const tenta = (f) => { try { f(); return "passou"; } catch { return "bloqueado"; } };
    const html = tenta(() => { document.body.innerHTML = "<b>x</b>"; }), script = tenta(() => { const s = document.createElement("script"); s.textContent = "window.atacado=1"; document.body.append(s); if (!window.atacado) throw 0; });
    const atributo = tenta(() => { const n = document.createElement("a"); n.setAttribute("onclick", "window.atacado=1"); document.body.append(n); n.click(); if (!window.atacado) throw 0; });
    junta("img", { src: "https://burla.example/rastreador.gif" }); junta("iframe", { src: "https://burla.example/" }); junta("link", { rel: "stylesheet", href: "https://burla.example/x.css" });
    const envio = await fetch("https://burla.example/roubo").then(() => "passou", () => "bloqueado");
    await new Promise((ok) => setTimeout(ok, 300));
    return { html, script, atributo, envio, atacado: window.atacado ?? 0, regras: [...new Set(regras)] };
  });
  assert.deepEqual([r.html, r.script, r.atributo, r.envio, r.atacado], ["bloqueado", "bloqueado", "bloqueado", "bloqueado", 0]);
  for (const d of ["img-src", "frame-src", "style-src-elem", "connect-src"]) assert.ok(r.regras.includes(d), "não bloqueou " + d + ": " + r.regras);
}, /Content Security Policy|Trusted|trusted|Failed to fetch|violates/, true);
teste("ataque: o site não pode ser metido dentro de outro", async (p) => {
  await p.route("https://burla.example/", (r) => r.fulfill({ contentType: "text/html", body: `<iframe src="${url}/"></iframe>` }));
  await p.goto("https://burla.example/"); await p.waitForTimeout(500);
  for (const f of p.frames().slice(1)) assert.equal(await f.locator(".marca").count().catch(() => 0), 0);
}, /frame|X-Frame-Options|ancestors/i, true);
teste("ataque: domínio não autorizado, encurtador e destino escondido ficam fora", async (p) => {
  const l = ["https://burla.example/", "https://bit.ly/x", "https://loja.example/r?u=https%3A%2F%2Fburla.example", "javascript:alert(1)"].map((linkAfiliado, i) => ({ ...bom, id: "mau-" + i, linkAfiliado }));
  await comProdutos(p, [...l, bom], ["loja.example", "bit.ly"]); await abrir(p, "/catalogo.html"); assert.equal(await p.locator(".cartao").count(), 1);
  assert.deepEqual(await p.locator('a[target="_blank"]').evaluateAll((a) => a.map((x) => x.hostname)), ["loja.example"]);
  await comProdutos(p, [bom], []); await abrir(p, "/catalogo.html"); assert.equal(await p.locator(".cartao").count(), 0);
});
teste("ataque: o formulário recusa um vendedor fora da lista", async (p) => {
  await comProdutos(p, [bom]); await abrir(p, "/adicionar.html"); await p.locator("#existente").selectOption("produto-teste"); await p.locator("#link").fill("https://burla.example/");
  await p.getByRole("button", { name: "Criar ficha" }).click(); await p.getByText("burla.example não está na lista").waitFor(); assert.ok(!await p.locator("#saida").isVisible());
});
teste("ao abrir o vendedor, ele não controla a nossa página nem vê o endereço completo", async (p, ctx) => {
  let origem; await ctx.route("https://loja.example/**", (r) => { origem = r.request().headers().referer; return r.fulfill({ contentType: "text/html", body: "loja" }); });
  await comProdutos(p, [bom]); await abrir(p, "/catalogo.html?q=produto");
  const [nova] = await Promise.all([ctx.waitForEvent("page"), p.locator("a.botao").click()]); await nova.waitForLoadState();
  assert.equal(await nova.evaluate(() => window.opener), null); assert.ok(!origem?.includes("catalogo"), origem);
});
teste("cabeçalhos de segurança em todas as páginas, incluindo erros", async (p) => {
  for (const c of [...paginas, "/js/site.js", "/dados/produtos.json"]) { const h = (await p.request.get(url + c)).headers();
    for (const n of ["content-security-policy", "strict-transport-security", "x-frame-options", "x-content-type-options", "referrer-policy", "permissions-policy", "cross-origin-opener-policy", "cross-origin-resource-policy"]) assert.ok(h[n], `${c}: falta ${n}`); }
});

// Corre 4 testes de cada vez, para ser mais rápido.
await Promise.all(Array.from({ length: 4 }, async () => { while (fila.length) await fila.shift()(); }));
if (capturas) for (const [w, h] of [[390, 844], [1280, 800]]) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2, reducedMotion: "reduce" }); const p = await ctx.newPage();
  for (const [n, c] of [["inicio", "/?demo=1"], ["catalogo", "/catalogo.html?demo=1"], ["produto", "/produto.html?p=exemplo-auscultadores&demo=1"], ["inicio-real", "/"], ["adicionar", "/adicionar.html"], ["contacto", "/contacto.html"]]) {
    await abrir(p, c); await p.evaluate(async () => { for (const i of document.images) { i.loading = "eager"; await i.decode().catch(() => {}); } });
    await p.screenshot({ path: `${capturas}/${n}-${w}.png`, fullPage: true });
  }
}
await b.close(); parar();
console.log(`\n${total - falhas} de ${total} testes passaram`); process.exitCode = falhas ? 1 : 0;
