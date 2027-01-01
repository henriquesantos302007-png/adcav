// SITE: lê os dados e desenha o que aparece no ecrã.
import {
  CATEGORIAS, FAIXAS, ORDENS, SELOS, comPrecoPermitido, dominiosAutorizados, emailValido, filtrar, paisesDe, podeAparecer, precisaRever, problemas, resumoDe,
  selosDe, sugerir, temSelo, traduzido,
} from "/js/nucleo.js";
import { alternar, apagar, guardados } from "/js/guardados.js";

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
const numero = (p, extra = {}) => new Intl.NumberFormat(t.localidade, { style: "currency", currency: p.moeda, ...extra });
// Separa euros e cêntimos, para o preço se ler depressa.
const precoPartes = (p) => numero(p).formatToParts(p.preco).map(({ type, value }) =>
  type === "fraction" || type === "decimal" ? el("span", { class: "centimos" }, value) : value);
const nomeMoeda = (p) => numero(p, { currencyDisplay: "name" }).formatToParts(2).find((x) => x.type === "currency").value;

// Ícones da barra do telemóvel, desenhados com linhas.
function icone(d) {
  const ns = "http://www.w3.org/2000/svg", s = document.createElementNS(ns, "svg"), c = document.createElementNS(ns, "path");
  s.setAttribute("viewBox", "0 0 24 24"); s.setAttribute("aria-hidden", "true"); c.setAttribute("d", d); s.append(c);
  return s;
}
const ICONES = {
  inicio: "M4 10.500 12 4l8 6.500V19a1.500 1.500 0 0 1-1.500 1.500h-13A1.500 1.500 0 0 1 4 19zM9.500 20.500V14h5v6.500",
  catalogo: "M12 3.500a8.500 8.500 0 1 0 0 17 8.500 8.500 0 0 0 0-17M15.500 8.500l-2 5-5 2 2-5z",
  novidades: "M12 3.500c.6 5 3.500 7.900 8.500 8.500-5 .6-7.900 3.500-8.500 8.500-.6-5-3.500-7.900-8.500-8.500 5-.6 7.900-3.500 8.500-8.500z",
  perfil: "M12 4a4 4 0 1 0 0 8 4 4 0 0 0 0-8M4.500 20.500c.6-3.600 3.600-5.500 7.500-5.500s6.900 1.900 7.500 5.500",
  lupa: "M10.800 4a6.800 6.800 0 1 0 0 13.600 6.800 6.800 0 0 0 0-13.600M15.800 15.800 20.500 20.500", menu: "M4 8.500h16M4 15.500h16", fechar: "M6 6l12 12M18 6 6 18",
  marcador: "M6.500 4h11A1.500 1.500 0 0 1 19 5.500v15l-7-4.800-7 4.800v-15A1.500 1.500 0 0 1 6.500 4z",
};

