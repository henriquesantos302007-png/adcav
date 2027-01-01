// FOTOGRAFIA: prepara uma imagem no próprio telemóvel. Nada é enviado para a internet.
// Ao redesenhar a imagem, desaparecem os dados escondidos (GPS, modelo do telemóvel, data).
import { criarId } from "../site/js/nucleo.js";

const $ = (id) => document.getElementById(id);
const tela = $("amostra"), LADO = 1200;
let imagem = null, pedido = 0;
const estado = (t) => { $("estado-foto").textContent = t; };

function desenhar() {
  if (!imagem) return;
  const c = tela.getContext("2d"), { width: w, height: h } = imagem;
  const escala = $("encaixe").value === "cortar" ? LADO / Math.min(w, h) : LADO / Math.max(w, h);
  c.fillStyle = "#fff"; c.fillRect(0, 0, LADO, LADO);
  c.imageSmoothingQuality = "high";
  c.drawImage(imagem, (LADO - w * escala) / 2, (LADO - h * escala) / 2, w * escala, h * escala);
}

$("encaixe").addEventListener("change", desenhar);
$("ficheiro").addEventListener("change", async () => {
  const f = $("ficheiro").files[0], meu = ++pedido;
  imagem = null; tela.hidden = true; $("guardar-foto").disabled = true; estado("");
  if (!f) return;
  if (!/^image\/(jpeg|png|webp|avif)$/.test(f.type) || f.size > 30e6) return estado("Escolhe uma fotografia JPG, PNG, WEBP ou AVIF com menos de 30 MB.");
  try {
    const lida = await createImageBitmap(f);
    if (meu !== pedido) return;
    imagem = lida;
  } catch { return estado("Não foi possível abrir esta fotografia. Experimenta outra."); }
  if (!$("nome-foto").value) $("nome-foto").value = criarId($("nome").value || f.name.replace(/\.\w+$/, "")) || "fotografia";
  desenhar(); tela.hidden = false; $("guardar-foto").disabled = false;
  if (Math.max(imagem.width, imagem.height) < 600) estado("Atenção: esta fotografia é pequena e pode ficar desfocada.");
});

$("guardar-foto").addEventListener("click", async () => {
  const gerar = (tipo) => new Promise((ok) => tela.toBlob(ok, tipo, 0.85));
  let b = await gerar("image/webp");
  if (b?.type !== "image/webp") b = await gerar("image/jpeg"); // navegadores sem WEBP
  if (!b) return estado("Não foi possível guardar a fotografia.");
  const nome = `${criarId($("nome-foto").value) || "fotografia"}.${b.type === "image/webp" ? "webp" : "jpg"}`;
  const url = URL.createObjectURL(b);
  Object.assign(document.createElement("a"), { href: url, download: nome }).click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  $("nome-foto").value = nome.replace(/\.\w+$/, "");
  if (!$("imagem").value) $("imagem").value = nome;
  estado(`Guardada como ${nome} (${Math.round(b.size / 1024)} KB). Escreve este nome na ficha e envia o ficheiro ao Claude.`);
});
