// Usa o site num Chrome a sério. Correr: node testes/navegador.mjs [pasta para capturas]
import { createRequire } from "node:module";
import assert from "node:assert/strict";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { empacotar } from "../gestao/empacotar.mjs";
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
  p.setDefaultTimeout(6000);
  const ponto = Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==", "base64");
  await p.route("**/imagens/produtos/teste.png", (r) => r.fulfill({ body: ponto, contentType: "image/png" }));
  p.on("pageerror", (e) => erros.push(e.message));
  p.on("console", (m) => m.type() === "error" && !/status of 404/.test(m.text()) && erros.push(m.text()));
  p.on("request", (r) => !r.url().startsWith(url) && !/^(blob|file):/.test(r.url()) && fora.push(r.url()));
  try {
    await f(p, ctx);
    assert.deepEqual(erros.filter((e) => !errosEsperados.test(e)), [], "erros na página"); if (!podeTentarSair) assert.deepEqual(fora, [], "pedidos a outros sites");
    assert.equal((await ctx.cookies()).length, 0, "cookies");
    console.log("ok     " + nome);
  } catch (e) { falhas++; console.log("FALHOU " + nome + "\n       " + e.message.split("\n").slice(0, 6).join("\n       ")); }
  await ctx.close();
}
const abrir = (p, c) => p.goto(url + c, { waitUntil: "networkidle" });
const pasta = mkdtempSync(join(tmpdir(), "viralora-")); let nFicheiro = 0;
// A gestão é um ficheiro que o dono abre no telemóvel, fora do site.
const abrirGestao = async (p, lista = [], dominios = ["loja.example"]) => {
  const f = join(pasta, `gestao-${nFicheiro++}.html`); writeFileSync(f, empacotar(lista, dominios.map((dominio) => ({ dominio })))); await p.goto("file://" + f);
};
const fecharFiltros = (p) => p.locator("#ver-resultados").click();
const filtros = (p) => p.locator("#mais-filtros summary").click();
const hoje = new Date().toISOString().slice(0, 10);
const bom = { id: "produto-teste", nome: { pt: "Produto <b>teste</b>" }, descricao: { pt: "Só existe nos testes." }, categoria: "casa", imagem: "/imagens/produtos/teste.png", imagemAutorizada: true, imagemOrigem: "Teste", preco: 19.9, moeda: "EUR", mercados: ["PT", "ES"], vendedor: "Loja Teste", linkAfiliado: "https://loja.example/p?ref=1", estadoLink: "aprovado", ultimaVerificacao: hoje, destaque: true };
const comProdutos = async (p, lista, dominios = ["loja.example"]) => {
  await p.route("**/dados/vendedores.json", (r) => r.fulfill({ json: dominios.map((dominio) => ({ dominio })) }));
  await p.route("**/dados/produtos.json", (r) => r.fulfill({ json: lista }));
};
const paginas = ["/", "/catalogo.html", "/produto.html?p=exemplo-garrafa", "/sobre.html", "/contacto.html", "/privacidade.html", "/transparencia.html", "/perfil.html", "/nao-existe"];

