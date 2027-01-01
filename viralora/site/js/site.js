// SITE: lê os dados e desenha o que aparece no ecrã.
import { CATEGORIAS, FAIXAS, dominiosAutorizados, emailValido, filtrar, podeAparecer, precisaRever, problemas, traduzido } from "/js/nucleo.js";

const idioma = document.documentElement.lang.slice(0, 2);
const raiz = idioma === "pt" ? "" : "/" + idioma; // o inglês viverá em /en/, o espanhol em /es/
const params = new URLSearchParams(location.search);
const demo = params.get("demo") === "1";
const $ = (s, base = document) => base.querySelector(s);

// Cria um elemento. O texto entra sempre como texto, nunca como código: é mais seguro.
function el(tag, attrs = {}, ...filhos) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v === true) n.setAttribute(k, "");
    else if (v !== false && v != null) n.setAttribute(k, v);
  }
  n.append(...filhos.flat().filter((f) => f != null && f !== false));
  return n;
}

// Endereço interno, mantendo o modo de demonstração se estiver ligado.
function ir(caminho, extra = {}) {
  const u = new URL(raiz + caminho, location.origin);
  for (const [k, v] of Object.entries(extra)) if (v) u.searchParams.set(k, v);
  if (demo) u.searchParams.set("demo", "1");
  return u.pathname + u.search;
}

async function lerJson(caminho) {
  const r = await fetch(caminho);
  if (!r.ok) throw new Error(`${caminho}: ${r.status}`);
  return r.json();
}

let t, config;
const nomePais = (c) => new Intl.DisplayNames([t.localidade], { type: "region" }).of(c);
const dataTexto = (d) =>
  new Intl.DateTimeFormat(t.localidade, { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" })
    .format(new Date(d + "T00:00:00Z"));
const precoTexto = (p) =>
  new Intl.NumberFormat(t.localidade, { style: "currency", currency: p.moeda }).format(p.preco);

/* ---------- Cabeçalho e rodapé (iguais em todas as páginas) ---------- */
function desenharMoldura() {
  const pagina = document.body.dataset.pagina;
  const link = (chave, caminho) =>
    el("a", { href: ir(caminho), "aria-current": pagina === chave ? "page" : null }, t.menu[chave]);

  const botao = el("button", { type: "button", class: "menu-botao", "aria-expanded": "false", "aria-controls": "menu" }, t.menu.abrir);
  const menu = el("nav", { id: "menu", class: "menu", "aria-label": t.menu.nome },
    link("catalogo", "/catalogo.html"), link("sobre", "/sobre.html"), link("contacto", "/contacto.html"));
  const alternar = (aberto) => {
    menu.classList.toggle("aberto", aberto);
    botao.setAttribute("aria-expanded", String(aberto));
    botao.textContent = aberto ? t.menu.fechar : t.menu.abrir;
  };
  botao.addEventListener("click", () => alternar(!menu.classList.contains("aberto")));
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && menu.classList.contains("aberto")) { alternar(false); botao.focus(); }
  });
  $("#cabecalho").append(el("div", { class: "largura barra" },
    el("a", { href: ir("/"), class: "marca" }, "VIRALORA"), botao, menu));

  $("#rodape").append(el("div", { class: "largura rodape-grelha" },
    el("p", { class: "rodape-aviso" }, t.avisoAfiliado),
    el("nav", { "aria-label": t.menu.rodape },
      link("transparencia", "/transparencia.html"), link("privacidade", "/privacidade.html"),
      link("sobre", "/sobre.html"), link("contacto", "/contacto.html"))));

  if (demo) {
    $("#cabecalho").before(el("p", { class: "faixa-demo", role: "note" }, t.demo.aviso + " ",
      el("a", { href: raiz + "/" }, t.demo.sair)));
  }
  // Os links escritos no HTML também mantêm o modo de demonstração.
  if (demo) document.querySelectorAll('main a[href^="/"]').forEach((a) => {
    const u = new URL(a.href);
    if (u.origin !== location.origin) return; u.searchParams.set("demo", "1"); a.href = u.pathname + u.search;
  });
}

/* ---------- Peças do produto ---------- */
const enderecoProduto = (p) => ir("/produto.html", { p: p.id });

function botaoVendedor(p) {
  if (p.exemplo) return el("span", { class: "botao botao-parado" }, t.produto.semLink);
  return el("a", {
    class: "botao", href: p.linkAfiliado, target: "_blank", rel: "sponsored nofollow noopener",
    "aria-label": t.produto.visitarNome.replace("{vendedor}", p.vendedor),
  }, t.produto.visitar);
}

