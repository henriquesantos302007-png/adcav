// LINKS: segue o caminho de um link de afiliado e confirma que termina num domínio autorizado.
// Cada verificação conta como uma visita no programa de afiliados. Usa com moderação e confirma as regras do programa.
// Correr: node seguranca/ligacoes.mjs identificador-do-produto
import { readFileSync } from "node:fs";
import { dominiosAutorizados, problemaDoLink } from "../site/js/nucleo.js";

export async function seguir(link, dominios, pedir = fetch) {
  const caminho = [];
  for (let i = 0; i < 8; i++) {
    const p = problemaDoLink(link, dominios);
    caminho.push(new URL(link).hostname);
    if (p) return { ok: false, razao: p, caminho };
    let r;
    try { r = await pedir(link, { redirect: "manual", signal: AbortSignal.timeout(15000) }); }
    catch { return { ok: false, razao: "O site não respondeu. Confirma à mão.", caminho }; }
    await r.body?.cancel();
    const destino = r.headers.get("location");
    if (r.status >= 300 && r.status < 400 && destino) { link = new URL(destino, link).href; continue; }
    return r.ok ? { ok: true, razao: "Destino confirmado.", caminho } : { ok: false, razao: `O site respondeu com o código ${r.status}. Confirma à mão.`, caminho };
  }
  return { ok: false, razao: "Demasiados redirecionamentos.", caminho };
}

if (process.argv[1] === new URL(import.meta.url).pathname) {
  const ler = (f) => JSON.parse(readFileSync(new URL("../site/dados/" + f, import.meta.url), "utf8"));
  const p = ler("produtos.json").find((x) => x.id === process.argv[2]);
  if (!p) { console.log("Indica o identificador de um produto da lista."); process.exit(2); }
  const r = await seguir(p.linkAfiliado, dominiosAutorizados(ler("vendedores.json")));
  console.log(`${r.ok ? "CERTO" : "ATENÇÃO"}  ${p.id}: ${r.razao}\n  ${r.caminho.join(" > ")}`);
  process.exitCode = r.ok ? 0 : 1;
}