teste("sem produtos reais, o público não vê exemplos", async (p) => {
  for (const c of ["/", "/catalogo.html"]) { await comProdutos(p, []); await abrir(p, c); assert.equal(await p.locator(".cartao").count(), 0); await p.getByText("Ainda não há produtos publicados").waitFor(); }
  await abrir(p, "/produto.html?p=exemplo-garrafa"); await p.getByText("Este produto não está no catálogo").waitFor();
});
teste("menu do telemóvel leva a todas as páginas", async (p) => {
  await abrir(p, "/?demo=1");
  for (const [n, t] of [["Explorar", "Explorar"], ["Sobre", "Sobre a VIRALORA"], ["Contacto", "Contacto"]]) {
    await p.getByRole("button", { name: "Menu" }).click(); await p.locator("#menu").getByRole("link", { name: n, exact: true }).click();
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
  await p.getByRole("button", { name: "Limpar filtros" }).click(); await p.getByText("8 produtos", { exact: true }).waitFor();
  await p.getByRole("button", { name: "Tecnologia" }).click(); await p.getByText("2 produtos", { exact: true }).waitFor();
  await filtros(p); await p.locator("#faixa").selectOption("25-50"); await p.getByText("1 produto", { exact: true }).waitFor(); await fecharFiltros(p);
  await p.locator(".cartao h3 a", { hasText: "Relógio minimalista" }).click(); await p.getByRole("heading", { level: 1, name: "Relógio" }).waitFor();
  await p.goBack(); await p.getByText("1 produto", { exact: true }).waitFor(); assert.equal(await p.locator("#faixa").inputValue(), "25-50");
  await p.locator("#q").fill("zzz"); await p.getByText("Nenhum produto corresponde").waitFor();
  await p.locator(".vazio button").click(); await p.getByText("8 produtos", { exact: true }).waitFor();
  await filtros(p); await p.locator("#faixa").selectOption("mais-100"); await p.getByText("0 produtos", { exact: true }).waitFor(); assert.ok(await p.locator("#nota-moeda").isVisible());
});
teste("categoria na página inicial abre o filtro certo", async (p) => {
  await abrir(p, "/?demo=1"); await p.locator(".categorias a").nth(3).click(); await p.getByText("2 produtos", { exact: true }).waitFor();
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
  assert.deepEqual(await p.locator(".paises-lista li").allInnerTexts(), ["PT Portugal", "ES Espanha"]); assert.match(await p.locator(".preco").innerText(), /19,90\s€/);
});
teste("aviso de preço antigo e produto sem preço", async (p) => {
  await comProdutos(p, [{ ...bom, preco: null, moeda: null, ultimaVerificacao: "2026-01-01" }]); await abrir(p, "/produto.html?p=produto-teste");
  await p.getByText("Preço no vendedor", { exact: true }).waitFor(); await p.getByText("há mais de 30 dias").waitFor();
});
teste("gestão: recusa incompleto, cria, descarrega e edita", async (p) => {
  await abrirGestao(p, [bom]); await p.getByRole("button", { name: "Criar ficha" }).click();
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
        m: [...document.querySelectorAll("button, .botao, select, .menu a, summary, .barra-fundo a, .categorias a")].filter((e) => e.checkVisibility() && e.getBoundingClientRect().height < 44).map((e) => e.textContent) }));
      assert.ok(r.s <= r.c, `${c} a ${width}px: ${r.s} > ${r.c}`); assert.deepEqual(r.m, [], `botões pequenos em ${c} a ${width}`);
    }
  }
});
/* ---------- Design e gestão ---------- */
const selosReais = { adicionadoEm: hoje, popular: { motivo: { pt: "Está na lista de mais vendidos da loja." }, fonte: "Loja Teste", data: hoje }, recomendado: { motivo: { pt: "Testámos durante duas semanas em casa." }, data: hoje } };
teste("início: populares e novidades só existem quando justificados", async (p) => {
  await comProdutos(p, [bom]); await abrir(p, "/"); assert.ok(!await p.locator("#populares").isVisible()); assert.ok(!await p.locator("#novidades").isVisible()); assert.equal(await p.locator(".selos").count(), 0); assert.ok(!await p.locator("#recomendados").isVisible());
  await comProdutos(p, [{ ...bom, ...selosReais }]); await abrir(p, "/"); assert.equal(await p.locator("#populares .cartao").count(), 1); assert.equal(await p.locator("#novidades .cartao").count(), 1); await p.locator("#recomendados").getByText("Testámos durante duas semanas em casa.").waitFor();
  await p.locator("#populares h3 a").click(); await p.getByText("Está na lista de mais vendidos da loja. Fonte: Loja Teste").waitFor(); await p.getByText("Testámos durante duas semanas em casa.").waitFor();
});
teste("barra do telemóvel: destino, página atual e zona do polegar", async (p) => {
  await abrir(p, "/?demo=1"); const barra = p.locator(".barra-fundo"); const c = await barra.boundingBox(); assert.ok(Math.abs(c.y + c.height - 844) < 2, "não está no fundo");
  await barra.getByRole("link", { name: "Novidades" }).click(); await p.getByText("4 produtos", { exact: true }).waitFor(); assert.match(p.url(), /selo=novo/); assert.equal(await barra.locator("[aria-current]").innerText(), "Novidades");
  await p.getByRole("button", { name: "Retirar filtro Novidades" }).click(); await p.getByText("8 produtos", { exact: true }).waitFor(); assert.equal(await barra.locator("[aria-current]").innerText(), "Explorar");
  await barra.getByRole("link", { name: "Perfil" }).click(); await p.getByText("Ainda não guardaste nada").waitFor(); await barra.getByRole("link", { name: "Explorar" }).click(); await p.getByText("8 produtos", { exact: true }).waitFor();
  await p.evaluate(() => scrollTo(0, 1e6)); await p.locator("#rodape a").last().click({ trial: true });
});
teste("filtros: país, ordem, endereço partilhável e sugestão", async (p) => {
  await abrir(p, "/catalogo.html?demo=1"); await filtros(p); await p.locator("#pais").selectOption("DE"); await p.getByText("4 produtos", { exact: true }).waitFor();
  await p.locator("#ordem").selectOption("preco-asc"); assert.match(await p.locator(".cartao h3").first().innerText(), /Caneca/); await p.getByText("Filtros e ordem (2)").waitFor(); await p.keyboard.press("Escape"); assert.equal(await p.locator("#mais-filtros").getAttribute("open"), null);
  await p.reload({ waitUntil: "networkidle" }); await p.getByText("4 produtos", { exact: true }).waitFor(); assert.equal(await p.locator("#ordem").inputValue(), "preco-asc");
  await p.locator("#q").fill("garafa"); await p.getByRole("button", { name: "Querias dizer" }).click(); await p.getByText("1 produto", { exact: true }).waitFor(); assert.equal(await p.locator("#q").inputValue(), "garrafa");
});
teste("fotografias: galeria com o dedo e fotografia em falta", async (p) => {
  await abrir(p, "/produto.html?p=exemplo-auscultadores&demo=1"); await p.getByText("Fotografia 1 de 3").waitFor();
  await p.locator(".galeria").evaluate((g) => g.scrollTo({ left: g.clientWidth * 2, behavior: "instant" })); await p.getByText("Fotografia 3 de 3").waitFor();
  await comProdutos(p, [{ ...bom, imagem: "/imagens/produtos/nao-existe.webp" }]); await abrir(p, "/produto.html?p=produto-teste"); assert.match(await p.locator(".ficha-foto img").getAttribute("src"), /sem-foto/);
});
teste("preço noutra moeda e vários países", async (p) => {
  await comProdutos(p, [{ ...bom, moeda: "GBP", mercados: ["GB", "IE", "PT", "ES", "FR"] }]); await abrir(p, "/catalogo.html");
  assert.match(await p.locator(".preco").innerText(), /libras/); await p.getByText("e mais 2").waitFor(); assert.match(await p.locator(".paises .so-leitor").innerText(), /Reino Unido, Irlanda, Portugal, Espanha, França/);
});
teste("gestão: esconder, confirmar, retirar e enviar tudo junto", async (p) => {
  await abrirGestao(p, [bom, { ...bom, id: "segundo", nome: { pt: "Segundo" }, ultimaVerificacao: "2026-01-01" }]);
  await p.getByText("Visíveis: 2. Escondidos: 0.").waitFor(); await p.locator("#rever").getByText("há mais de 30 dias").waitFor(); assert.ok(!await p.locator("#saida").isVisible());
  await p.getByRole("button", { name: "Confirmei hoje: Segundo" }).click(); await p.getByText("Tens 1 alteração").waitFor();
  await p.getByRole("button", { name: "Retirar: Produto" }).click(); await p.getByText("Tens 2 alterações").waitFor();
  await p.getByRole("button", { name: "Esconder: Segundo" }).click(); await p.getByText("Visíveis: 0. Escondidos: 1.").waitFor();
  const t = await p.locator("#texto").inputValue(); assert.match(t, /Substitui[\s\S]*"segundo"[\s\S]*"expirado"[\s\S]*Retira: produto-teste/); assert.ok(t.includes(hoje)); assert.ok(!t.includes("Adiciona:"));
  await p.getByRole("button", { name: "Editar: Segundo" }).click(); assert.equal(await p.locator("#nome").inputValue(), "Segundo");
});
teste("gestão: etiqueta Popular sem prova é recusada", async (p) => {
  await abrirGestao(p, [bom]); await p.getByRole("button", { name: "Editar: Produto" }).click(); await p.locator("#popular").check(); await p.getByRole("button", { name: "Criar ficha" }).click();
  await p.getByText("Indica a fonte que prova a etiqueta Popular").waitFor(); await p.locator("#popular-motivo").fill(selosReais.popular.motivo.pt); await p.locator("#popular-fonte").fill("Loja Teste"); await p.locator("#popular-data").fill(hoje);
  await p.getByRole("button", { name: "Criar ficha" }).click(); await p.getByText("Tens 1 alteração").waitFor(); assert.match(await p.locator("#texto").inputValue(), /"fonte": "Loja Teste"/);
});
teste("fotografia: fica quadrada, leve e sem localização", async (p) => {
  const { readFile } = await import("node:fs/promises"); await abrirGestao(p);
  const jpg = await p.screenshot({ type: "jpeg" }), exif = Buffer.from("Exif\0\0GPS 38.7223 -9.1393"), cab = Buffer.from([0xff, 0xe1, 0, exif.length + 2]);
  const comGps = Buffer.concat([jpg.subarray(0, 2), cab, exif, jpg.subarray(2)]); assert.ok(comGps.includes("38.7223"));
  await p.locator("#ficheiro").setInputFiles({ name: "Foto de Casa.jpg", mimeType: "image/jpeg", buffer: comGps }); await p.locator("#amostra").waitFor();
  const [d] = await Promise.all([p.waitForEvent("download"), p.getByRole("button", { name: "Guardar fotografia" }).click()]); const b = await readFile(await d.path());
  assert.equal(d.suggestedFilename(), "foto-de-casa.webp"); assert.equal(b.toString("latin1", 8, 12), "WEBP"); assert.ok(!b.includes("38.7223") && !b.includes("Exif") && !b.includes("EXIF")); assert.ok(b.length < 600e3);
  assert.equal(await p.locator("#amostra").evaluate((c) => c.width / c.height), 1); assert.equal(await p.locator("#imagem").inputValue(), "foto-de-casa.webp");
  await p.locator("#ficheiro").setInputFiles({ name: "x.svg", mimeType: "image/svg+xml", buffer: Buffer.from("<svg/>") }); await p.getByText("Escolhe uma fotografia").waitFor(); assert.ok(await p.locator("#guardar-foto").isDisabled());
});

