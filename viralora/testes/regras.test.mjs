// Testa as regras, sem abrir o site. Correr: node --test testes/regras.test.mjs
import test from "node:test";
import assert from "node:assert/strict";
import { criarId, filtrar, podeAparecer, precisaRever, problemas } from "../site/js/nucleo.js";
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