/* ---------- Cabeçalho e rodapé (iguais em todas as páginas) ---------- */
function desenharMoldura() {
  const pagina = document.body.dataset.pagina;
  const link = (chave, caminho) =>
    el("a", { href: ir(caminho), "aria-current": pagina === chave ? "page" : null }, t.menu[chave]);

  const botao = el("button", { type: "button", class: "menu-botao", "aria-expanded": "false", "aria-controls": "menu", "aria-label": t.menu.abrir }, icone(ICONES.menu));
  const menu = el("nav", { id: "menu", class: "menu", "aria-label": t.menu.nome },
    link("catalogo", "/catalogo.html"), el("a", { href: ir("/catalogo.html", { selo: "novo" }) }, t.menu.novidades),
    el("a", { href: ir("/catalogo.html", { selo: "popular" }) }, t.menu.populares), link("guias", "/guias.html"), link("sobre", "/sobre.html"), link("contacto", "/contacto.html"));
  const alternar = (aberto) => {
    menu.classList.toggle("aberto", aberto);
    botao.setAttribute("aria-expanded", String(aberto));
    botao.setAttribute("aria-label", aberto ? t.menu.fechar : t.menu.abrir);
    botao.replaceChildren(icone(aberto ? ICONES.fechar : ICONES.menu));
  };
  botao.addEventListener("click", () => alternar(!menu.classList.contains("aberto")));
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && menu.classList.contains("aberto")) { alternar(false); botao.focus(); }
  });
  $("#cabecalho").append(el("div", { class: "largura barra" },
    el("a", { href: ir("/"), class: "marca" }, el("img", { src: "/imagens/marca.svg", alt: "", width: 28, height: 28 }), "VIRALORA"), menu,
    el("div", { class: "barra-accoes" },
      el("a", { class: "so-icone", href: ir("/catalogo.html") + "#q", "aria-label": t.menu.pesquisar }, icone(ICONES.lupa)),
      el("a", { class: "so-icone so-largo", href: ir("/perfil.html"), "aria-label": t.menu.perfil, "aria-current": pagina === "perfil" ? "page" : null }, icone(ICONES.perfil)), botao)));
  // O cabeçalho ganha uma linha fina quando a página desce.
  const topo = () => $("#cabecalho").classList.toggle("descido", scrollY > 8);
  addEventListener("scroll", topo, { passive: true }); topo();

  $("#rodape").append(el("div", { class: "largura rodape-grelha" },
    el("div", { class: "rodape-marca" }, el("a", { href: ir("/"), class: "marca" }, el("img", { src: "/imagens/marca.svg", alt: "", width: 28, height: 28 }), "VIRALORA"),
      el("p", { class: "rodape-aviso" }, t.avisoAfiliado)),
    el("nav", { "aria-label": t.menu.categorias }, el("h2", {}, t.menu.catalogo),
      CATEGORIAS.map((c) => el("a", { href: ir("/catalogo.html", { categoria: c }) }, t.categorias[c]))),
    el("nav", { "aria-label": t.menu.rodape }, el("h2", {}, "VIRALORA"),
      link("transparencia", "/transparencia.html"), link("privacidade", "/privacidade.html"),
      link("guias", "/guias.html"), link("sobre", "/sobre.html"), link("contacto", "/contacto.html"))));

  // Barra fixa no fundo do telemóvel, ao alcance do polegar.
  const selo = pagina === "catalogo" ? params.get("selo") : null;
  const atalho = (chave, caminho, extra, ativo) => el("a", { href: ir(caminho, extra), "aria-current": ativo ? "page" : null }, icone(ICONES[chave]), t.menu[chave]);
  document.body.append(el("nav", { class: "barra-fundo", "aria-label": t.menu.rapido },
    atalho("inicio", "/", {}, pagina === "inicio"),
    atalho("catalogo", "/catalogo.html", {}, pagina === "catalogo" && selo !== "novo"),
    atalho("novidades", "/catalogo.html", { selo: "novo" }, selo === "novo"),
    atalho("perfil", "/perfil.html", {}, pagina === "perfil")));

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

// No cartão, o botão diz "Ver oferta". Um exemplo nunca tem link de compra: abre a página do exemplo.
function botaoOferta(p, nome) {
  if (p.exemplo) return el("a", { class: "botao botao-claro", href: enderecoProduto(p), "aria-label": `${t.produto.verExemplo}: ${nome}` }, t.produto.verExemplo);
  return el("a", { class: "botao botao-claro", href: p.linkAfiliado, target: "_blank", rel: "sponsored nofollow noopener",
    "aria-label": t.produto.ofertaNome.replace("{nome}", () => nome).replace("{vendedor}", () => p.vendedor) }, t.produto.oferta);
}
function botaoGuardar(p, nome) {
  const b = el("button", { type: "button", class: "guardar" }, icone(ICONES.marcador));
  const mostrar = (sim) => { b.setAttribute("aria-pressed", String(sim)); b.setAttribute("aria-label", (sim ? t.produto.guardado : t.produto.guardar).replace("{nome}", () => nome)); };
  mostrar(guardados().includes(p.id));
  b.addEventListener("click", () => { mostrar(alternar(p.id)); document.dispatchEvent(new Event("guardados")); });
  return b;
}

