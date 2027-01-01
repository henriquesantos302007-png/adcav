// Inspeção antes de publicar. Correr: node testes/verificar.mjs
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { dominioValido, dominiosAutorizados, emailValido, podeAparecer, problemas } from "../site/js/nucleo.js";
const site = new URL("../site", import.meta.url).pathname;
const ler = (c) => JSON.parse(readFileSync(site + c, "utf8"));
const erros = [], avisos = [];
const produtos = ler("/dados/produtos.json"), config = ler("/dados/config.json");
const soLoja = process.argv.includes("--so-loja"); // ignora o nome e o email, para pré-visualizações
const vendedores = ler("/dados/vendedores.json"), dominios = dominiosAutorizados(vendedores), agora = new Date();
for (const v of vendedores) {
  if (!dominioValido(v.dominio)) erros.push(`vendedores.json: domínio inválido "${v.dominio}"`);
  if (!v.nome || !v.autorizadoEm) erros.push(`vendedores.json: ${v.dominio} precisa de "nome" e "autorizadoEm"`);
}
if (new Set(dominios).size !== dominios.length) erros.push("vendedores.json: domínio repetido");
const ids = new Set();
for (const p of produtos) {
  if (ids.has(p.id)) erros.push(`${p.id}: identificador repetido`);
  ids.add(p.id);
  if (p.exemplo) erros.push(`${p.id}: exemplo dentro da lista real`);
  for (const e of problemas(p, agora, dominios)) erros.push(`${p.id}: ${e}`);
  for (const f of [p.imagem, ...(Array.isArray(p.galeria) ? p.galeria : [])]) if (f && !existsSync(site + f)) erros.push(`${p.id}: o ficheiro ${f} não existe`);
}
for (const p of ler("/dados/exemplos.json")) {
  if (!p.exemplo || p.linkAfiliado) erros.push(`${p.id}: exemplo mal assinalado ou com link`);
  if (!existsSync(site + p.imagem)) erros.push(`${p.id}: falta a imagem`);
}
const chaves = (o, pre = "") => Object.entries(o).flatMap(([k, v]) => typeof v === "object" ? chaves(v, pre + k + ".") : pre + k);
const pt = chaves(ler("/idiomas/pt.json"));
for (const f of readdirSync(site + "/idiomas")) {
  const faltam = pt.filter((k) => !chaves(ler("/idiomas/" + f)).includes(k));
  if (faltam.length) erros.push(`idiomas/${f}: faltam ${faltam.join(", ")}`);
}
if (!soLoja && !config.responsavel) erros.push("dados/config.json: falta o nome do responsável (política de privacidade)");
if (!soLoja && !emailValido(config.emailContacto)) erros.push("dados/config.json: falta o email de contacto");
if (!produtos.some((p) => podeAparecer(p, agora, dominios))) avisos.push("ainda não há nenhum produto visível");
for (const a of avisos) console.log("AVISO  " + a);
for (const e of erros) console.log("FALTA  " + e);
console.log(erros.length ? "\nAinda NÃO está pronto para publicar." : soLoja ? "\nLoja verificada." : "\nPronto para publicar, depois de autorizares.");
process.exitCode = erros.length ? 1 : 0;
