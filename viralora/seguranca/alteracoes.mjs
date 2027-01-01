// VIGIA: mostra o que mudou e destaca o que um atacante mudaria primeiro. Só lê.
// Correr: node seguranca/alteracoes.mjs          (o que ainda não foi guardado)
//         node seguranca/alteracoes.mjs HEAD~1   (desde a versão anterior)
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
const base = new URL("..", import.meta.url).pathname, desde = process.argv[2] ?? "HEAD";
if (!/^[\w~^./-]+$/.test(desde) || desde.startsWith("-")) { console.error("Versão inválida."); process.exit(2); }
const git = (...a) => execFileSync("git", ["-C", base, ...a], { encoding: "utf8", stdio: ["ignore", "pipe", "pipe"], maxBuffer: 1e8 });
git("rev-parse", "--verify", desde + "^{commit}");

const antes = (f) => { try { return JSON.parse(git("show", `${desde}:./${f}`)); } catch { return []; } };
const agora = (f) => (existsSync(base + f) ? JSON.parse(readFileSync(base + f, "utf8")) : []);
const atencao = [], normal = [];
const CRITICOS = /^(netlify\.toml|CLAUDE\.md|seguranca\/|testes\/|site\/js\/|site\/.*\.html$|site\/dados\/(vendedores|config)\.json)/;

const linhas = git("diff", "--name-status", "--no-renames", "--relative", desde, "--", ".").trim().split("\n").filter(Boolean).map((l) => l.split("\t"));
for (const f of git("ls-files", "--others", "--exclude-standard", "--", ".").trim().split("\n").filter(Boolean)) linhas.push(["A", f]);
for (const [tipo, f] of linhas) {
  const t = `${{ A: "novo", M: "alterado", D: "APAGADO" }[tipo] ?? tipo}: ${f}`;
  (tipo === "D" || CRITICOS.test(f) ? atencao : normal).push(t);
}

const P = "site/dados/produtos.json", V = "site/dados/vendedores.json";
const mapa = (l, k) => new Map(l.map((x) => [x[k], x]));
const pa = mapa(antes(P), "id"), pn = mapa(agora(P), "id");
for (const [id, p] of pn) {
  const a = pa.get(id);
  if (!a) { atencao.push(`produto novo: ${id} -> ${p.linkAfiliado}`); continue; }
  for (const c of ["linkAfiliado", "estadoLink", "vendedor", "preco", "moeda", "imagem", "galeria", "adicionadoEm", "popular", "recomendado"]) {
    const [x, y] = [a[c], p[c]].map((v) => JSON.stringify(v) ?? "nada");
    if (x !== y) atencao.push(`${id}: ${c} mudou de ${x} para ${y}`);
  }
}
for (const id of pa.keys()) if (!pn.has(id)) atencao.push(`produto removido: ${id}`);
const va = mapa(antes(V), "dominio"), vn = mapa(agora(V), "dominio");
for (const d of vn.keys()) if (!va.has(d)) atencao.push(`DOMÍNIO AUTORIZADO DE NOVO: ${d}`);
for (const d of va.keys()) if (!vn.has(d)) atencao.push(`domínio retirado: ${d}`);

console.log(`Comparação com ${desde}\n`);
console.log(atencao.length ? "CONFIRMA UM A UM:\n  " + atencao.join("\n  ") : "Nada sensível mudou.");
if (normal.length) console.log("\nOutras alterações:\n  " + normal.join("\n  "));
console.log("\nSe não reconheces alguma destas alterações, não publiques e pede ajuda.");
