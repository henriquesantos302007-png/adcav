// NÚCLEO: as regras do catálogo. Não mexe no ecrã, só decide.
// É usado pelo site, pelo painel privado e pelos testes.

export const CATEGORIAS = ["tecnologia", "casa", "lifestyle", "fitness", "beleza"];
export const ESTADOS = ["pendente", "aprovado", "rejeitado", "expirado"];
export const MOEDAS = ["EUR", "GBP", "CHF", "PLN", "SEK", "DKK", "NOK", "CZK", "HUF", "RON"];
export const DIAS_ATE_REVER = 30;
export const DIAS_NOVO = 30;      // "Novo" desaparece sozinho
export const DIAS_POPULAR = 90;   // a prova de popularidade tem de ser recente
export const DIAS_RECOMENDADO = 365;
export const SELOS = ["popular", "novo", "recomendado"];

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

// Descrição curta do cartão. Se não houver uma escrita, usa a primeira frase da descrição.
export function resumoDe(p, idioma = "pt") {
  if (p.resumo?.[idioma]) return p.resumo[idioma];
  const frase = traduzido(p.descricao, idioma).split(/(?<=[.!?])\s|\n/)[0];
  return frase.length <= 90 ? frase : frase.slice(0, 88).replace(/\s+\S*$/, "") + "…";
}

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

// Alguns programas de afiliados proíbem escrever preços, ou obrigam a atualizá-los.
// "precos" diz o que o programa permite. Sem uma resposta clara ("sim"), o preço não é mostrado.
export const vendedorDoLink = (vendedores, link) => {
  let h; try { h = new URL(link).hostname; } catch { return undefined; }
  return Array.isArray(vendedores) ? vendedores.find((v) => v?.dominio === h) : undefined;
};
export function precoPermitido(p, vendedores, agora = new Date()) {
  const v = vendedorDoLink(vendedores, p?.linkAfiliado);
  if (v?.precos !== "sim") return false;
  return v.diasPreco === undefined || (Number.isInteger(v.diasPreco) && diasDesde(p.ultimaVerificacao, agora) <= v.diasPreco);
}
export const comPrecoPermitido = (p, vendedores, agora = new Date()) =>
  p.preco === null || precoPermitido(p, vendedores, agora) ? p : { ...p, preco: null, moeda: null };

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
  "linkAfiliado estadoLink ultimaVerificacao destaque exemplo " +
  "resumo marca modelo imagemAlt galeria adicionadoEm popular recomendado selosExemplo").split(" ");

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

// Uma etiqueta só é aceite com a justificação completa.
function problemasDoSelo(s, nome, campos, agora) {
  if (s === undefined) return [];
  if (!s || typeof s !== "object" || Array.isArray(s) || Object.keys(s).some((k) => !campos.includes(k))) return [`A etiqueta ${nome} está mal preenchida.`];
  const e = [];
  if (!traducoesLimpas(s.motivo, 200) || !s.motivo.pt || s.motivo.pt.trim().length < 15) e.push(`Explica a etiqueta ${nome} numa frase (15 a 200 letras).`);
  if (campos.includes("fonte") && !textoLimpo(s.fonte, 120)) e.push(`Indica a fonte que prova a etiqueta ${nome}.`);
  if (!dataValida(s.data, agora)) e.push(`A data da etiqueta ${nome} está em falta, é inválida ou está no futuro.`);
  return e;
}

