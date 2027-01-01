// Testes de segurança sem abrir o site. Correr: node --test testes/seguranca.test.mjs
import test from "node:test";
import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { appendFileSync, cpSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { dominioValido, dominiosAutorizados, emailValido, podeAparecer, problemaDoLink, problemas } from "../site/js/nucleo.js";
import { seguir } from "../seguranca/ligacoes.mjs";

const D = ["loja.example", "rede.example"], agora = new Date("2027-01-10T12:00:00Z");
const bom = { id: "x", nome: { pt: "Nome" }, descricao: { pt: "Texto" }, categoria: "casa", imagem: "/imagens/produtos/x.webp", imagemAutorizada: true, imagemOrigem: "Marca", preco: 1, moeda: "EUR", mercados: ["PT"], vendedor: "Loja", linkAfiliado: "https://loja.example/p", estadoLink: "aprovado", ultimaVerificacao: "2027-01-05", destaque: false };

for (const l of ["https://loja.example/p?ref=1&nome=caf%C3%A9", "https://rede.example/c?ued=https%3A%2F%2Floja.example%2Fp", "https://loja.example/100%25/x"])
  test("link aceite: " + l, () => assert.equal(problemaDoLink(l, D), ""));
for (const l of [
  "https://burla.example/", "https://loja.example.burla.example/", "https://burlaloja.example/", "https://sub.loja.example/",
  "http://loja.example/", "//loja.example/", "javascript:alert(1)", "data:text/html,x", " https://loja.example/", "https://loja.example/\n", "https://loja.example\\@burla.example/",
  "https://loja.example@burla.example/", "https://a:b@loja.example/", "https://loja.example:8443/", "https://192.168.1.1/", "https://2130706433/", "https://[::1]/", "https://localhost/",
  "https://xn--lja-sna.example/", "https://lоja.example/", "https://bit.ly/a",
  "https://rede.example/c?u=https://burla.example", "https://rede.example/c?u=https%3A%2F%2Fburla.example", "https://rede.example/c?u=https%253A%252F%252Fburla.example",
  "https://rede.example/c?u=//burla.example", "https://rede.example/c?u=https://loja.example@burla.example", "https://rede.example/c(https://burla.example)", "https://rede.example/c?u=https:burla.example", "https://rede.example/c?u=https:%0A//burla.example", "https://rede.example/c?u=ht%09tps://burla.example", "https://loja.example/" + "a".repeat(2100), null, {}, ["https://loja.example/"],
]) test("link recusado: " + String(JSON.stringify(l)).slice(0, 80), () => { assert.notEqual(problemaDoLink(l, D), ""); assert.ok(!podeAparecer({ ...bom, linkAfiliado: l }, agora, D)); });

test("sem lista de vendedores, nada aparece", () => { assert.ok(podeAparecer(bom, agora, D)); assert.ok(!podeAparecer(bom, agora)); assert.ok(!podeAparecer(bom, agora, [])); });
test("lista de vendedores estragada não autoriza ninguém", () => {
  for (const l of [null, {}, "loja.example", [null], [{ dominio: "*" }], [{ dominio: "*.example" }], [{ dominio: "bit.ly" }], [{ dominio: "example" }]]) assert.deepEqual(dominiosAutorizados(l), []);
  assert.ok(dominioValido("www.loja-boa.co.uk"));
});
const maus = { "campo desconhecido": { html: "<b>" }, "caracteres invisíveis": { nome: { pt: "Bom\u202eoãçnetnoc" } }, "nome enorme": { nome: { pt: "a".repeat(91) } }, "tradução que não é texto": { nome: { pt: "a", en: {} } },
  "id com caminho": { id: "../x" }, "imagem SVG": { imagem: "/imagens/produtos/x.svg" }, "imagem externa": { imagem: "//burla.example/x.png" }, "país fora da Europa": { mercados: ["US"] }, "vendedor que não é texto": { vendedor: ["Loja"] }, "preço absurdo": { preco: 1e9 }, "exemplo disfarçado": { exemplo: 0 } };
for (const [n, m] of Object.entries(maus)) test("ficha recusada: " + n, () => assert.ok(!podeAparecer({ ...bom, ...m }, agora, D)));
test("fichas que não são fichas", () => { for (const x of [null, 1, "x", [], undefined]) { assert.ok(problemas(x).length); assert.ok(!podeAparecer(x, agora, D)); } });
test("email sem truques", () => { assert.ok(emailValido("ola@viralora.example")); for (const e of ["a@b.pt?bcc=c@d.pt", "a@b.pt,c@d.pt", "a b@c.pt", "", null, "a@b.pt\nBcc:x@y.pt"]) assert.ok(!emailValido(e)); });

const resposta = (status, para) => ({ status, ok: status === 200, headers: new Headers(para ? { location: para } : {}) });
const rede = (mapa) => async (l) => mapa[l];
test("redirecionamento para domínio autorizado é aceite", async () => assert.ok((await seguir("https://rede.example/a", D, rede({ "https://rede.example/a": resposta(302, "https://loja.example/p"), "https://loja.example/p": resposta(200) }))).ok));
test("redirecionamento para outro site é recusado sem o visitar", async () => {
  const r = await seguir("https://rede.example/a", D, rede({ "https://rede.example/a": resposta(302, "https://burla.example/") })); assert.ok(!r.ok); assert.match(r.razao, /burla\.example/);
});
test("redirecionamento para http ou sem fim é recusado", async () => {
  assert.ok(!(await seguir("https://rede.example/a", D, rede({ "https://rede.example/a": resposta(302, "http://loja.example/") }))).ok);
  assert.ok(!(await seguir("https://rede.example/a", D, rede({ "https://rede.example/a": resposta(302, "/a") }))).ok);
});

// O inspetor é posto à prova em cópias infetadas de propósito.
const origem = new URL("..", import.meta.url).pathname;
function infetar(nome, f, esperado) {
  test("inspetor: " + nome, () => {
    const d = mkdtempSync(join(tmpdir(), "viralora-"));
    try {
      for (const p of ["site", "netlify.toml", "seguranca"]) cpSync(origem + p, join(d, p), { recursive: true });
      f(d);
      const r = spawnSync(process.execPath, [origem + "seguranca/inspecionar.mjs", d], { encoding: "utf8" });
      assert.equal(r.status, esperado ? 1 : 0, r.stdout); if (esperado) assert.match(r.stdout, esperado);
    } finally { rmSync(d, { recursive: true }); }
  });
}
const junta = (f, t) => (d) => appendFileSync(join(d, f), t);
const troca = (f, a, b) => (d) => { const t = readFileSync(join(d, f), "utf8"); assert.ok(t.includes(a)); writeFileSync(join(d, f), t.replace(a, b)); };
infetar("cópia limpa passa", () => {}, null);
infetar("token do GitHub", junta("seguranca/copia.mjs", "\n// gh" + "p_" + "a".repeat(36)), /token do GitHub/);
infetar("palavra-passe", junta("site/js/site.js", "\nconst pass" + "word = 'abc12345';"), /palavra-passe/);
infetar("ficheiro .env", junta(".env", "X=1"), /ter segredos/);
infetar("dependência nova", junta("package.json", "{}"), /dependência nova/);
infetar("innerHTML", junta("site/js/site.js", "\ndocument.body.innerHTML = location.hash;"), /HTML sem proteção/);
infetar("eval", junta("site/js/site.js", "\neval(location.hash);"), /como código/);
infetar("script externo", junta("site/index.html", '<script src="https://burla.example/x.js"></script>'), /não é um dos nossos/);
infetar("script na página", junta("site/index.html", "<script>alert(1)</script>"), /código escrito/);
infetar("atributo onerror", junta("site/sobre.html", "<img src=/x onerror=alert(1)>"), /atributo/);
infetar("link externo na página", junta("site/sobre.html", '<a href="https://burla.example">x</a>'), /endereço externo/);
infetar("SVG com código", junta("site/imagens/exemplos/caneca.svg", "<script>alert(1)</script>"), /script/);
infetar("rastreador", junta("site/css/estilo.css", "body{background:url(https://burla.example/x.gif)}"), /externo no CSS/);
infetar("CSP enfraquecida", troca("netlify.toml", "script-src 'self'", "script-src 'self' 'unsafe-inline'"), /CSP/);
infetar("cabeçalho retirado", troca("netlify.toml", 'X-Frame-Options = "DENY"', ""), /X-Frame-Options/);
infetar("programa disfarçado de foto", junta("site/imagens/produtos/foto.jpg", "MZ programa"), /não corresponde/);
infetar("foto com localização", (d) => writeFileSync(join(d, "site/imagens/produtos/foto.jpg"), Buffer.concat([Buffer.from([0xff, 0xd8, 0xff, 0xe1]), Buffer.from("Exif\0\0GPS")])), /localização/);
infetar("tipo de letra trocado", junta("site/fontes/archivo-latin.woff2", "x"), /tipo de letra/);
