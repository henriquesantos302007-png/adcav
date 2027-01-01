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
const teste = (nome, f, errosEsperados) => fila.push(() => correr(nome, f, errosEsperados));
async function correr(nome, f, errosEsperados = /^$/) {
  total++;
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, locale: "pt-PT" });
  const p = await ctx.newPage(); const erros = [], fora = [];
  p.on("pageerror", (e) => erros.push(e.message));
  p.on("console", (m) => m.type() === "error" && !/status of 404/.test(m.text()) && erros.push(m.text()));
  p.on("request", (r) => !r.url().startsWith(url) && !r.url().startsWith("blob:") && fora.push(r.url()));
  try {
    await f(p, ctx);
    assert.deepEqual(erros.filter((e) => !errosEsperados.test(e)), [], "erros na página"); assert.deepEqual(fora, [], "pedidos a outros sites");
    assert.equal((await ctx.cookies()).length, 0, "cookies");
    console.log("ok     " + nome);
  } catch (e) { falhas++; console.log("FALHOU " + nome + "\n       " + e.message.split("\n").slice(0, 6).join("\n       ")); }
  await ctx.close();
}
const abrir = (p, c) => p.goto(url + c, { waitUntil: "networkidle" });
const hoje = new Date().toISOString().slice(0, 10);
const bom = { id: "produto-teste", nome: { pt: "Produto <b>teste</b>" }, descricao: { pt: "Só existe nos testes." }, categoria: "casa", imagem: "/imagens/exemplos/caneca.svg", imagemAutorizada: true, imagemOrigem: "Teste", preco: 19.9, moeda: "EUR", mercados: ["PT", "ES"], vendedor: "Loja Teste", linkAfiliado: "https://loja.example/p?ref=1", estadoLink: "aprovado", ultimaVerificacao: hoje, destaque: true };
const comProdutos = (p, lista) => p.route("**/dados/produtos.json", (r) => r.fulfill({ json: lista }));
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
