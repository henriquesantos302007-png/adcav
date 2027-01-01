// EMPACOTAR: junta a gestão e os dados atuais num só ficheiro, para o dono abrir no telemóvel.
// Fica em copias/, que não vai para o GitHub nem para o site. Correr: node gestao/empacotar.mjs
import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
const raiz = new URL("..", import.meta.url).pathname, ler = (f) => readFileSync(raiz + f, "utf8");
const hash = (t) => `'sha256-${createHash("sha256").update(t).digest("base64")}'`;

export function empacotar(produtos = JSON.parse(ler("site/dados/produtos.json")), vendedores = JSON.parse(ler("site/dados/vendedores.json"))) {
  const semImports = (t) => t.replace(/^import\s[\s\S]*?from\s+"[^"]+";[^\n]*\n/gm, "");
  const nucleo = ler("site/js/nucleo.js").replace(/^export /gm, "");
  // Cada parte fica no seu bloco, para os nomes não chocarem.
  const codigo = `${nucleo}\n{\n${semImports(ler("gestao/fotografia.js"))}\n}\n{\n${semImports(ler("gestao/gestao.js"))}\n}\n`;
  const css = ler("site/css/estilo.css").replace(/@font-face\s*{[^}]*}/g, "").replace(/url\([^)]*\)/g, "none") + ler("gestao/gestao.css");
  const dados = JSON.stringify({ produtos, vendedores }).replace(/</g, "\\u003c");
  // Este ficheiro não pode pedir nem enviar nada à internet, e só corre este código.
  const csp = `default-src 'none'; script-src ${hash(codigo)}; style-src ${hash(css)}; base-uri 'none'; form-action 'none'`;
  const partes = { CSP: csp, CSS: css, DADOS: dados, CODIGO: codigo, VERSAO: `Ficheiro criado a ${new Date().toLocaleDateString("pt-PT")}. Pede um novo depois de cada publicação.` };
  return ler("gestao/gestao.html").replace(/<!--([A-Z]+)-->/g, (tudo, n) => partes[n] ?? tudo);
}
if (process.argv[1] === new URL(import.meta.url).pathname) {
  mkdirSync(raiz + "copias", { recursive: true });
  writeFileSync(raiz + "copias/viralora-gestao.html", empacotar());
  console.log("Criado: copias/viralora-gestao.html");
}
