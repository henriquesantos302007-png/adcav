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

export function linkSeguro(link) {
  try {
    const u = new URL(link);
    return u.protocol === "https:" && u.hostname.includes(".") && !u.username;
  } catch {
    return false;
  }
}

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
export function problemas(p, agora = new Date()) {
  const e = [];
  if (!p || typeof p !== "object") return ["A ficha do produto está vazia."];
  if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(p.id ?? "")) e.push("Identificador em falta ou inválido.");
  if (!texto(p.nome?.pt)) e.push("Falta o nome.");
  if (!texto(p.descricao?.pt)) e.push("Falta a descrição.");
  if (!CATEGORIAS.includes(p.categoria)) e.push("Escolhe uma das quatro categorias.");
  if (!/^\/imagens\/[\w./-]+\.(jpe?g|png|webp|avif|svg)$/i.test(p.imagem ?? "") || p.imagem.includes(".."))
    e.push("A imagem tem de ser um ficheiro guardado em /imagens/.");
  // Sem preço é permitido (alguns programas proíbem escrevê-lo), mas nunca um preço inválido.
  if (p.preco !== null && !(typeof p.preco === "number" && Number.isFinite(p.preco) && p.preco > 0))
    e.push("O preço tem de ser maior que zero, ou ficar vazio.");
  if (p.preco !== null && !MOEDAS.includes(p.moeda)) e.push("Falta a moeda do preço.");
  if (!Array.isArray(p.mercados) || !p.mercados.length || !p.mercados.every((m) => /^[A-Z]{2}$/.test(m)))
    e.push("Indica pelo menos um país ou mercado.");
  if (!texto(p.vendedor)) e.push("Falta o nome do vendedor.");
  if (p.exemplo) return e;
  if (p.imagemAutorizada !== true || !texto(p.imagemOrigem))
    e.push("Confirma que a imagem está autorizada e escreve quem autorizou.");
  if (!linkSeguro(p.linkAfiliado)) e.push("O link de afiliado tem de ser completo e começar por https://");
  if (!ESTADOS.includes(p.estadoLink)) e.push("Falta o estado do link.");
  if (!dataValida(p.ultimaVerificacao, agora)) e.push("A data da última verificação está em falta, é inválida ou está no futuro.");
  return e;
}

// A porta da montra: só passa quem cumpre TUDO.
export const podeAparecer = (p, agora = new Date()) =>
  !!p && !p.exemplo && p.estadoLink === "aprovado" && problemas(p, agora).length === 0;

export function filtrar(produtos, { q = "", categoria = "", faixa = "" } = {}, idioma = "pt", nomes = {}) {
  const palavras = normalizar(q).split(/\s+/).filter(Boolean);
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