function botaoVendedor(p) {
  if (p.exemplo) return el("span", { class: "botao botao-parado" }, t.produto.semLink);
  return el("a", {
    class: "botao", href: p.linkAfiliado, target: "_blank", rel: "sponsored nofollow noopener",
    "aria-label": t.produto.visitarNome.replace("{vendedor}", p.vendedor),
  }, t.produto.visitar);
}

const preco = (p) => p.preco === null
  ? el("p", { class: "preco preco-sem" }, t.produto.semPreco)
  : el("p", { class: "preco" }, precoPartes(p),
    (p.moeda !== "EUR" || p.exemplo) && " ", p.moeda !== "EUR" && el("small", {}, t.moeda.em.replace("{moeda}", nomeMoeda(p))), " ", p.exemplo && el("small", {}, t.demo.preco));

// Países em placas azuis, como nas matrículas. O nome completo vai para os leitores de ecrã.
const nomeMercado = (m) => (m === "EU" ? t.produto.todaUE : nomePais(m));
const placa = (m) => el("span", { class: "placa", "aria-hidden": "true" }, m === "EU" ? "UE" : m);
function paises(p, max = 3) {
  const resto = p.mercados.length - max;
  return el("p", { class: "paises" }, el("span", { class: "so-leitor" }, `${t.produto.mercados}: ${p.mercados.map(nomeMercado).join(", ")}`),
    p.mercados.slice(0, max).map(placa), resto > 0 && el("span", { class: "paises-mais", "aria-hidden": "true" }, t.produto.mais.replace("{n}", resto)));
}

// No cartão mostra só a etiqueta principal; na página do produto mostra todas.
const selos = (p, max = 3) => {
  const lista = selosDe(p).slice(0, max);
  return lista.length || p.exemplo ? el("p", { class: "selos" }, p.exemplo && el("span", { class: "selo" }, t.demo.selo),
    lista.map((s) => el("span", { class: "selo-" + s.tipo }, t.selos[s.tipo]))) : null;
};

// Se uma fotografia falhar, mostra um desenho em vez de um quadrado partido.
function foto(src, alt, extra = {}) {
  const img = el("img", { src, alt, width: 600, height: 600, ...extra });
  img.addEventListener("error", () => { img.src = "/imagens/sem-foto.svg"; if (alt) img.alt = t.produto.semFoto; }, { once: true });
  return img;
}

const verificado = (p) => p.exemplo ? t.demo.naoVenda
  : t.produto.verificado.replace("{data}", dataTexto(p.ultimaVerificacao));

function cartao(p) {
  const nome = traduzido(p.nome, idioma);
  return el("li", { class: "cartao" },
    el("div", { class: "cartao-topo" },
      el("a", { class: "cartao-foto", href: enderecoProduto(p), tabindex: "-1", "aria-hidden": "true" },
        foto(p.imagem, "", { loading: "lazy" }), selos(p, 1)),
      botaoGuardar(p, nome)),
    el("div", { class: "cartao-texto" },
      el("p", { class: "cartao-marca" }, t.categorias[p.categoria]),
      el("h3", {}, el("a", { href: enderecoProduto(p) }, nome)),
      el("p", { class: "cartao-resumo" }, resumoDe(p, idioma)),
      preco(p),
      el("p", { class: "cartao-marca" }, p.marca ?? p.vendedor),
      paises(p),
      el("p", { class: "cartao-data" }, verificado(p)),
      botaoOferta(p, nome),
      !p.exemplo && el("p", { class: "comercial" }, t.produto.comercial)));
}

