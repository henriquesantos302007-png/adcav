// MODELOS: a forma de cada objeto 3D, feita só com contas. Não há ficheiros nem bibliotecas de fora.
const TAU = Math.PI * 2;
const norma = (v) => { const l = Math.hypot(...v) || 1; return v.map((x) => x / l); };

// Cores em luz linear: [vermelho, verde, azul], brilho (0 espelho, 1 mate), metal, luz própria.
const AZUL = { c: [0.008, 0.045, 0.62], r: 0.3 }, AZUL_MATE = { c: [0.012, 0.055, 0.58], r: 0.62 };
const PRETO = { c: [0.012, 0.012, 0.014], r: 0.42 }, PRETO_MATE = { c: [0.018, 0.018, 0.02], r: 0.75 };
const BRANCO = { c: [0.84, 0.85, 0.86], r: 0.38 }, OPALA = { c: [0.66, 0.655, 0.63], r: 0.34, luz: 0.1 }, ACO = { c: [0.55, 0.56, 0.58], r: 0.28, metal: 1 };

// Uma superfície é uma grelha de pontos; "i" e "j" percorrem-na.
function grelha(n, m, ponto, mat) {
  const pos = [], nor = [], ind = [];
  for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) { const [p, v] = ponto(i, j); pos.push(p); nor.push(v); }
  for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const a = i * (m + 1) + j, b = a + m + 1; ind.push(a, b, a + 1, a + 1, b, b + 1); }
  return { pos, nor, ind, mat };
}

// Arredonda os cantos de um contorno: cada ponto é [raio, altura, arredondamento].
function contorno(pontos) {
  const s = [];
  pontos.forEach(([x, y, r = 0], i) => {
    const a = pontos[i - 1], b = pontos[i + 1];
    if (!r || !a || !b) return s.push([x, y]);
    const para = (q) => { const d = Math.hypot(q[0] - x, q[1] - y), k = Math.min(r / d, 0.5); return [x + (q[0] - x) * k, y + (q[1] - y) * k]; };
    const p = para(a), q = para(b);
    for (let t = 0; t <= 1.001; t += 0.125) s.push([0, 1].map((k) => (1 - t) ** 2 * p[k] + 2 * t * (1 - t) * [x, y][k] + t * t * q[k]));
  });
  return s;
}

// Torno: roda um contorno à volta do eixo, como um oleiro.
function torno(pontos, mat, voltas = 72) {
  const p = contorno(pontos);
  const normais = p.map((_, i) => {
    let x = 0, y = 0;
    for (const [a, b] of [[i - 1, i], [i, i + 1]]) if (p[a] && p[b]) { x += p[b][1] - p[a][1]; y -= p[b][0] - p[a][0]; }
    return norma([x, y]);
  });
  return grelha(p.length - 1, voltas, (i, j) => {
    const a = (j / voltas) * TAU, c = Math.cos(a), s = Math.sin(a), [r, y] = p[i], [nr, ny] = normais[i];
    return [[r * c, y, r * s], [nr * c, ny, nr * s]];
  }, mat);
}

// Tubo: uma espessura à volta de um caminho.
function tubo(caminho, raio, mat, lados = 20) {
  const n = caminho.length - 1, dir = (i) => norma([0, 1, 2].map((k) => caminho[Math.min(i + 1, n)][k] - caminho[Math.max(i - 1, 0)][k]));
  const cruz = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  let u = norma(cruz(dir(0), Math.abs(dir(0)[2]) < 0.9 ? [0, 0, 1] : [1, 0, 0]));
  const eixos = caminho.map((_, i) => { const d = dir(i), v = norma(cruz(d, u)); u = norma(cruz(v, d)); return [u, v]; });
  return grelha(n, lados, (i, j) => {
    const a = (j / lados) * TAU, [e, f] = eixos[i], v = [0, 1, 2].map((k) => e[k] * Math.cos(a) + f[k] * Math.sin(a));
    return [caminho[i].map((x, k) => x + v[k] * raio), v];
  }, mat);
}
const arco = (cx, cy, rx, ry, a0, a1, n = 48) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + ((a1 - a0) * i) / n; return [cx + rx * Math.cos(a), cy + ry * Math.sin(a), 0]; });