const preco = (p) => p.preco === null
  ? el("p", { class: "preco preco-sem" }, t.produto.semPreco)
  : el("p", { class: "preco" }, precoTexto(p), p.exemplo && el("small", {}, t.demo.preco));

const verificado = (p) => p.exemplo ? t.demo.naoVenda
  : t.produto.verificado.replace("{data}", dataTexto(p.ultimaVerificacao));

function cartao(p) {
  const nome = traduzido(p.nome, idioma);
  return el("li", { class: "cartao" },
    el("a", { class: "cartao-foto", href: enderecoProduto(p), tabindex: "-1", "aria-hidden": "true" },
      el("img", { src: p.imagem, alt: "", loading: "lazy", width: 600, height: 600 })),
    el("div", { class: "etiqueta" },
      p.exemplo && el("p", { class: "selo" }, t.demo.selo),
      preco(p),
      el("h3", {}, el("a", { href: enderecoProduto(p) }, nome)),
      el("p", { class: "etiqueta-dados" }, p.vendedor, el("br"), p.mercados.map(nomePais).join(", ")),
      el("p", { class: "etiqueta-dados" }, verificado(p)),
      botaoVendedor(p),
      !p.exemplo && el("p", { class: "comercial" }, t.produto.comercial)));
}

const vazio = (titulo, corpo, accao) =>
  el("div", { class: "vazio" }, el("h3", {}, titulo), el("p", {}, corpo), accao);

/* ---------- Páginas ---------- */
function paginaInicio(produtos) {
  $("#pesquisa-inicio").addEventListener("submit", (e) => {
    e.preventDefault();
    location.href = ir("/catalogo.html", { q: $("#q").value.trim() });
  });
  const lista = produtos.filter((p) => p.destaque).slice(0, 8);
  $("#destaques").replaceChildren(lista.length
    ? el("ul", { class: "prateleira" }, lista.map(cartao))
    : produtos.length
      ? vazio(t.vazio.destaquesTitulo, t.vazio.destaquesTexto, el("a", { class: "botao", href: ir("/catalogo.html") }, t.vazio.verCatalogo))
      : vazio(t.vazio.catalogoTitulo, t.vazio.catalogoTexto));
}

function paginaCatalogo(produtos) {
  const estado = {
    q: (params.get("q") ?? "").slice(0, 100),
    categoria: CATEGORIAS.includes(params.get("categoria")) ? params.get("categoria") : "",
    faixa: Object.hasOwn(FAIXAS, params.get("preco") ?? "") ? params.get("preco") : "",
  };
  const campo = $("#q"), faixa = $("#faixa"), chips = $("#categorias");
  const botoes = ["", ...CATEGORIAS].map((c) => {
    const b = el("button", { type: "button", class: "chip" }, c ? t.categorias[c] : t.filtros.todas);
    b.addEventListener("click", () => { estado.categoria = c; desenhar(); });
    chips.append(b);
    return [c, b];
  });
  faixa.append(el("option", { value: "" }, t.filtros.qualquer),
    ...Object.keys(FAIXAS).map((f) => el("option", { value: f }, t.faixas[f])));
  campo.value = estado.q;

  const limpar = () => { Object.assign(estado, { q: "", categoria: "", faixa: "" }); campo.value = ""; desenhar(); campo.focus(); };
  campo.addEventListener("input", () => { estado.q = campo.value; desenhar(); });
  faixa.addEventListener("change", () => { estado.faixa = faixa.value; desenhar(); });
  $("#filtros").addEventListener("submit", (e) => { e.preventDefault(); campo.blur(); });
  $("#limpar").addEventListener("click", limpar);

  function desenhar() {
    const lista = filtrar(produtos, estado, idioma, t.categorias);
    const ativo = !!(estado.q.trim() || estado.categoria || estado.faixa);
    for (const [c, b] of botoes) b.setAttribute("aria-pressed", String(c === estado.categoria));
    faixa.value = estado.faixa;
    $("#limpar").hidden = !ativo;
    $("#nota-moeda").hidden = !(estado.faixa && produtos.some((p) => p.preco === null || p.moeda !== "EUR"));
    $("#contagem").textContent = produtos.length
      ? (lista.length === 1 ? t.filtros.um : t.filtros.varios.replace("{n}", lista.length)) : "";
    let botaoLimpar;
    if (!lista.length && produtos.length) {
      botaoLimpar = el("button", { type: "button", class: "botao" }, t.filtros.limpar);
      botaoLimpar.addEventListener("click", limpar);
    }
    $("#resultados").replaceChildren(lista.length
      ? el("ul", { class: "prateleira" }, lista.map(cartao))
      : produtos.length ? vazio(t.vazio.pesquisaTitulo, t.vazio.pesquisaTexto, botaoLimpar)
        : vazio(t.vazio.catalogoTitulo, t.vazio.catalogoTexto));
    // Guarda os filtros no endereço: dá para partilhar e o botão "voltar" funciona.
    history.replaceState(null, "", ir("/catalogo.html", { q: estado.q.trim(), categoria: estado.categoria, preco: estado.faixa }));
  }
  desenhar();
}