/* ---------- 3D ---------- */
const retrato = (p, i = 0) => p.locator(".objeto canvas").nth(i).evaluate((c) => { const d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; let n = 0, s = 0; for (let k = 0; k < d.length; k += 4) { if (d[k + 3] > 200) n++; s = (s * 31 + d[k] + d[k + 2]) % 1e9; } return { cheio: n / (d.length / 4), s }; });
const ver3d = async (p) => { await p.locator(".esculturas").scrollIntoViewIfNeeded(); await p.locator(".objeto.viva").nth(3).waitFor({ timeout: 15000 }); await p.waitForTimeout(2300); };
teste("3D: as quatro esculturas aparecem e rodam ao arrastar", async (p) => {
  await abrir(p, "/?demo=1"); await ver3d(p);
  for (let i = 0; i < 4; i++) assert.ok((await retrato(p, i)).cheio > 0.08, "objeto vazio " + i);
  const antes = (await retrato(p)).s, c = await p.locator(".objeto").first().boundingBox(), y = c.y + c.height / 2;
  await p.mouse.move(c.x + 50, y); await p.mouse.down(); await p.mouse.move(c.x + 140, y, { steps: 6 }); await p.mouse.up(); await p.waitForTimeout(300); assert.notEqual((await retrato(p)).s, antes, "não rodou");
});
teste("3D: parado quando nada mexe, para poupar bateria", async (p) => {
  await p.addInitScript(() => { window.quadros = 0; const r = requestAnimationFrame; window.requestAnimationFrame = (f) => { window.quadros++; return r(f); }; });
  await abrir(p, "/"); await ver3d(p); await p.waitForTimeout(1500); const a = await p.evaluate(() => window.quadros); await p.waitForTimeout(600); assert.equal(await p.evaluate(() => window.quadros), a);
});
teste("3D: sem suporte no telemóvel, ficam as imagens", async (p) => {
  await p.addInitScript(() => { const g = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (t, ...a) { return t === "webgl2" ? null : g.call(this, t, ...a); }; });
  await abrir(p, "/?demo=1"); await p.locator(".esculturas").scrollIntoViewIfNeeded(); await p.waitForTimeout(900); assert.equal(await p.locator(".viva").count(), 0);
  assert.ok(await p.locator(".objeto img").evaluateAll((l) => l.every((i) => i.naturalWidth > 0 && getComputedStyle(i).visibility === "visible")));
});
teste("3D: respeita quem prefere menos movimento", async (p) => {
  await p.emulateMedia({ reducedMotion: "reduce" }); await abrir(p, "/"); await ver3d(p); const a = (await retrato(p)).s; await p.evaluate(() => scrollBy(0, -60)); await p.waitForTimeout(400); assert.equal((await retrato(p)).s, a);
});