// Caixa com todos os cantos redondos.
function caixa(w, h, d, r, mat) {
  const eixo = (t) => { const m = t / 2 - r, c = Array.from({ length: 7 }, (_, i) => r * Math.tan((i / 6) * (Math.PI / 4))); return [...c.map((x) => [-m, -x]).reverse(), ...c.map((x) => [m, x])]; };
  const t = [w, h, d], partes = [];
  for (let k = 0; k < 3; k++) for (const s of [1, -1]) {
    const a = (k + 1) % 3, b = (k + 2) % 3, A = eixo(t[a]), B = eixo(t[b]);
    partes.push(grelha(A.length - 1, B.length - 1, (i, j) => {
      const v = []; v[k] = s * r; v[a] = A[i][1]; v[b] = B[j][1]; const n = norma(v), p = [];
      p[k] = s * (t[k] / 2 - r) + n[k] * r; p[a] = A[i][0] + n[a] * r; p[b] = B[j][0] + n[b] * r; return [p, n];
    }, mat));
  }
  return partes;
}

// Muda de sítio, roda e estica.
function por(parte, { x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, e = [1, 1, 1] }) {
  if (Array.isArray(parte)) return parte.map((p) => por(p, { x, y, z, rx, ry, rz, e }));
  const roda = ([a, b, c]) => {
    [b, c] = [b * Math.cos(rx) - c * Math.sin(rx), b * Math.sin(rx) + c * Math.cos(rx)];
    [a, c] = [a * Math.cos(ry) + c * Math.sin(ry), -a * Math.sin(ry) + c * Math.cos(ry)];
    return [a * Math.cos(rz) - b * Math.sin(rz), a * Math.sin(rz) + b * Math.cos(rz), c];
  };
  return { ...parte,
    pos: parte.pos.map((p) => { const q = roda(p.map((v, k) => v * e[k])); return [q[0] + x, q[1] + y, q[2] + z]; }),
    nor: parte.nor.map((n) => norma(roda(n.map((v, k) => v / e[k])))) };
}
const P = Math.PI;

