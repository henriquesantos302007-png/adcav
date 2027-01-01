// CÓPIA DE SEGURANÇA: cria um ZIP da última versão guardada, na pasta copias/ (que não vai para o GitHub).
// Nunca apaga nem substitui cópias antigas. Correr: node seguranca/copia.mjs
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
const base = new URL("..", import.meta.url).pathname;
const git = (...a) => execFileSync("git", ["-C", base, ...a], { encoding: "utf8" }).trim();
if (git("status", "--porcelain", "--", ".")) { console.log("Há alterações por guardar. Guarda-as primeiro (commit)."); process.exit(1); }
const versao = git("rev-parse", "--short", "HEAD");
const nome = `viralora-${new Date().toISOString().slice(0, 10)}-${versao}.zip`, zip = `${base}copias/${nome}`;
mkdirSync(base + "copias", { recursive: true });
if (existsSync(zip)) { console.log(`Esta versão já tem cópia: copias/${nome}`); process.exit(0); }
git("archive", "--format=zip", "--prefix=viralora/", "-o", zip, "HEAD");
const impressao = createHash("sha256").update(readFileSync(zip)).digest("hex");
writeFileSync(zip + ".sha256", `${impressao}  ${nome}\n`);
console.log(`Cópia criada: copias/${nome}\nImpressão digital: ${impressao}`);
