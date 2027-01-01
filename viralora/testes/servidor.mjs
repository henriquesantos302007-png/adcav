// Servidor local só para testes. Usa os mesmos cabeçalhos de segurança do netlify.toml.
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { extname, join, normalize } from "node:path";
const site = new URL("../site/", import.meta.url).pathname;
const toml = await readFile(new URL("../netlify.toml", import.meta.url), "utf8");
const csp = toml.match(/Content-Security-Policy = "(.+)"/)[1];
const tipos = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".json": "application/json", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".webp": "image/webp", ".jpg": "image/jpeg", ".png": "image/png" };
export function iniciar(porta = 0) {
  const s = createServer(async (req, res) => {
    let c = normalize(decodeURIComponent(new URL(req.url, "http://x").pathname));
    if (c.endsWith("/")) c += "index.html";
    const h = { "Content-Security-Policy": csp };
    try {
      const d = await readFile(join(site, c));
      res.writeHead(200, { ...h, "Content-Type": tipos[extname(c)] ?? "text/plain" }).end(d);
    } catch {
      res.writeHead(404, { ...h, "Content-Type": tipos[".html"] }).end(await readFile(join(site, "404.html")));
    }
  });
  return new Promise((ok) => s.listen(porta, () => ok({ url: `http://localhost:${s.address().port}`, parar: () => s.close() })));
}
if (process.argv[1] === new URL(import.meta.url).pathname) console.log((await iniciar(8080)).url);