// Recomendação: fotografia grande e a razão à vista.
function recomendacao(p) {
  const nome = traduzido(p.nome, idioma);
  return el("li", { class: "recomendacao" },
    el("a", { class: "cartao-foto", href: enderecoProduto(p), tabindex: "-1", "aria-hidden": "true" }, foto(p.imagem, "", { loading: "lazy" }), p.exemplo && selos(p, 0)),
    el("div", { class: "recomendacao-texto" },
      el("p", { class: "cartao-marca" }, p.marca ?? p.vendedor), el("h3", {}, el("a", { href: enderecoProduto(p) }, nome)),
      el("p", { class: "recomendacao-motivo" }, p.exemplo ? traduzido(p.descricao, idioma) : traduzido(p.recomendado.motivo, idioma)),
      preco(p), botaoOferta(p, nome), !p.exemplo && el("p", { class: "comercial" }, t.produto.comercial)));
}

const prateleira = (lista, classe = "") => el("ul", { class: "prateleira " + classe }, lista.map(cartao));
const vazio = (titulo, corpo, accao) =>
  el("div", { class: "vazio" }, el("h3", {}, titulo), el("p", {}, corpo), accao);

/* ---------- Páginas ---------- */
function paginaInicio(produtos) {
  // O 3D só é carregado aqui. Se falhar, ficam as imagens que já estão na página.
  import("/js/cena.js").then((c) => c.animar([...document.querySelectorAll("[data-modelo]")])).catch((e) => console.warn(e));
  $("#pesquisa-inicio").addEventListener("submit", (e) => {
    e.preventDefault();
    location.href = ir("/catalogo.html", { q: $("#q").value.trim() });
  });
  sugestoes(produtos);
  const lista = produtos.filter((p) => p.destaque).slice(0, 8);
  $("#destaques").replaceChildren(lista.length
    ? prateleira(lista)
    : produtos.length
      ? vazio(t.vazio.destaquesTitulo, t.vazio.destaquesTexto, el("a", { class: "botao", href: ir("/catalogo.html") }, t.vazio.verCatalogo))
      : vazio(t.vazio.catalogoTitulo, t.vazio.catalogoTexto));
  // Estas secções só aparecem quando há produtos que as justifiquem.
  const data = { popular: (p) => p.popular?.data ?? "", novo: (p) => p.adicionadoEm ?? "" };
  for (const [id, selo] of [["#populares", "popular"], ["#novidades", "novo"]]) {
    const l = produtos.filter((p) => temSelo(p, selo)).sort((a, b) => data[selo](b).localeCompare(data[selo](a))).slice(0, 8);
    if (!l.length) continue;
    $("[data-lista]", $(id)).replaceChildren(prateleira(l, "prateleira-corrida"));
    $(id).hidden = false;
  }
  const bons = produtos.filter((p) => temSelo(p, "recomendado")).slice(0, 2);
  if (bons.length) { $("[data-lista]", $("#recomendados")).replaceChildren(el("ul", { class: "recomendacoes" }, bons.map(recomendacao))); $("#recomendados").hidden = false; }
}

// Mostra produtos enquanto se escreve, na página inicial.
function sugestoes(produtos) {
  const campo = $("#q"), caixa = $("#sugestoes");
  const fechar = () => { caixa.hidden = true; };
  campo.addEventListener("input", () => {
    const q = campo.value.trim();
    if (q.length < 2 || !produtos.length) return fechar();
    const lista = filtrar(produtos, { q }, idioma, t.categorias);
    caixa.replaceChildren(...(lista.length
      ? [...lista.slice(0, 4).map((p) => el("a", { href: enderecoProduto(p) }, foto(p.imagem, "", { loading: "lazy" }), el("span", {}, traduzido(p.nome, idioma), p.exemplo && el("small", {}, t.demo.selo)), preco({ ...p, exemplo: false }))),
        el("a", { class: "sugestoes-todos", href: ir("/catalogo.html", { q }) }, t.pesquisa.todos)]
      : [el("p", {}, t.pesquisa.nenhum.replace("{palavra}", () => q))]));
    caixa.hidden = false;
  });
  campo.addEventListener("keydown", (e) => { if (e.key === "Escape") fechar(); });
  if (campo.value && document.activeElement === campo) campo.dispatchEvent(new Event("input")); // já tinha escrito antes de a página acabar de carregar
  campo.form.addEventListener("focusout", (e) => { if (!campo.form.contains(e.relatedTarget)) setTimeout(fechar, 150); });
}

