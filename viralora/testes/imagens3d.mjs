// Fotografa os modelos 3D para as imagens de exemplo e de reserva. Correr: node testes/imagens3d.mjs
import { writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { iniciar } from "./servidor.mjs";
const { chromium } = createRequire(import.meta.url)("playwright");
const { url, parar } = await iniciar(), b = await chromium.launch(), p = await b.newPage();
p.on("console", (m) => console.log(m.text()));
await p.goto(url + "/404.html");
const giros = { candeeiro: 0, auscultadores: -0.55, garrafa: -0.4, kettlebell: -0.5, halteres: 0.5, carregador: -0.5, caneca: -0.45, mochila: -0.5, tapete: 0.3 };
const r = await p.evaluate(async (giros) => {
  const { criarMotor } = await import("/js/cena.js"), m = criarMotor(), o = {};
  for (const [n, g] of Object.entries(giros)) o[n] = m(n, g, 800, 800).toDataURL("image/webp", 0.88);
  return o;
}, giros);
for (const [n, d] of Object.entries(r)) { const f = Buffer.from(d.split(",")[1], "base64"); writeFileSync(new URL(`../site/imagens/exemplos/${n}.webp`, import.meta.url), f); console.log(n, Math.round(f.length / 1024) + " KB"); }
await b.close(); parar();