export const MODELOS = {
  candeeiro: () => [
    torno([[0, 0], [0.5, 0, 0.03], [0.5, 0.07, 0.05], [0.17, 0.17, 0.16], [0.13, 0.6, 0.2], [0.17, 1.2], [0, 1.2]], PRETO),
    torno([[0, 1.1], [0.74, 1.05, 0.03], [0.8, 1.02, 0.03], ...Array.from({ length: 33 }, (_, i) => { const a = (i / 32) * (P / 2); return [0.84 * Math.cos(a), 1.06 + 0.74 * Math.sin(a)]; })], OPALA, 96),
  ],
  auscultadores: () => {
    const haste = [[0.8, 0.5, 0], [0.8, 0.7, 0], ...arco(0, 0.86, 0.8, 0.82, 0, P), [-0.8, 0.7, 0], [-0.8, 0.5, 0]];
    const lado = (s) => [
      por(torno([[0, 0], [0.4, 0, 0.05], [0.42, 0.15, 0.13], [0.2, 0.22, 0.05], [0, 0.22]], AZUL), { x: s * 0.72, y: 0.52, rz: -s * P / 2, e: [1.22, 1, 0.98] }),
      por(torno([[0.16, 0.02], [0.16, -0.16, 0.08], [0.42, -0.16, 0.1], [0.42, 0.03, 0.06], [0.3, 0.03]], PRETO_MATE), { x: s * 0.72, y: 0.52, rz: -s * P / 2, e: [1.22, 1, 0.98] }),
    ];
    return [por(tubo(haste, 0.042, PRETO), { e: [1, 1, 2.1] }), por(tubo(arco(0, 0.86, 0.735, 0.755, 0.55, P - 0.55), 0.06, PRETO_MATE), { e: [1, 1, 2] }), ...lado(1), ...lado(-1)];
  },
  garrafa: () => [
    torno([[0, 0], [0.38, 0, 0.05], [0.39, 1.22, 0.24], [0.25, 1.46, 0.1], [0.25, 1.52], [0, 1.52]], AZUL_MATE),
    torno([[0, 1.5], [0.29, 1.5, 0.02], [0.29, 1.76, 0.06], [0, 1.77]], PRETO),
    por(tubo(arco(0, 1.74, 0.2, 0.2, 0, P), 0.036, PRETO), { e: [1, 1, 1.5] }),
  ],
  kettlebell: () => [
    torno([[0, 0], [0.38, 0, 0.06], ...Array.from({ length: 45 }, (_, i) => { const a = -0.85 + (i / 44) * 2.2; return [0.64 * Math.cos(a), 0.52 + 0.6 * Math.sin(a)]; }), [0, 1.11]], PRETO_MATE),
    tubo([[-0.3, 0.9, 0], [-0.38, 1.1, 0], ...arco(0, 1.34, 0.44, 0.36, P + 0.35, -0.35, 40), [0.38, 1.1, 0], [0.3, 0.9, 0]], 0.095, AZUL, 28),
  ],
  halteres: () => {
    const um = [torno([[0, -0.5], [0.075, -0.5], [0.095, 0, 0.3], [0.075, 0.5], [0, 0.5]], ACO),
      ...[1, -1].map((s) => por(torno([[0, 0], [0.34, 0, 0.06], [0.34, 0.36, 0.09], [0.16, 0.38, 0.02], [0, 0.38]], AZUL_MATE), { y: s * 0.38, rx: s < 0 ? P : 0 }))].map((p) => por(p, { rz: P / 2 }));
    return [...por(um, { y: 0.34, z: -0.38, ry: 0.15 }), ...por(um, { y: 0.34, z: 0.42, ry: -0.3 })];
  },
  carregador: () => [
    ...por(caixa(0.95, 1.3, 0.72, 0.16, BRANCO), { y: 0.65 }),
    ...[0.95, 0.66, 0.37].flatMap((y, i) => por(caixa(0.34, 0.13, 0.05, 0.024, i ? PRETO : AZUL), { y, z: 0.348 })),
  ],
  caneca: () => [
    torno([[0, 0], [0.46, 0, 0.07], [0.5, 1.0, 0.03], [0.45, 1.0, 0.03], [0.42, 0.1, 0.06], [0, 0.1]], AZUL, 96),
    por(tubo(arco(0, 0, 0.3, 0.34, P / 2, -P / 2), 0.062, AZUL), { x: 0.46, y: 0.53, e: [1, 1, 1.25] }),
  ],
  mochila: () => [
    ...por(caixa(1.1, 1.5, 0.52, 0.24, PRETO_MATE), { y: 0.75 }),
    ...por(caixa(0.86, 0.66, 0.24, 0.1, AZUL_MATE), { y: 0.42, z: 0.28 }),
    tubo(arco(0, 1.46, 0.17, 0.2, 0, P), 0.035, PRETO_MATE),
    por(tubo(arco(0, 0, 0.4, 0.17, 0.1, P - 0.1), 0.014, ACO), { y: 1.05, z: 0.262 }),
    por(tubo([[-0.33, 0, 0], [0, 0, 0], [0.33, 0, 0]], 0.014, ACO), { y: 0.62, z: 0.405 }),
  ],
  tapete: () => {
    const topo = Array.from({ length: 7 }, (_, i) => [[0.36 - i * 0.05, 1.5, 0.012], [0.335 - i * 0.05, 1.462, 0.008]]).flat();
    return [torno([[0, 0], [0.37, 0, 0.03], ...topo, [0, 1.462]], AZUL_MATE), ...[0.42, 1.08].map((y) => torno([[0.36, y - 0.06], [0.39, y - 0.06, 0.01], [0.39, y + 0.06, 0.01], [0.36, y + 0.06]], PRETO_MATE))];
  },
};
