// NÚCLEO: as regras do catálogo. Não mexe no ecrã, só decide.
// É usado pelo site, pelo formulário de adicionar e pelos testes.

export const CATEGORIAS = ["tecnologia", "casa", "lifestyle", "fitness"];
export const ESTADOS = ["pendente", "aprovado", "rejeitado", "expirado"];
export const MOEDAS = ["EUR", "GBP", "CHF", "PLN", "SEK", "DKK", "NOK", "CZK", "HUF", "RON"];
export const DIAS_ATE_REVER = 30;

// Faixas de preço, em euros. "min" conta, "max" não conta.
export const FAIXAS = {
  "ate-25": { min: 0, max: 25 },
  "25-50": { min: 25, max: 50 },
  "50-100": { min: 50, max: 100 },
  "mais-100": { min: 100, max: Infinity },
};

const texto = (v) => typeof v === "string" && v.trim() !== "";

// Tira acentos e maiúsculas, para "maquina" encontrar "Máquina".
export const normalizar = (s) =>
  String(s ?? "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();

export const criarId = (nome) =>
  normalizar(nome).replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 60);

// Escolhe o texto no idioma pedido; se faltar, usa o português.
export const traduzido = (campo, idioma = "pt") => campo?.[idioma] || campo?.pt || "";

// Europa: só estes códigos são aceites como mercado. "EU" é a União Europeia.
export const MERCADOS = ("EU AD AL AT BA BE BG CH CY CZ DE DK EE ES FI FR GB GR HR HU IE IS IT LI LT LU LV MC MD ME MK " +
  "MT NL NO PL PT RO RS SE SI SK SM UA VA XK").split(" ");

// Encurtadores escondem o destino verdadeiro. Nunca são aceites, nem na lista de autorizados.
const ENCURTADORES = ("bit.ly tinyurl.com t.co goo.gl is.gd v.gd ow.ly buff.ly cutt.ly rebrand.ly shorturl.at rb.gy " +
  "t.ly tiny.cc s.id lnkd.in linktr.ee").split(" ");