function paginaPerfil(produtos) {
  const desenhar = () => {
    const lista = guardados().map((id) => produtos.find((p) => p.id === id)).filter(Boolean);
    $("#guardados").replaceChildren(lista.length ? prateleira(lista)
      : vazio(t.vazio.guardadosTitulo, t.vazio.guardadosTexto, el("a", { class: "botao", href: ir("/catalogo.html") }, t.vazio.explorar)));
    $("#apagar-guardados").hidden = !guardados().length;
  };
  $("#apagar-guardados").addEventListener("click", () => { apagar(); desenhar(); });
  document.addEventListener("guardados", desenhar);
  desenhar();
}

function paginaCatalogo(produtos) {
  const pedido = (nome, validos) => (validos.includes(params.get(nome)) ? params.get(nome) : "");
  const paisesOrdenados = paisesDe(produtos).sort((a, b) => nomePais(a).localeCompare(nomePais(b), idioma));
  const limpo = { q: "", categoria: "", faixa: "", pais: "", selo: "", ordem: "" };
  const estado = {
    q: (params.get("q") ?? "").slice(0, 100), categoria: pedido("categoria", CATEGORIAS), faixa: pedido("preco", Object.keys(FAIXAS)),
    pais: pedido("pais", paisesOrdenados), selo: pedido("selo", SELOS), ordem: pedido("ordem", ORDENS.slice(1)),
  };
  const campo = $("#q"), chips = $("#categorias"), detalhes = $("#mais-filtros");
  const botoes = ["", ...CATEGORIAS].map((c) => {
    const b = el("button", { type: "button", class: "chip" }, c ? t.categorias[c] : t.filtros.todas);
    b.addEventListener("click", () => mudar({ categoria: c }));
    chips.append(b);
    return [c, b];
  });
  const nomes = {
    faixa: t.faixas, pais: Object.fromEntries(paisesOrdenados.map((c) => [c, nomePais(c)])), selo: t.filtros.selecao, ordem: t.filtros.ordens,
  };
  const listas = {
    faixa: [t.filtros.qualquer, Object.keys(FAIXAS)], pais: [t.filtros.todosPaises, paisesOrdenados],
    selo: [t.filtros.todaSelecao, SELOS], ordem: [t.filtros.ordens.relevancia, ORDENS.slice(1)],
  };
  for (const [nome, [primeira, valores]] of Object.entries(listas)) {
    const s = $("#" + nome);
    s.append(el("option", { value: "" }, primeira), ...valores.map((v) => el("option", { value: v }, nomes[nome][v])));
    s.addEventListener("change", () => mudar({ [nome]: s.value }));
  }
  campo.value = estado.q;
  // No computador há espaço: os filtros ficam sempre abertos.
  const largo = matchMedia("(min-width: 720px)");
  const ajustar = () => { detalhes.open = largo.matches; };
  largo.addEventListener("change", ajustar); ajustar();
  // No telemóvel os filtros abrem numa folha que sobe do fundo.
  const fecharFolha = () => { if (!largo.matches && detalhes.open) { detalhes.open = false; $("summary", detalhes).focus({ preventScroll: true }); } };
  $("#fundo-filtros").addEventListener("click", fecharFolha); $("#ver-resultados").addEventListener("click", fecharFolha);
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") fecharFolha(); });
  if (location.hash === "#q") campo.focus();

  function mudar(novo) { Object.assign(estado, novo); if ("q" in novo && campo.value !== novo.q) campo.value = novo.q; desenhar(); }
  const limpar = () => { mudar(limpo); campo.focus({ preventScroll: true }); };
  campo.addEventListener("input", () => mudar({ q: campo.value }));
  $("#filtros").addEventListener("submit", (e) => { e.preventDefault(); campo.blur(); });
  $("#limpar").addEventListener("click", limpar);
  const botao = (texto, accao, attrs = { class: "botao" }) => { const b = el("button", { type: "button", ...attrs }, texto); b.addEventListener("click", accao); return b; };

  function semResultados() {
    if (!produtos.length) return vazio(t.vazio.catalogoTitulo, t.vazio.catalogoTexto);
    const sugestao = sugerir(produtos, estado.q, idioma, t.categorias);
    if (sugestao) return vazio(t.vazio.pesquisaTitulo, t.vazio.pesquisaTexto, botao(t.vazio.quisDizer.replace("{palavra}", sugestao), () => mudar({ ...limpo, q: sugestao })));
    if (estado.selo && !produtos.some((p) => temSelo(p, estado.selo)))
      return vazio(t.vazio[estado.selo + "Titulo"], t.vazio[estado.selo + "Texto"], botao(t.filtros.limpar, limpar));
    return vazio(t.vazio.pesquisaTitulo, t.vazio.pesquisaTexto, botao(t.filtros.limpar, limpar));
  }

  function desenhar() {
    const lista = filtrar(produtos, estado, idioma, t.categorias);
    for (const [c, b] of botoes) b.setAttribute("aria-pressed", String(c === estado.categoria));
    for (const nome of Object.keys(listas)) $("#" + nome).value = estado[nome];
    // Filtros escondidos no telemóvel ficam visíveis aqui, e retiram-se com um toque.
    const ligados = Object.keys(listas).filter((n) => estado[n]);
    $("#ativos").replaceChildren(...ligados.map((n) => el("li", {},
      botao(nomes[n][estado[n]], () => { mudar({ [n]: "" }); $("#contagem").focus({ preventScroll: true }); }, { class: "ativo", "aria-label": t.filtros.retirar.replace("{nome}", nomes[n][estado[n]]) }))));
    $("summary", detalhes).textContent = t.filtros.mais + (ligados.length ? ` (${ligados.length})` : "");
    $("#limpar").hidden = !(estado.q.trim() || estado.categoria || ligados.length);
    $("#nota-moeda").hidden = !(estado.faixa && produtos.some((p) => p.preco === null || p.moeda !== "EUR"));
    $("#contagem").textContent = produtos.length
      ? (lista.length === 1 ? t.filtros.um : t.filtros.varios.replace("{n}", lista.length)) : "";
    $("#ver-resultados").textContent = !lista.length ? t.filtros.verNenhum : lista.length === 1 ? t.filtros.verUm : t.filtros.verTodos.replace("{n}", lista.length);
    $("#resultados").replaceChildren(lista.length ? prateleira(lista) : semResultados());
    // Guarda os filtros no endereço: dá para partilhar e o botão "voltar" funciona.
    history.replaceState(null, "", ir("/catalogo.html", {
      q: estado.q.trim(), categoria: estado.categoria, preco: estado.faixa, pais: estado.pais, selo: estado.selo, ordem: estado.ordem,
    }));
    const atalhos = document.querySelectorAll(".barra-fundo a"), qual = estado.selo === "novo" ? 2 : 1;
    atalhos.forEach((a, i) => (i === qual ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current")));
  }
  desenhar();
}

// A justificação de cada etiqueta fica sempre à vista na página do produto.
function razoes(p) {
  const lista = selosDe(p);
  if (!lista.length) return null;
  return el("div", { class: "razoes" }, lista.map((s) => el("div", {}, el("h3", {}, t.porque[s.tipo]), el("p", {},
    p.exemplo ? t.porque.exemplo
      : s.tipo === "novo" ? t.porque.novoTexto.replace("{data}", dataTexto(s.data))
        : `${traduzido(s.motivo, idioma)} ${(s.fonte ? t.porque.fonte : t.porque.data).replace("{fonte}", () => s.fonte).replace("{data}", dataTexto(s.data))}`))));
}

function galeria(p, nome) {
  const fotos = [p.imagem, ...(p.galeria ?? [])], alt = traduzido(p.imagemAlt, idioma) || nome;
  if (fotos.length === 1) return el("div", { class: "ficha-foto" }, foto(fotos[0], alt));
  const pos = (i) => t.produto.foto.replace("{n}", i + 1).replace("{total}", fotos.length);
  const contador = el("p", { class: "galeria-posicao", "aria-hidden": "true" }, pos(0));
  const fita = el("ul", { class: "galeria", tabindex: "0", "aria-label": t.produto.fotos },
    fotos.map((f, i) => el("li", {}, foto(f, `${alt}. ${pos(i)}`, { loading: i ? "lazy" : null }))));
  fita.addEventListener("scroll", () => { contador.textContent = pos(Math.round(fita.scrollLeft / fita.clientWidth)); }, { passive: true });
  return el("div", { class: "ficha-foto" }, fita, contador);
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
      galeria(p, nome),
      el("div", { class: "ficha-etiqueta" },
        el("div", { class: "ficha-topo" }, selos(p) ?? el("span"), botaoGuardar(p, nome)),
        el("p", { class: "cartao-marca" }, p.marca ?? p.vendedor),
        el("h1", {}, nome),
        preco(p),
        precisaRever(p) && el("p", { class: "alerta" }, t.produto.antigo),
        el("div", { class: "compra" }, botaoVendedor(p)),
        el("p", { class: "comercial" }, p.exemplo ? t.demo.naoVenda : t.produto.comercialLongo, " ",
          el("a", { href: ir("/transparencia.html") }, t.produto.saberMais)),
        el("p", { class: "ficha-descricao" }, traduzido(p.descricao, idioma)),
        el("dl", { class: "dados" },
          p.marca && linha(t.produto.marca, p.marca),
          linha(t.produto.vendedor, p.vendedor),
          linha(t.produto.mercados, el("ul", { class: "paises-lista" }, p.mercados.map((m) => el("li", {}, placa(m), " ", nomeMercado(m))))),
          linha(t.produto.categoria, t.categorias[p.categoria]),
          !p.exemplo && linha(t.produto.ultima, dataTexto(p.ultimaVerificacao))),
        razoes(p),
        !p.exemplo && el("p", { class: "credito" }, t.produto.imagem.replace("{origem}", () => p.imagemOrigem)))));
  const outros = produtos.filter((x) => x !== p && x.categoria === p.categoria).slice(0, 4);
  if (outros.length) alvo.append(el("section", { class: "relacionados" },
    el("h2", {}, t.produto.relacionados.replace("{categoria}", t.categorias[p.categoria])), prateleira(outros, "prateleira-corrida")));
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
  const comProdutos = { inicio: paginaInicio, catalogo: paginaCatalogo, produto: paginaProduto, perfil: paginaPerfil }[pagina];
  if (!comProdutos) return;
  let produtos;
  try {
    // Só saem links para domínios da lista de vendedores autorizados.
    const vendedores = demo ? [] : await lerJson("/dados/vendedores.json"), dominios = dominiosAutorizados(vendedores);
    produtos = demo
      ? (await lerJson("/dados/exemplos.json")).filter((p) => p.exemplo === true && !problemas(p).length)
      : (await lerJson("/dados/produtos.json")).filter((p) => podeAparecer(p, new Date(), dominios)).map((p) => comPrecoPermitido(p, vendedores));
  } catch (erro) {
    console.error(erro);
    $("[data-produtos]").replaceChildren(vazio(t.vazio.erroTitulo, t.vazio.erroTexto));
    return;
  }
  comProdutos(produtos);
}
arrancar();