function paginaProduto(produtos) {
  const p = produtos.find((x) => x.id === params.get("p"));
  const alvo = $("#produto");
  if (!p) {
    alvo.replaceChildren(el("h1", {}, t.produto.naoExiste), el("p", {}, t.produto.naoExisteTexto),
      el("p", {}, el("a", { class: "botao", href: ir("/catalogo.html") }, t.vazio.verCatalogo)));
    return;
  }
  const nome = traduzido(p.nome, idioma);
  document.title = `${nome} | VIRALORA`;
  $('meta[name="description"]').content = traduzido(p.descricao, idioma).slice(0, 155);
  const linha = (k, v) => el("div", {}, el("dt", {}, k), el("dd", {}, v));
  alvo.replaceChildren(
    el("p", { class: "voltar" }, el("a", { href: ir("/catalogo.html", { categoria: p.categoria }) },
      t.produto.maisDe.replace("{categoria}", t.categorias[p.categoria]))),
    el("div", { class: "ficha" },
      el("div", { class: "ficha-foto" }, el("img", { src: p.imagem, alt: nome, width: 600, height: 600 })),
      el("div", { class: "etiqueta ficha-etiqueta" },
        p.exemplo && el("p", { class: "selo" }, t.demo.selo),
        el("h1", {}, nome),
        preco(p),
        precisaRever(p) && el("p", { class: "alerta" }, t.produto.antigo),
        botaoVendedor(p),
        el("p", { class: "comercial" }, p.exemplo ? t.demo.naoVenda : t.produto.comercialLongo, " ",
          el("a", { href: ir("/transparencia.html") }, t.produto.saberMais)),
        el("dl", { class: "dados" },
          linha(t.produto.vendedor, p.vendedor),
          linha(t.produto.mercados, p.mercados.map(nomePais).join(", ")),
          linha(t.produto.categoria, t.categorias[p.categoria]),
          !p.exemplo && linha(t.produto.ultima, dataTexto(p.ultimaVerificacao))))),
    el("section", { class: "ficha-texto" }, el("h2", {}, t.produto.descricao), el("p", {}, traduzido(p.descricao, idioma)),
      !p.exemplo && el("p", { class: "credito" }, t.produto.imagem.replace("{origem}", p.imagemOrigem))));
}

function paginaContacto() {
  const email = config.emailContacto;
  if (!emailValido(email)) { $("#contacto-area").replaceChildren(el("p", { class: "alerta" }, t.contacto.porConfigurar)); return; }
  $("#email").replaceChildren(el("a", { href: "mailto:" + email }, email));
  $("#contacto-form").addEventListener("submit", (e) => {
    e.preventDefault();
    const d = new FormData(e.target);
    location.href = `mailto:${email}?subject=${encodeURIComponent(d.get("assunto"))}&body=${encodeURIComponent(d.get("mensagem"))}`;
  });
}

// Preenche nome e email do responsável nas páginas legais.
function preencherConfig() {
  document.querySelectorAll("[data-config]").forEach((n) => {
    const v = config[n.dataset.config];
    n.textContent = v || t.contacto.porPreencher;
    n.classList.toggle("por-preencher", !v);
  });
}

/* ---------- Arranque ---------- */
async function arrancar() {
  [t, config] = await Promise.all([lerJson(`/idiomas/${idioma}.json`), lerJson("/dados/config.json")]);
  desenharMoldura();
  preencherConfig();
  const pagina = document.body.dataset.pagina;
  if (pagina === "contacto") paginaContacto();
  const comProdutos = { inicio: paginaInicio, catalogo: paginaCatalogo, produto: paginaProduto }[pagina];
  if (!comProdutos) return;
  let produtos;
  try {
    // Só saem links para domínios da lista de vendedores autorizados.
    const dominios = demo ? [] : dominiosAutorizados(await lerJson("/dados/vendedores.json"));
    produtos = demo
      ? (await lerJson("/dados/exemplos.json")).filter((p) => p.exemplo === true && !problemas(p).length)
      : (await lerJson("/dados/produtos.json")).filter((p) => podeAparecer(p, new Date(), dominios));
  } catch (erro) {
    console.error(erro);
    $("[data-produtos]").replaceChildren(vazio(t.vazio.erroTitulo, t.vazio.erroTexto));
    return;
  }
  comProdutos(produtos);
}
arrancar();