// Um domínio aceitável: letras simples, com ponto, sem números de IP nem letras disfarçadas (xn--).
export const dominioValido = (d) =>
  typeof d === "string" && d.length <= 253 &&
  /^([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$/.test(d) &&
  !d.split(".").some((parte) => parte.startsWith("xn--")) &&
  !ENCURTADORES.some((e) => d === e || d.endsWith("." + e));

// Lê a lista de vendedores e devolve só os domínios válidos.
export const dominiosAutorizados = (vendedores) =>
  Array.isArray(vendedores) ? vendedores.map((v) => v?.dominio).filter(dominioValido) : [];

// Procura moradas escondidas dentro do link (ex.: ...?destino=https://outro-site).
function dominiosEscondidos(link) {
  const encontrados = [];
  let camada = link;
  for (let i = 0; i < 6; i++) {
    for (const [morada] of camada.matchAll(/https?:[\\/]*[^\\/?#&\s"'<>()]+/gi)) encontrados.push(new URL(morada).hostname);
    for (const [, morada] of camada.matchAll(/[=]([\\/]{2,}[^\\/?#&\s"'<>()]+)/g)) encontrados.push(new URL("https:" + morada).hostname);
    // Traduz os códigos %XX e tira mudanças de linha, tal como os navegadores fazem.
    const seguinte = camada.replace(/%([0-7][0-9a-f])/gi, (_, c) => String.fromCharCode(parseInt(c, 16))).replace(/[\t\n\r]/g, "");
    if (seguinte === camada) return encontrados;
    camada = seguinte;
  }
  throw new Error("demasiadas camadas de código no link");
}

// Devolve "" se o link for aceite, ou a razão da recusa.
export function problemaDoLink(link, dominios = []) {
  if (typeof link !== "string" || !link) return "Falta o link de afiliado.";
  if (link.length > 2000) return "O link é demasiado comprido.";
  if (!/^https:\/\/[\x21-\x7e]+$/.test(link) || link.includes("\\"))
    return "O link de afiliado tem de começar por https:// e não pode ter espaços nem caracteres estranhos.";
  let u;
  try { u = new URL(link); } catch { return "O link de afiliado não é válido."; }
  if (u.username || u.password || u.port) return "O link não pode ter utilizador, palavra-passe nem porta.";
  if (!dominioValido(u.hostname)) return `O endereço ${u.hostname} não é aceite (encurtador, número de IP ou letras disfarçadas).`;
  if (!dominios.includes(u.hostname)) return `O domínio ${u.hostname} não está na lista de vendedores autorizados.`;
  try {
    const mau = dominiosEscondidos(link).find((d) => !dominios.includes(d));
    return mau ? `O link leva para outro site não autorizado: ${mau}.` : "";
  } catch { return "O link tem um destino escondido que não conseguimos confirmar."; }
}

// Campos permitidos. Qualquer outro é recusado, para nada entrar sem ser notado.
const CAMPOS = ("id nome descricao categoria imagem imagemAutorizada imagemOrigem preco moeda mercados vendedor " +
  "linkAfiliado estadoLink ultimaVerificacao destaque exemplo").split(" ");

// Caracteres invisíveis podem inverter ou esconder texto. São recusados (mudar de linha é permitido).
const INVISIVEIS = /[\u0000-\u0009\u000b-\u001f\u007f-\u009f\u00ad\u200b-\u200f\u2028-\u202e\u2060-\u206f\ufeff]/;
const textoLimpo = (v, max) => texto(v) && v.length <= max && !INVISIVEIS.test(v);
const traducoesLimpas = (o, max) => !!o && typeof o === "object" && !Array.isArray(o) &&
  Object.entries(o).every(([k, v]) => /^[a-z]{2}$/.test(k) && textoLimpo(v, max));

export function dataValida(data, agora = new Date()) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(data ?? "")) return false;
  const d = new Date(data + "T00:00:00Z");
  if (Number.isNaN(d.getTime()) || d.toISOString().slice(0, 10) !== data) return false;
  return d.getTime() <= agora.getTime() + 864e5; // 1 dia de folga para fusos horários
}

export const diasDesde = (data, agora = new Date()) =>
  Math.floor((agora - new Date(data + "T00:00:00Z")) / 864e5);

export const precisaRever = (p, agora = new Date()) =>
  !p.exemplo && diasDesde(p.ultimaVerificacao, agora) > DIAS_ATE_REVER;

// Devolve a lista de problemas do produto. Lista vazia = ficha bem preenchida.
export function problemas(p, agora = new Date(), dominios = []) {
  const e = [];
  if (!p || typeof p !== "object" || Array.isArray(p)) return ["A ficha do produto está vazia."];
  const estranhos = Object.keys(p).filter((k) => !CAMPOS.includes(k));
  if (estranhos.length) e.push(`Campos desconhecidos: ${estranhos.join(", ")}.`);
  if (typeof p.id !== "string" || p.id.length > 70 || !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(p.id)) e.push("Identificador em falta ou inválido.");
  if (!texto(p.nome?.pt)) e.push("Falta o nome.");
  if (!texto(p.descricao?.pt)) e.push("Falta a descrição.");
  if (p.nome && !traducoesLimpas(p.nome, 90) && texto(p.nome.pt)) e.push("O nome é demasiado comprido (máximo 90) ou tem caracteres invisíveis.");
  if (p.descricao && !traducoesLimpas(p.descricao, 2000) && texto(p.descricao.pt)) e.push("A descrição é demasiado comprida (máximo 2000) ou tem caracteres invisíveis.");
  if (!CATEGORIAS.includes(p.categoria)) e.push("Escolhe uma das quatro categorias.");
  // SVG pode trazer código lá dentro: só os exemplos, feitos por nós, o podem usar.
  const pasta = p.exemplo ? /^\/imagens\/exemplos\/[a-z0-9-]+\.svg$/ : /^\/imagens\/produtos\/[a-z0-9_-]+\.(jpe?g|png|webp|avif)$/i;
  if (typeof p.imagem !== "string" || !pasta.test(p.imagem))
    e.push("A imagem tem de ser JPG, PNG, WEBP ou AVIF, guardada em imagens/produtos, com nome sem espaços nem acentos.");
  // Sem preço é permitido (alguns programas proíbem escrevê-lo), mas nunca um preço inválido.
  if (p.preco !== null && !(typeof p.preco === "number" && Number.isFinite(p.preco) && p.preco > 0 && p.preco < 1e6))
    e.push("O preço tem de ser maior que zero, ou ficar vazio.");
  if (p.preco !== null && !MOEDAS.includes(p.moeda)) e.push("Falta a moeda do preço.");
  if (!Array.isArray(p.mercados) || !p.mercados.length || !p.mercados.every((m) => MERCADOS.includes(m)))
    e.push("Indica pelo menos um país europeu, com o código certo.");
  if (!textoLimpo(p.vendedor, 80)) e.push("Falta o nome do vendedor, ou é inválido.");
  if (p.exemplo === true) return e;
  if (p.imagemAutorizada !== true || !textoLimpo(p.imagemOrigem, 120))
    e.push("Confirma que a imagem está autorizada e escreve quem autorizou.");
  const link = problemaDoLink(p.linkAfiliado, dominios);
  if (link) e.push(link);
  if (!ESTADOS.includes(p.estadoLink)) e.push("Falta o estado do link.");
  if (!dataValida(p.ultimaVerificacao, agora)) e.push("A data da última verificação está em falta, é inválida ou está no futuro.");
  return e;
}

// A porta da montra: só passa quem cumpre TUDO.
export const podeAparecer = (p, agora = new Date(), dominios = []) =>
  !!p && !("exemplo" in Object(p)) && p.estadoLink === "aprovado" && problemas(p, agora, dominios).length === 0;

// Um email simples, sem truques como "a@b.pt?bcc=...".
export const emailValido = (e) => typeof e === "string" && /^[a-z0-9._+-]+@([a-z0-9-]+\.)+[a-z]{2,}$/i.test(e);

export function filtrar(produtos, { q = "", categoria = "", faixa = "" } = {}, idioma = "pt", nomes = {}) {
  const palavras = normalizar(String(q).slice(0, 100)).split(/\s+/).filter(Boolean);
  const f = Object.hasOwn(FAIXAS, faixa) ? FAIXAS[faixa] : null;
  return produtos.filter((p) => {
    if (categoria && p.categoria !== categoria) return false;
    // Não convertemos moedas: as faixas são em euros e só comparam euros.
    if (f && !(p.preco !== null && p.moeda === "EUR" && p.preco >= f.min && p.preco < f.max)) return false;
    const tudo = normalizar([
      traduzido(p.nome, idioma), traduzido(p.descricao, idioma), p.vendedor, nomes[p.categoria] ?? p.categoria,
    ].join(" "));
    return palavras.every((w) => tudo.includes(w));
  });
}