// Etiquetas que o produto merece hoje. As que passaram do prazo deixam de aparecer.
export function selosDe(p, agora = new Date()) {
  if (p.exemplo) return (Array.isArray(p.selosExemplo) ? p.selosExemplo : []).filter((s) => SELOS.includes(s)).map((tipo) => ({ tipo }));
  const dentro = (d, dias) => dataValida(d, agora) && diasDesde(d, agora) <= dias;
  const lista = [];
  if (p.popular && dentro(p.popular.data, DIAS_POPULAR)) lista.push({ tipo: "popular", ...p.popular });
  if (dentro(p.adicionadoEm, DIAS_NOVO)) lista.push({ tipo: "novo", data: p.adicionadoEm });
  if (p.recomendado && dentro(p.recomendado.data, DIAS_RECOMENDADO)) lista.push({ tipo: "recomendado", ...p.recomendado });
  return lista;
}
export const temSelo = (p, tipo, agora = new Date()) => selosDe(p, agora).some((s) => s.tipo === tipo);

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
  if (p.resumo !== undefined && !(traducoesLimpas(p.resumo, 90) && p.resumo.pt)) e.push("A descrição curta é inválida (máximo 90 letras).");
  if (!CATEGORIAS.includes(p.categoria)) e.push("Escolhe uma categoria.");
  // SVG pode trazer código lá dentro: só os exemplos, feitos por nós, o podem usar.
  const pasta = p.exemplo ? /^\/imagens\/exemplos\/[a-z0-9-]+\.(svg|webp)$/ : /^\/imagens\/produtos\/[a-z0-9_-]+\.(jpe?g|png|webp|avif)$/i;
  if (typeof p.imagem !== "string" || !pasta.test(p.imagem))
    e.push("A imagem tem de ser JPG, PNG, WEBP ou AVIF, guardada em imagens/produtos, com nome sem espaços nem acentos.");
  // Sem preço é permitido (alguns programas proíbem escrevê-lo), mas nunca um preço inválido.
  if (p.preco !== null && !(typeof p.preco === "number" && Number.isFinite(p.preco) && p.preco > 0 && p.preco < 1e6))
    e.push("O preço tem de ser maior que zero, ou ficar vazio.");
  if (p.preco !== null && !MOEDAS.includes(p.moeda)) e.push("Falta a moeda do preço.");
  if (!Array.isArray(p.mercados) || !p.mercados.length || !p.mercados.every((m) => MERCADOS.includes(m)))
    e.push("Indica pelo menos um país europeu, com o código certo.");
  if (!textoLimpo(p.vendedor, 80)) e.push("Falta o nome do vendedor, ou é inválido.");
  if (p.marca !== undefined && !textoLimpo(p.marca, 60)) e.push("O nome da marca é inválido (máximo 60 letras).");
  if (p.imagemAlt !== undefined && !(traducoesLimpas(p.imagemAlt, 150) && p.imagemAlt.pt)) e.push("A descrição da fotografia é inválida (máximo 150 letras).");
  if (p.galeria !== undefined && !(Array.isArray(p.galeria) && p.galeria.length <= 5 && p.galeria.every((g) => typeof g === "string" && pasta.test(g)) &&
    new Set([p.imagem, ...p.galeria]).size === p.galeria.length + 1)) e.push("As outras fotografias têm de ser até 5 ficheiros diferentes, em imagens/produtos.");
  if (p.exemplo === true) return e;
  if (p.modelo !== undefined) e.push("Os modelos 3D são só para os exemplos.");
  if (p.selosExemplo !== undefined) e.push("As etiquetas de exemplo não podem ser usadas em produtos reais.");
  if (p.adicionadoEm !== undefined && !dataValida(p.adicionadoEm, agora)) e.push("A data de entrada no catálogo é inválida ou está no futuro.");
  e.push(...problemasDoSelo(p.popular, "Popular", ["motivo", "fonte", "data"], agora), ...problemasDoSelo(p.recomendado, "Recomendado", ["motivo", "data"], agora));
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

// "EU" quer dizer que o produto está disponível em todos estes países.
export const UNIAO = "AT BE BG CY CZ DE DK EE ES FI FR GR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split(" ");
export const disponivelEm = (p, pais) => p.mercados.includes(pais) || (p.mercados.includes("EU") && UNIAO.includes(pais));
export const paisesDe = (produtos) =>
  [...new Set(produtos.flatMap((p) => p.mercados.flatMap((m) => (m === "EU" ? UNIAO : [m]))))];

