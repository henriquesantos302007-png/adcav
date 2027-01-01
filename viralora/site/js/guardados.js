// GUARDADOS: os produtos que o visitante marcou. Ficam só no dispositivo dele; nada é enviado.
// Só guarda códigos de produtos. É o único ficheiro do site com autorização para guardar algo.
const CHAVE = "viralora-guardados", VALIDO = /^[a-z0-9-]{1,80}$/;
export function guardados() {
  try {
    const l = JSON.parse(localStorage.getItem(CHAVE) ?? "[]");
    return Array.isArray(l) ? l.filter((x) => typeof x === "string" && VALIDO.test(x)).slice(0, 200) : [];
  } catch { return []; } // navegação privada ou dados estragados: começa vazio
}
function escrever(l) { try { l.length ? localStorage.setItem(CHAVE, JSON.stringify(l)) : localStorage.removeItem(CHAVE); return true; } catch { return false; } }
// Devolve true se o produto ficou guardado.
export function alternar(id) {
  const l = guardados(), tem = l.includes(id);
  return escrever(tem ? l.filter((x) => x !== id) : [id, ...l]) ? !tem : tem;
}
export const apagar = () => escrever([]);