/* ---------- Guardados, sugestões e administração ---------- */
teste("guardar: fica no dispositivo, aparece no Perfil e apaga-se", async (p) => {
  await comProdutos(p, [bom, { ...bom, id: "outro", nome: { pt: "Outro" } }]); await abrir(p, "/catalogo.html");
  const b = p.getByRole("button", { name: "Guardar Outro" }); await b.click(); await p.getByRole("button", { name: "Retirar Outro dos guardados" }).waitFor(); assert.ok(p.url().includes("catalogo"), "guardar não pode abrir o produto");
  await abrir(p, "/perfil.html"); assert.deepEqual(await p.locator(".cartao h3").allInnerTexts(), ["Outro"]);
  assert.deepEqual(await p.evaluate(() => ({ ...localStorage })), { "viralora-guardados": '["outro"]' });
  await p.getByRole("button", { name: "Apagar tudo" }).click(); await p.getByText("Ainda não guardaste nada").waitFor(); assert.equal(await p.evaluate(() => localStorage.length), 0);
});
teste("guardar: dados estragados no dispositivo não avariam o site", async (p) => {
  await p.addInitScript(() => localStorage.setItem("viralora-guardados", '{"x":["<img src=x onerror=window.atacado=1>"]}')); await abrir(p, "/perfil.html"); await p.getByText("Ainda não guardaste nada").waitFor(); assert.equal(await p.evaluate(() => window.atacado), undefined);
});
teste("pesquisa: sugestões enquanto se escreve", async (p) => {
  await abrir(p, "/?demo=1"); await p.locator("#q").fill("cane"); await p.locator("#sugestoes").getByText("Caneca de cerâmica").waitFor(); await p.keyboard.press("Escape"); assert.ok(!await p.locator("#sugestoes").isVisible());
  await p.locator("#q").fill("xyzxyz"); await p.getByText("Nenhum produto com").waitFor(); await p.locator("#q").fill("caneca"); await p.locator("#sugestoes a").first().click(); await p.getByRole("heading", { level: 1, name: "Caneca de cerâmica" }).waitFor();
});
teste("filtros: a folha do telemóvel fecha ao tocar fora", async (p) => {
  await abrir(p, "/catalogo.html?demo=1"); await filtros(p); await p.getByRole("button", { name: "Ver 8 produtos" }).waitFor(); await p.waitForTimeout(400); await p.mouse.click(195, 60); assert.ok(!await p.locator("#ver-resultados").isVisible());
});
teste("administração: não existe no site público", async (p) => {
  for (const c of ["/adicionar.html", "/adicionar", "/gestao.html", "/gestao/gestao.html", "/js/adicionar.js", "/js/gestao.js", "/js/fotografia.js", "/../gestao/gestao.html", "/%2e%2e/gestao/gestao.html"]) assert.equal((await p.request.get(url + c)).status(), 404, c);
});

