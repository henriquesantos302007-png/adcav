// Testa as regras, sem abrir o site. Correr: node --test testes/regras.test.mjs
import test from "node:test";
import assert from "node:assert/strict";
import { criarId, disponivelEm, filtrar, paisesDe, podeAparecer, precisaRever, problemas, selosDe, sugerir } from "../site/js/nucleo.js";
const dominios = ["loja.example"];
const agora = new Date("2027-01-10T12:00:00Z");
export const bom = {
  id: "maquina-teste", nome: { pt: "Máquina de teste" }, descricao: { pt: "Só existe nos testes." }, categoria: "casa",
  imagem: "/imagens/produtos/teste.webp", imagemAutorizada: true, imagemOrigem: "Teste", preco: 25, moeda: "EUR",
  mercados: ["PT"], vendedor: "Loja Teste", linkAfiliado: "https://loja.example/p", estadoLink: "aprovado", ultimaVerificacao: "2027-01-05", destaque: true,
};
test("produto completo aparece", () => { assert.deepEqual(problemas(bom, agora, dominios), []); assert.ok(podeAparecer(bom, agora, dominios)); });
const maus = {
  "link pendente": { estadoLink: "pendente" }, "link rejeitado": { estadoLink: "rejeitado" }, "link expirado": { estadoLink: "expirado" },
  "sem link": { linkAfiliado: "" }, "link http": { linkAfiliado: "http://loja.example" }, "link javascript": { linkAfiliado: "javascript:alert(1)" },
  "imagem não autorizada": { imagemAutorizada: false }, "sem origem da imagem": { imagemOrigem: " " }, "imagem de outro site": { imagem: "https://x.example/a.jpg" },
  "imagem fora da pasta": { imagem: "/imagens/../a.jpg" }, "preço zero": { preco: 0 }, "preço em texto": { preco: "25" }, "preço em falta": { preco: undefined },
  "sem moeda": { moeda: null }, "sem mercado": { mercados: [] }, "sem vendedor": { vendedor: "" }, "categoria errada": { categoria: "carros" },
  "data futura": { ultimaVerificacao: "2027-02-01" }, "data impossível": { ultimaVerificacao: "2026-02-31" }, "sem data": { ultimaVerificacao: "" },
  "exemplo": { exemplo: true },
};
for (const [nome, m] of Object.entries(maus)) test("fica escondido: " + nome, () => assert.ok(!podeAparecer({ ...bom, ...m }, agora, dominios)));
test("sem preço é permitido", () => assert.ok(podeAparecer({ ...bom, preco: null, moeda: null }, agora, dominios)));
test("aviso só depois de 30 dias", () => {
  assert.ok(!precisaRever({ ...bom, ultimaVerificacao: "2026-12-11" }, agora));
  assert.ok(precisaRever({ ...bom, ultimaVerificacao: "2026-12-10" }, agora));
});
test("pesquisa ignora acentos e maiúsculas", () => {
  for (const q of ["maquina", "MÁQUINA", "teste máqui", "loja", "casa"]) assert.equal(filtrar([bom], { q }).length, 1, q);
  assert.equal(filtrar([bom], { q: "bicicleta" }).length, 0);
});
test("limites das faixas de preço", () => {
  const n = (preco, faixa, extra) => filtrar([{ ...bom, preco, ...extra }], { faixa }).length;
  assert.equal(n(24.99, "ate-25"), 1); assert.equal(n(25, "ate-25"), 0); assert.equal(n(25, "25-50"), 1);
  assert.equal(n(50, "50-100"), 1); assert.equal(n(100, "mais-100"), 1);
  assert.equal(n(30, "25-50", { moeda: "GBP" }), 0); assert.equal(n(null, "ate-25", { moeda: null }), 0);
  assert.equal(n(25, "constructor"), 1);
});
test("identificador sem acentos", () => assert.equal(criarId("  Garrafa Térmica (1 L)! "), "garrafa-termica-1-l"));

