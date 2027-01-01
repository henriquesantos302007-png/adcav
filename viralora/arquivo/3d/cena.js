// CENA: ilumina os modelos e deixa rodá-los com o dedo.
// Um só motor desenha todos os objetos. Só trabalha quando algo mexe, para poupar bateria.
import { MODELOS } from "/js/modelos.js";

const VERT = `#version 300 es
layout(location=0) in vec3 p; layout(location=1) in vec3 n; layout(location=2) in vec3 c; layout(location=3) in vec3 m;
uniform mat4 vista, luz; uniform float giro; out vec3 P, N, C, M; out vec4 L;
vec3 roda(vec3 v){ float a=cos(giro), b=sin(giro); return vec3(v.x*a+v.z*b, v.y, -v.x*b+v.z*a); }
void main(){ P=roda(p); N=roda(n); C=c; M=m; L=luz*vec4(P,1.); gl_Position=vista*vec4(P,1.); }`;
const FRAG = `#version 300 es
precision highp float; precision highp sampler2DShadow;
in vec3 P, N, C, M; in vec4 L; uniform vec3 olho;
// barro: todas as cores passam a branco mate, como uma escultura.
 uniform sampler2DShadow sombras; uniform float chao, barro; out vec4 cor;
const vec3 SOL=vec3(-.42,.78,.47);
float sombra(float raio){ vec3 q=L.xyz/L.w*.5+.5; float s=0., a=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)*6.283;
  for(int i=0;i<24;i++){ float r=sqrt((float(i)+.5)/24.), t=a+float(i)*2.39996; s+=texture(sombras,vec3(q.xy+vec2(cos(t),sin(t))*r*raio,q.z-.004)); } return s/24.; }
// Estúdio imaginário: teto claro, um painel de luz à esquerda e uma faixa à direita.
vec3 estudio(vec3 d,float r){ float b=.04+r*.55; float y=smoothstep(-.4-r,1.,d.y); vec3 s=mix(vec3(.34,.35,.38),vec3(.95,.97,1.),y);
  float painel=smoothstep(-b,b,.34-abs(dot(d,normalize(vec3(.75,0.,.66)))+.12))*smoothstep(-b,b,d.y-.12)*smoothstep(-b,b,.93-d.y)*step(0.,-d.x*.66+d.z*.75+.4);
  float faixa=smoothstep(-b,b,.1-abs(d.z-.2))*smoothstep(0.,.3+b,d.x)*smoothstep(-b,b,.8-abs(d.y-.2));
  return s*.62+vec3(3.2,3.15,3.)*painel/(1.+r*3.)+vec3(1.5,1.6,1.8)*faixa/(1.+r*3.); }
void main(){ vec3 C=mix(C,vec3(.7,.71,.74),barro), M=mix(M,vec3(.58,0.,0.),barro);
  if(chao>.5){ float d=(1.-sombra(.05))*.34; float l=length(P.xz*vec2(1.,1.25)); d*=(1.-smoothstep(1.1,2.1,l))*(1.-smoothstep(.8,1.24,abs(P.x))); cor=vec4(.05*d,.07*d,.13*d,d); return; }
  vec3 n=normalize(N), v=normalize(olho-P); if(dot(n,v)<0.) n=-n;
  float nl=max(dot(n,SOL),0.), s=sombra(.016), nv=max(dot(n,v),.02), r=M.x, a=r*r;
  float perto=mix(.5,1.,smoothstep(-.02,.45,P.y+max(n.y,0.)*.5));
  vec3 ceu=mix(vec3(.3,.31,.34),vec3(.74,.77,.82),n.y*.5+.5)*perto;
  vec3 f0=mix(vec3(.04),C,M.y), f=f0+(max(vec3(1.-r),f0)-f0)*pow(1.-nv,5.);
  vec3 h=normalize(SOL+v); float nh=max(dot(n,h),0.), q=nh*nh*(a*a-1.)+1.;
  float brilho=min(a*a/(3.1416*q*q),6.)*nl*s*.28;
  vec3 x=C*(1.-M.y)*(ceu+vec3(1.02,1.,.96)*nl*s*.92)+estudio(reflect(-v,n),r)*f*mix(.55,1.,perto)*mix(.7,1.,s)*(1.-.55*r)+f0*brilho*3.+C*M.z*vec3(1.,.86,.66);
  x=x*(1.+x*.12)/(1.+x*.34); cor=vec4(pow(clamp(x,0.,1.),vec3(1./2.2)),1.); }`;

