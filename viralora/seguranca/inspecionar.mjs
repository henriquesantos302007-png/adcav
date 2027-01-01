// INSPETOR: lê os ficheiros da VIRALORA e trava a publicação se encontrar algo perigoso.
// Só lê, nunca altera. Correr: node seguranca/inspecionar.mjs [outra pasta]
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { lstatSync, readFileSync, readdirSync } from "node:fs";
import { extname, join, relative, resolve } from "node:path";

const base = resolve(process.argv[2] ?? new URL("..", import.meta.url).pathname);
const erros = [];
const falha = (f, m) => erros.push(`${f}: ${m}`);

// Segredos conhecidos. O texto encontrado nunca é mostrado, só o nome do ficheiro.
const SEGREDOS = {
  "chave privada": /-----BEGIN [A-Z ]*PRIVATE KEY/,
  "chave da Amazon": /\b(AKIA|ASIA)[0-9A-Z]{16}\b/,
  "token do GitHub": /\b(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,})/,
  "token do Netlify": /\bnfp_[A-Za-z0-9]{30,}/,
  "chave da Google": /\bAIza[\w-]{35}/,
  "chave de API": /\b(sk|rk|pk)[-_](live|test|ant|proj)[-_][\w-]{16,}|\bsk[-_][A-Za-z0-9]{32,}/,
  "token do Slack": /\bxox[abprs]-[\w-]{10,}/,
  "token JWT": /\beyJ[\w-]{10,}\.eyJ[\w-]{10,}\.[\w-]{10,}/,
  "palavra-passe ou token": /["']?\b(password|passwd|palavra[-_]?passe|senha|secret|api[-_]?key|access[-_]?token|client[-_]?secret)\b["']?\s*[:=]\s*["'][^"'\s]{6,}["']/i,
};
const PERIGOS = {
  "escreve HTML sem proteção": /\.(innerHTML|outerHTML|srcdoc)\b|insertAdjacentHTML|document\.write|createContextualFragment|DOMParser|setHTMLUnsafe/,
  "executa texto como código": /\beval\s*\(|new\s+Function\b|set(Timeout|Interval)\s*\(\s*["'`]|javascript:/i,
  "guarda dados no dispositivo": /\b(localStorage|sessionStorage|indexedDB)\b|document\.cookie/,
  "envia dados para fora": /sendBeacon|XMLHttpRequest|WebSocket|EventSource|RTCPeerConnection/,
  "carrega código de outro site": /\bimport\s*\(?\s*["'](https?:)?\/\//,
};
const TIPOS = new Set([".html", ".css", ".js", ".json", ".svg", ".woff2", ".jpg", ".jpeg", ".png", ".webp", ".avif", ".txt"]);
const TEXTO = new Set([".html", ".css", ".js", ".mjs", ".json", ".svg", ".txt", ".md", ".toml", ""]);
const FONTES = { "gestao/fontes/red-hat-display-latin-wght-normal.woff2": "0ef24458a038c16ba4d84f7e786507011b34947562645657d668e9e3c5ccafe6", "gestao/fontes/red-hat-text-latin-wght-normal.woff2": "8accd101eacd4e85428430a5337046c90df360ab3cf6f7912d6c5dd28af745e1", "arquivo/archivo-latin.woff2": "39e5ac09cbca157a9ae3551dcb5423fdc78967238dd0caff002ea7a32f32ad82", "site/fontes/instrument-sans-latin.woff2": "b9cbb9d1f8cd2a9e55ce9e6972a0841102f9a748b9954410583501402cb3758c" };
const ASSINATURA = {
  ".jpg": (b) => b[0] === 0xff && b[1] === 0xd8, ".png": (b) => b.toString("latin1", 1, 4) === "PNG",
  ".webp": (b) => b.toString("latin1", 8, 12) === "WEBP", ".avif": (b) => /^ftypavi[fs]$/.test(b.toString("latin1", 4, 12)),
};
ASSINATURA[".jpeg"] = ASSINATURA[".jpg"];

function* listar(pasta) {
  for (const nome of readdirSync(pasta)) {
    const c = join(pasta, nome), s = lstatSync(c), rel = relative(base, c);
    if (s.isSymbolicLink()) { falha(rel, "atalho para outro ficheiro, não é permitido"); continue; }
    if (s.isDirectory()) {
      if (nome === "node_modules") falha(rel, "dependências instaladas: a VIRALORA não usa nenhuma");
      else if (nome === ".git" || rel === "copias") continue;
      else yield* listar(c);
    } else yield [c, rel, s.size];
  }
}

// O painel de gestão é privado: se alguém o puser no repositório público, a publicação para.
try {
  const publico = execFileSync("git", ["-C", base, "ls-files", "--", "gestao", "copias"], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim();
  if (publico) falha("gestao/", "o painel privado ou as cópias estão no repositório público");
} catch { /* pasta sem git: nada a verificar */ }

let n = 0;
for (const [c, rel, tamanho] of listar(base)) {
  n++;
  const ext = extname(c).toLowerCase(), noSite = rel.startsWith("site/"), codigo = noSite || /^gestao\/[^/]+\.js$/.test(rel), nome = rel.split("/").pop();
  const dados = readFileSync(c);
  if (/^\.env|\.(pem|key|p12|pfx|jks|keystore)$|^id_(rsa|ed25519)|credentials|^\.npmrc$|^\.netrc$/i.test(nome)) falha(rel, "ficheiro que costuma ter segredos");
  if (/^(package(-lock)?\.json|yarn\.lock|pnpm-lock\.yaml|requirements\.txt)$/.test(nome)) falha(rel, "dependência nova: analisa-a antes de a aceitar");
  if (noSite && nome !== ".gitkeep" && !TIPOS.has(ext)) falha(rel, `tipo de ficheiro ${ext || "desconhecido"} não permitido no site`);
  if (noSite && /(adicionar|gest[aã]o|admin|painel|backoffice)/i.test(rel)) falha(rel, "administração dentro do site público: tem de ficar em gestao/");
  if (tamanho > 3e6) falha(rel, "ficheiro com mais de 3 MB");

  if (TEXTO.has(ext)) {
    const t = dados.toString("utf8");
    for (const [q, r] of Object.entries(SEGREDOS)) if (r.test(t)) falha(rel, `parece conter: ${q}`);
    if (ext === ".js" && codigo) for (const [q, r] of Object.entries(PERIGOS)) {
      // Guardar no dispositivo só é permitido num ficheiro, e só os produtos que o visitante escolheu.
      if (q === "guarda dados no dispositivo" && (rel === "gestao/armazem.js" || rel === "site/js/guardados.js") && !(rel.startsWith("site/") ? /sessionStorage|indexedDB|cookie/ : /sessionStorage|cookie/).test(t)) continue;
      if (r.test(t)) falha(rel, q);
    }
    if (!noSite) continue;
    if (/[\u202a-\u202e\u2066-\u2069\u200b]/.test(t)) falha(rel, "caracteres invisíveis");
    if (ext === ".html" || ext === ".svg") {
      for (const [tag] of t.matchAll(/<script\b[^>]*>/gi)) if (!/\ssrc="\/js\/[a-z]+\.js"/.test(tag)) falha(rel, "script que não é um dos nossos ficheiros");
      if (/<script\b[^>]*>\s*[^<\s]/i.test(t)) falha(rel, "código escrito dentro da página");
      if (/\son\w+\s*=/i.test(t)) falha(rel, "código escondido num atributo (on...=)");
      if (/<(iframe|object|embed|base|foreignObject)\b|http-equiv=["']?refresh/i.test(t)) falha(rel, "elemento não permitido");
      if (/javascript:|data:text\/html/i.test(t)) falha(rel, "link que executa código");
      for (const [, v] of t.matchAll(/(?:href|src|action|srcset)\s*=\s*["']?([^"'\s>]+)/gi)) if (!/^(\/(?![\\/])|#)/.test(v)) falha(rel, "endereço externo na página");
    }
    if (ext === ".svg" && rel.includes("imagens/produtos")) falha(rel, "SVG não é permitido nos produtos");
    if (ext === ".css" && /@import|url\(\s*["']?(?!["']?\/(?:fontes|imagens)\/)|expression\(/i.test(t)) falha(rel, "recurso externo no CSS");
    if (ext === ".json") { try { JSON.parse(t); } catch { falha(rel, "JSON mal escrito"); } }
  } else if (ASSINATURA[ext]) {
    if (!ASSINATURA[ext](dados)) falha(rel, "o conteúdo não corresponde ao tipo de imagem");
    const b = dados.toString("latin1");
    if (b.includes("Exif\0\0") || b.includes("eXIf") || (ext === ".webp" && b.includes("EXIF"))) falha(rel, "a foto tem dados escondidos (pode incluir a localização GPS): limpa-a primeiro");
  } else if (ext === ".woff2" && createHash("sha256").update(dados).digest("hex") !== FONTES[rel]) falha(rel, "tipo de letra diferente do original");
}

// Os cabeçalhos de segurança não podem desaparecer nem ficar mais fracos.
const toml = readFileSync(join(base, "netlify.toml"), "utf8").replace(/^\s*#.*$/gm, "");
const csp = toml.match(/Content-Security-Policy = "([^"]+)"/)?.[1] ?? "";
for (const r of ["default-src 'none'", "script-src 'self';", "style-src 'self';", "connect-src 'self';", "img-src 'self';", "base-uri 'none'", "frame-ancestors 'none'", "require-trusted-types-for 'script'"])
  if (!csp.includes(r)) falha("netlify.toml", `falta na CSP: ${r}`);
if (/unsafe|\*|https?:|data:/.test(csp)) falha("netlify.toml", "a CSP foi enfraquecida");
for (const h of ["Strict-Transport-Security", "X-Frame-Options", "X-Content-Type-Options", "Referrer-Policy", "Permissions-Policy", "Cross-Origin-Opener-Policy"])
  if (!new RegExp(`^\\s+${h} = "`, "m").test(toml)) falha("netlify.toml", `falta o cabeçalho ${h}`);
if (/\[\[redirects\]\]|\[\[plugins\]\]/.test(toml)) falha("netlify.toml", "redirecionamento ou extensão por analisar");

for (const e of erros) console.log("PERIGO  " + e);
console.log(`\n${n} ficheiros inspecionados, ${erros.length} problemas.`);
process.exitCode = erros.length ? 1 : 0;