/* ---------- Etiquetas ---------- */
const tipos = (m, quando = agora) => selosDe({ ...bom, ...m }, quando).map((s) => s.tipo);
const motivo = { pt: "Está na lista de mais vendidos da loja." };
test("sem justificação não há etiquetas", () => assert.deepEqual(tipos({}), []));
test("Novo dura 30 dias e sai sozinho", () => { assert.deepEqual(tipos({ adicionadoEm: "2026-12-11" }), ["novo"]); assert.deepEqual(tipos({ adicionadoEm: "2026-12-10" }), []); });
test("Popular dura 90 dias", () => {
  const popular = { motivo, fonte: "Loja Teste", data: "2026-10-12" };
  assert.ok(podeAparecer({ ...bom, popular }, agora, dominios)); assert.deepEqual(tipos({ popular }), ["popular"]);
  assert.deepEqual(tipos({ popular }, new Date("2027-01-11T12:00:00Z")), []);
});
test("Recomendado dura um ano", () => { const recomendado = { motivo, data: "2026-01-10" }; assert.deepEqual(tipos({ recomendado }), ["recomendado"]); assert.deepEqual(tipos({ recomendado }, new Date("2027-01-11T12:00:00Z")), []); });
for (const [nome, m] of Object.entries({
  "Popular só com um visto": { popular: true }, "Popular sem fonte": { popular: { motivo, data: "2027-01-01" } }, "Popular sem data": { popular: { motivo, fonte: "x" } }, "Popular com data futura": { popular: { motivo, fonte: "x", data: "2027-03-01" } },
  "motivo curto": { recomendado: { motivo: { pt: "é bom" }, data: "2027-01-01" } }, "campo a mais na etiqueta": { recomendado: { motivo, data: "2027-01-01", html: "x" } },
  "etiqueta de exemplo num produto real": { selosExemplo: ["popular"] }, "galeria com imagem externa": { galeria: ["https://x.example/a.jpg"] }, "galeria repetida": { galeria: [bom.imagem] },
  "galeria com SVG": { galeria: ["/imagens/produtos/a.svg"] }, "galeria com 6": { galeria: [1, 2, 3, 4, 5, 6].map((n) => `/imagens/produtos/${n}.webp`) }, "entrada no futuro": { adicionadoEm: "2027-05-01" }, "descrição da foto que não é texto": { imagemAlt: { pt: {} } },
})) test("recusado: " + nome, () => assert.ok(!podeAparecer({ ...bom, ...m }, agora, dominios)));

/* ---------- Filtros novos ---------- */
const lista = [
  { ...bom, id: "a", nome: { pt: "Garrafa térmica" }, preco: 30, mercados: ["EU"], adicionadoEm: "2027-01-01" },
  { ...bom, id: "b", nome: { pt: "Halteres" }, descricao: { pt: "Com garrafa oferecida" }, preco: 10, mercados: ["PT"], adicionadoEm: "2027-01-05" },
  { ...bom, id: "c", nome: { pt: "Caneca" }, preco: 5, moeda: "GBP", mercados: ["GB"] },
  { ...bom, id: "d", nome: { pt: "Abajur" }, preco: null, moeda: null, mercados: ["CH"] },
];
const ids = (f) => filtrar(lista, f, "pt", {}, agora).map((p) => p.id).join("");
test("país: União Europeia inclui os seus países, mas não o Reino Unido nem a Suíça", () => {
  assert.equal(ids({ pais: "ES" }), "a"); assert.equal(ids({ pais: "PT" }), "ab"); assert.equal(ids({ pais: "GB" }), "c"); assert.ok(!disponivelEm(lista[0], "CH"));
  assert.equal(paisesDe(lista).length, 29); assert.ok(!paisesDe(lista).includes("EU"));
});
test("ordenar: euros primeiro, sem preço no fim", () => { assert.equal(ids({ ordem: "preco-asc" }), "bacd"); assert.equal(ids({ ordem: "preco-desc" }), "abcd"); assert.equal(ids({ ordem: "recentes" }), "bacd"); assert.equal(ids({ ordem: "nome" }), "dcab"); });
test("pesquisa: nome antes da descrição, e plural", () => { assert.equal(ids({ q: "garrafas" }), "ab"); assert.equal(ids({ q: "haltere" }), "b"); });
test("filtro por etiqueta", () => { assert.equal(ids({ selo: "novo" }), "ab"); assert.equal(ids({ selo: "popular" }), ""); });
test("filtrar não altera a lista original", () => { filtrar(lista, { ordem: "nome" }); assert.equal(lista.map((p) => p.id).join(""), "abcd"); });
test("sugestão para erros de escrita", () => { assert.equal(sugerir(lista, "garafa"), "garrafa"); assert.equal(sugerir(lista, "canca"), "caneca"); assert.equal(sugerir(lista, "bicicleta"), ""); assert.equal(sugerir([], "garafa"), ""); });