const mult = (a, b) => { const o = new Float32Array(16); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) for (let k = 0; k < 4; k++) o[j * 4 + i] += a[k * 4 + i] * b[j * 4 + k]; return o; };
const menos = (a, b) => a.map((x, i) => x - b[i]), prod = (a, b) => a.reduce((s, x, i) => s + x * b[i], 0);
const cruz = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], uni = (a) => a.map((x) => x / Math.hypot(...a));
function olhar(de, para) { const z = uni(menos(de, para)), x = uni(cruz([0, 1, 0], z)), y = cruz(z, x); return [x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -prod(x, de), -prod(y, de), -prod(z, de), 1]; }
const orto = (l, n, f) => [1 / l, 0, 0, 0, 0, 1 / l, 0, 0, 0, 0, -2 / (f - n), 0, 0, 0, -(f + n) / (f - n), 1];
const persp = (fov, asp, n, f) => { const t = 1 / Math.tan(fov / 2); return [t / asp, 0, 0, 0, 0, t, 0, 0, 0, 0, (f + n) / (n - f), -1, 0, 0, (2 * f * n) / (n - f), 0]; };

export function criarMotor() {
  const tela = document.createElement("canvas");
  const gl = tela.getContext("webgl2", { alpha: true, antialias: true, premultipliedAlpha: true, preserveDrawingBuffer: true });
  if (!gl) return null;
  const prog = gl.createProgram();
  for (const [tipo, txt] of [[gl.VERTEX_SHADER, VERT], [gl.FRAGMENT_SHADER, FRAG]]) { const s = gl.createShader(tipo); gl.shaderSource(s, txt); gl.compileShader(s); gl.attachShader(prog, s); }
  gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) { console.warn(gl.getProgramInfoLog(prog)); return null; }
  gl.useProgram(prog);
  const u = Object.fromEntries(["vista", "luz", "giro", "olho", "chao", "barro"].map((n) => [n, gl.getUniformLocation(prog, n)]));

  const T = 1024, tex = gl.createTexture(), fb = gl.createFramebuffer();
  gl.bindTexture(gl.TEXTURE_2D, tex);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.DEPTH_COMPONENT24, T, T, 0, gl.DEPTH_COMPONENT, gl.UNSIGNED_INT, null);
  for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE], [gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
  gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
  gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, tex, 0);
  gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE);
  const vazia = gl.createTexture(); // ao desenhar as sombras não se pode ler a própria textura das sombras
  gl.bindTexture(gl.TEXTURE_2D, vazia); gl.texImage2D(gl.TEXTURE_2D, 0, gl.DEPTH_COMPONENT24, 1, 1, 0, gl.DEPTH_COMPONENT, gl.UNSIGNED_INT, null);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE);

  function carregar(partes) {
    const v = [], ind = []; let base = 0;
    for (const { pos, nor, ind: i, mat } of partes.flat(3)) {
      pos.forEach((p, k) => v.push(...p, ...nor[k], ...mat.c, mat.r, mat.metal ?? 0, mat.luz ?? 0));
      for (const x of i) ind.push(x + base);
      base += pos.length;
    }
    const vao = gl.createVertexArray(); gl.bindVertexArray(vao);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(ind), gl.STATIC_DRAW);
    for (let k = 0; k < 4; k++) { gl.enableVertexAttribArray(k); gl.vertexAttribPointer(k, 3, gl.FLOAT, false, 48, k * 12); }
    return { vao, n: ind.length };
  }
  const feitos = new Map(), obter = (nome) => { if (!feitos.has(nome)) feitos.set(nome, carregar(MODELOS[nome]())); return feitos.get(nome); };
  const m = { c: [1, 1, 1], r: 1 }, chao = carregar([{ pos: [[-4, 0, -4], [4, 0, -4], [-4, 0, 4], [4, 0, 4]], nor: Array(4).fill([0, 1, 0]), ind: [0, 2, 1, 1, 2, 3], mat: m }]);
  const luz = mult(orto(2.1, 1, 12), olhar([-2.9, 6.2, 3.25], [0, 0.8, 0]));
  gl.enable(gl.DEPTH_TEST); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);

  // Desenha um objeto virado para "giro" num quadro de w por h.
  return function desenhar(nome, giro, w, h, barro = false) {
    if (gl.isContextLost()) return null;
    if (tela.width !== w || tela.height !== h) { tela.width = w; tela.height = h; }
    const o = obter(nome), olho = [0, 2.75, 9.6], pinta = (x) => { gl.bindVertexArray(x.vao); gl.drawElements(gl.TRIANGLES, x.n, gl.UNSIGNED_INT, 0); };
    gl.uniform1f(u.barro, barro ? 1 : 0); gl.uniform1f(u.giro, giro); gl.uniformMatrix4fv(u.luz, false, luz); gl.uniform1f(u.chao, 0);
    gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.bindTexture(gl.TEXTURE_2D, vazia); gl.viewport(0, 0, T, T); gl.clear(gl.DEPTH_BUFFER_BIT);
    gl.uniformMatrix4fv(u.vista, false, luz); pinta(o);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.bindTexture(gl.TEXTURE_2D, tex); gl.viewport(0, 0, w, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    const asp = w / h, fov = 2 * Math.atan(Math.tan(0.132) * Math.max(1, 0.94 / asp));
    gl.uniformMatrix4fv(u.vista, false, mult(persp(fov, asp, 4, 20), olhar(olho, [0, 0.83, 0]))); gl.uniform3fv(u.olho, olho);
    pinta(o);
    gl.enable(gl.BLEND); gl.uniform1f(u.giro, 0); gl.uniform1f(u.chao, 1); pinta(chao); gl.disable(gl.BLEND);
    return tela;
  };
}