// Tira o "s" final das palavras compridas: "halteres" também encontra "haltere".
const semPlural = (w) => (w.length > 4 ? w.replace(/s$/, "") : w);
const palavrasDe = (q) => normalizar(String(q ?? "").slice(0, 100)).split(/\s+/).filter(Boolean);

export const ORDENS = ["relevancia", "recentes", "preco-asc", "preco-desc", "nome"];

export function filtrar(produtos, { q = "", categoria = "", faixa = "", pais = "", selo = "", ordem = "" } = {}, idioma = "pt", nomes = {}, agora = new Date()) {
  const palavras = palavrasDe(q).map(semPlural);
  const f = Object.hasOwn(FAIXAS, faixa) ? FAIXAS[faixa] : null;
  const lista = produtos.filter((p) => {
    if (categoria && p.categoria !== categoria) return false;
    if (pais && !disponivelEm(p, pais)) return false;
    if (selo && !temSelo(p, selo, agora)) return false;
    // Não convertemos moedas: as faixas são em euros e só comparam euros.
    if (f && !(p.preco !== null && p.moeda === "EUR" && p.preco >= f.min && p.preco < f.max)) return false;
    const tudo = normalizar([
      traduzido(p.nome, idioma), traduzido(p.resumo, idioma), traduzido(p.descricao, idioma), p.vendedor, p.marca ?? "", nomes[p.categoria] ?? p.categoria,
    ].join(" "));
    return palavras.every((w) => tudo.includes(w));
  });
  const nome = (p) => traduzido(p.nome, idioma);
  const grupo = (p) => (p.preco === null ? 2 : p.moeda === "EUR" ? 0 : 1); // euros, outras moedas, sem preço
  const porPreco = (sinal) => (a, b) => grupo(a) - grupo(b) || (a.moeda ?? "").localeCompare(b.moeda ?? "") || sinal * ((a.preco ?? 0) - (b.preco ?? 0));
  const noNome = (p) => palavras.filter((w) => normalizar(nome(p)).includes(w)).length;
  const comparar = {
    recentes: (a, b) => (b.adicionadoEm ?? "").localeCompare(a.adicionadoEm ?? ""),
    "preco-asc": porPreco(1), "preco-desc": porPreco(-1),
    nome: (a, b) => nome(a).localeCompare(nome(b), idioma),
  }[ordem] ?? (palavras.length ? (a, b) => noNome(b) - noNome(a) : null);
  return comparar ? lista.sort(comparar) : lista;
}

// Quantas letras separam duas palavras ("garafa" e "garrafa": 1).
function distancia(a, b) {
  let linha = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const nova = [i];
    for (let j = 1; j <= b.length; j++) nova[j] = Math.min(nova[j - 1] + 1, linha[j] + 1, linha[j - 1] + (a[i - 1] !== b[j - 1]));
    linha = nova;
  }
  return linha[b.length];
}

// Quando a pesquisa não dá nada, procura no catálogo palavras escritas de forma parecida.
export function sugerir(produtos, q, idioma = "pt", nomes = {}) {
  const conhecidas = [...new Set(produtos.flatMap((p) => palavrasDe([traduzido(p.nome, idioma), p.vendedor, p.marca ?? "", nomes[p.categoria] ?? ""].join(" ")))
    .map((w) => w.replace(/[^a-z0-9]/g, "")).filter((w) => w.length > 3))];
  let mudou = false;
  const nova = palavrasDe(q).map((w) => {
    if (w.length < 4 || conhecidas.some((c) => c.includes(semPlural(w)))) return w;
    const [melhor] = conhecidas.map((c) => [distancia(w, c), c]).filter(([d]) => d <= (w.length > 7 ? 2 : 1)).sort((a, b) => a[0] - b[0]);
    if (!melhor) return w;
    mudou = true; return melhor[1];
  }).join(" ");
  return mudou && filtrar(produtos, { q: nova }, idioma, nomes).length ? nova : "";
}