/* ---------- Ataques ---------- */
teste("ataque: código escrito nos campos do produto não corre", async (p) => {
  const mau = '<img src=x onerror="window.atacado=1"><script>window.atacado=1</script>';
  await comProdutos(p, [{ ...bom, nome: { pt: mau.slice(0, 48) }, descricao: { pt: mau }, vendedor: mau.slice(0, 48), imagemOrigem: mau, imagemAlt: { pt: mau }, adicionadoEm: hoje, popular: { motivo: { pt: mau }, fonte: mau, data: hoje }, recomendado: { motivo: { pt: mau }, data: hoje } }]);
  for (const c of ["/", "/catalogo.html", "/perfil.html", "/produto.html?p=produto-teste"]) {
    await abrir(p, c); assert.equal(await p.evaluate(() => window.atacado), undefined); assert.equal(await p.locator('main img[src="x"], main script').count(), 0);
  }
  assert.match(await p.locator("#produto").innerText(), /onerror/);
  await p.goto(url + "/"); await p.locator("#q").fill("img"); await p.locator("#sugestoes a").first().waitFor(); assert.equal(await p.evaluate(() => window.atacado), undefined);
  const pior = { ...bom, nome: { pt: "</script><script>window.atacado=1</script>" } }; await abrirGestao(p, [pior]); await p.getByText("Visíveis: 1").waitFor(); assert.equal(await p.evaluate(() => window.atacado), undefined);
});
teste("ataque: código no endereço da página não corre", async (p) => {
  const mau = encodeURIComponent('"><img src=x onerror=window.atacado=1>');
  for (const c of [`/catalogo.html?demo=1&q=${mau}&categoria=${mau}&preco=${mau}&pais=${mau}&selo=${mau}&ordem=${mau}`, `/produto.html?p=${mau}`, "/catalogo.html?demo=1&preco=__proto__", "/produto.html?p=__proto__"]) {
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
  await abrirGestao(p, [bom]); await p.locator("#existente").selectOption("produto-teste"); await p.locator("#link").fill("https://burla.example/");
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

// Corre 8 testes de cada vez, para ser mais rápido.
await Promise.all(Array.from({ length: 8 }, async () => { while (fila.length) await fila.shift()(); }));
if (capturas) for (const [w, h] of [[390, 844], [1280, 800]]) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2, reducedMotion: "reduce" }); const p = await ctx.newPage();
  for (const [n, c] of [["inicio", "/?demo=1"], ["catalogo", "/catalogo.html?demo=1"], ["produto", "/produto.html?p=exemplo-auscultadores&demo=1"], ["inicio-real", "/"], ["adicionar", "/adicionar.html"], ["contacto", "/contacto.html"]]) {
    await abrir(p, c); await p.evaluate(async () => { for (const i of document.images) { i.loading = "eager"; await i.decode().catch(() => {}); } });
    await p.screenshot({ path: `${capturas}/${n}-${w}.png`, fullPage: true });
  }
}
await b.close(); parar();
console.log(`\n${total - falhas} de ${total} testes passaram`); process.exitCode = falhas ? 1 : 0;