// Liga o 3D aos elementos com data-modelo. Se não for possível, ficam as imagens normais.
export function animar(elementos) {
  const motor = criarMotor();
  if (!motor) return;
  const quieto = matchMedia("(prefers-reduced-motion: reduce)").matches, arranque = performance.now();
  const objetos = elementos.map((zona, i) => {
    const tela = document.createElement("canvas"); tela.setAttribute("aria-hidden", "true");
    const o = { zona, tela, nome: zona.dataset.modelo, repouso: Number(zona.dataset.giro ?? -0.5), extra: 0, vel: 0, atraso: i * 110, pronto: false, visivel: true };
    let x0 = null, andou = 0;
    zona.addEventListener("pointerdown", (e) => { x0 = e.clientX; andou = 0; o.vel = 0; });
    zona.addEventListener("pointermove", (e) => {
      if (x0 === null) return;
      const d = e.clientX - x0; x0 = e.clientX; andou += Math.abs(d); o.vel = d * 0.014; o.extra += o.vel;
      if (andou > 8 && !zona.hasPointerCapture(e.pointerId)) zona.setPointerCapture(e.pointerId);
      pedir();
    });
    const largar = () => { x0 = null; pedir(); };
    zona.addEventListener("pointerup", largar); zona.addEventListener("pointercancel", largar); zona.addEventListener("lostpointercapture", largar);
    zona.addEventListener("dragstart", (e) => e.preventDefault());
    // Rodar não é o mesmo que tocar: depois de arrastar, o link não abre.
    (zona.closest("a") ?? zona).addEventListener("click", (e) => { if (andou > 8) { e.preventDefault(); andou = 0; } });
    o.preso = () => x0 !== null;
    return o;
  });
  let marcado = 0;
  const pedir = () => { marcado ||= requestAnimationFrame(quadro); };
  function quadro(agora) {
    marcado = 0; let continua = false;
    for (const o of objetos) {
      if (!o.visivel) continue;
      if (!o.preso() && Math.abs(o.vel) > 0.0006) { o.extra += o.vel; o.vel *= 0.94; continua = true; }
      const t = quieto ? 1 : Math.min(1, Math.max(0, (agora - arranque - o.atraso) / 1500)), suave = 1 - (1 - t) ** 4;
      if (t < 1) continua = true;
      const r = o.zona.getBoundingClientRect();
      const giro = o.repouso + o.extra - (1 - suave) * 2.4 + (quieto ? 0 : (r.top - innerHeight / 2) * -0.0016);
      const dpr = Math.min(devicePixelRatio || 1, 2), w = Math.round(r.width * dpr), h = Math.round(r.height * dpr);
      if (!w || !h) continue;
      const img = motor(o.nome, giro, w, h, "barro" in o.zona.dataset);
      if (!img) { o.tela.remove(); o.zona.classList.remove("viva"); continue; } // o telemóvel desligou o 3D: volta a imagem
      if (o.tela.width !== w || o.tela.height !== h) { o.tela.width = w; o.tela.height = h; }
      const c = o.tela.getContext("2d"); c.clearRect(0, 0, w, h); c.drawImage(img, 0, 0);
      if (!o.pronto) { o.pronto = true; o.zona.append(o.tela); o.zona.classList.add("viva"); }
    }
    if (continua) pedir();
  }
  const vigia = new IntersectionObserver((l) => { for (const e of l) objetos.find((o) => o.zona === e.target).visivel = e.isIntersecting; pedir(); });
  objetos.forEach((o) => vigia.observe(o.zona));
  new ResizeObserver(pedir).observe(document.body);
  if (!quieto) addEventListener("scroll", pedir, { passive: true });
  pedir();
}
