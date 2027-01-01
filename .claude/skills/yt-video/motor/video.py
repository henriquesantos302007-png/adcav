#!/usr/bin/env python3
"""Monta o Short (2D, 3D ou realista). Uso: video.py texto|voz|tempo|provas|capa|render|revisar <pasta>

A pasta tem roteiro.json e cenas.js (formato em ../formato.md). Ordem: texto, voz, tempo, provas, capa, render, revisar.
"""
import difflib, hashlib, json, os, re, shutil, subprocess, sys, unicodedata, wave
from pathlib import Path

AQUI = Path(__file__).resolve().parent
NODE_ENV = dict(os.environ)
SR = 48000


def sh(*a, **k):
    return subprocess.run([str(x) for x in a], check=True, **k)


def limpo(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]", "", s)


def palavras(fala):
    """Palavras que aparecem na legenda: sem <short pause> e afins."""
    return [p for p in re.sub(r"<[^>]*>", " ", fala).split() if limpo(p)]


def texto(d, r):
    import texto as tx
    conferir_sons(r)
    achados, tem_post = tx.conferir(d, r)
    print("\n".join("TROCAR  " + a for a in achados) or "nenhuma frase pronta encontrada")
    if not tem_post:
        print("AVISO: falta post.json (título, capa, descrição, comentário): só o roteiro foi conferido")
    sys.exit(1 if achados else 0)


def voz(d, r):
    """Roteiro inteiro em UMA chamada: o plano grátis do Google só faz 10 por dia."""
    texto = " <short pause> ".join(c["fala"] for c in r["cenas"])
    marca = hashlib.sha1(json.dumps([texto, r["voz"], r.get("estilo")]).encode()).hexdigest()
    if (d / "voz.wav").exists() and (d / ".voz").exists() and (d / ".voz").read_text() == marca:
        return print("voz.wav já corresponde ao roteiro: nada foi gasto")
    sys.path[:0] = [str(AQUI), str(AQUI.parents[2] / "voz-google")]  # no arquivo avulso, gerar.py vem em motor/
    import gerar
    p, dados = gerar.falar({"voz": r["voz"], "texto": texto, "estilo": r.get("estilo", "")})
    with wave.open(str(d / "voz.wav"), "wb") as w:
        w.setparams(p); w.writeframes(dados)
    (d / ".voz").write_text(marca)
    print(f"voz.wav: {len(dados) / p.framerate / p.sampwidth / p.nchannels:.1f} s")


def pcm(arq, sr):
    import numpy as np
    b = sh("ffmpeg", "-v", "error", "-i", arq, "-f", "f32le", "-ac", "1", "-ar", sr, "-", capture_output=True).stdout
    return np.frombuffer(b, np.float32)


def blocos(ps, maximo=24):
    """Legendas de até 24 letras, sem deixar palavra sozinha no fim da frase."""
    def parte(f, lim):
        out = [[f[0]]]
        for p in f[1:]:
            if len(" ".join(x["w"] for x in out[-1] + [p])) > lim:
                out.append([])
            out[-1].append(p)
        return out
    frases = [[]]
    for p in ps:
        frases[-1].append(p)
        if re.search(r"[.!?:]$", p["w"]):
            frases.append([])
    out = []
    for f in filter(None, frases):
        n = len(parte(f, maximo))
        out += next(x for x in (parte(f, k) for k in range(1, maximo + 1)) if len(x) <= n)
    return out


def volume(a):
    """Força da voz em cada quadro (30 por segundo), para a boca acompanhar."""
    import numpy as np
    q = a[:len(a) // 533 * 533].reshape(-1, 533)  # 16000 / 30
    v = np.sqrt((q ** 2).mean(1)); v = np.convolve(v, [.25, .5, .25], "same")
    return [round(float(x), 2) for x in np.clip(v / max(np.percentile(v, 92), 1e-6), 0, 1)]


def tempo(d, r):
    os.environ.setdefault("HF_HUB_DISABLE_XET", "1")  # o outro modo de baixar trava neste ambiente
    from faster_whisper import WhisperModel
    a = pcm(d / "voz.wav", 16000)
    segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(a, language="pt", word_timestamps=True)
    ouv = [w for s in segs for w in s.words if limpo(w.word)]
    rot = [(i, p) for i, c in enumerate(r["cenas"]) for p in palavras(c["fala"])]
    A, B = [limpo(p) for _, p in rot], [limpo(w.word) for w in ouv]
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    ini, fim = [None] * len(A), [None] * len(A)
    for op, a0, a1, b0, b1 in sm.get_opcodes():
        if op != "equal":
            print("DIFERENTE  roteiro:", " ".join(p for _, p in rot[a0:a1]) or "-", "| ouvido:", " ".join(w.word.strip() for w in ouv[b0:b1]) or "-")
        if b1 > b0 and a1 > a0:  # reparte o trecho ouvido pelas palavras do roteiro
            t0, t1, n = ouv[b0].start, ouv[b1 - 1].end, a1 - a0
            for j in range(n):
                if op == "equal":
                    ini[a0 + j], fim[a0 + j] = ouv[b0 + j].start, ouv[b0 + j].end
                else:
                    ini[a0 + j], fim[a0 + j] = t0 + (t1 - t0) * j / n, t0 + (t1 - t0) * (j + 1) / n
    ult = 0.0
    for j in range(len(A)):  # palavra que não foi ouvida: logo depois da anterior
        if ini[j] is None:
            ini[j], fim[j] = ult, ult + .15
        ini[j] = float(max(ini[j], ult if j else 0)); fim[j] = float(max(fim[j], ini[j] + .05)); ult = ini[j]
    dur = len(a) / 16000 + r.get("sobra", .8)
    cenas, leg = [], []
    for i, c in enumerate(r["cenas"]):
        ps = [{"w": rot[j][1], "ini": round(ini[j], 3), "fim": round(fim[j], 3)} for j in range(len(rot)) if rot[j][0] == i]
        cenas.append({"id": c["id"], "manchete": c.get("manchete"), "legenda": c.get("legenda", True), "palavras": ps,
                      "ini": 0 if i == 0 else round(max(0, ps[0]["ini"] - .1), 3)})
        leg += blocos(ps)
    for i, c in enumerate(cenas):
        c["fim"] = cenas[i + 1]["ini"] if i + 1 < len(cenas) else dur
    json.dump({"duracao": dur, "volume": volume(a), "cenas": cenas, "legendas": [{"ini": b[0]["ini"], "fim": b[-1]["fim"], "palavras": b} for b in leg]},
              open(d / "tempo.json", "w"), ensure_ascii=False, indent=1)
    if 35 <= dur <= 50:
        print("AVISO: entre 35 e 50 s. Ver 'Duração' em SKILL.md.")
    print(f"{dur:.1f} s, {len(A)} palavras, {100 * sm.ratio():.0f}% iguais ao roteiro")
    for c in cenas:
        print(f"  {c['ini']:5.1f}-{c['fim']:5.1f}  {c['id']}")


def conferir_sons(r):
    """Som, ambiente ou música que não existe, ou palavra fora da fala: acusar antes de gastar voz."""
    tab = json.load(open(AQUI / "sons/sons.json")); erros = []
    musicas = sorted(p.stem for p in (AQUI / "trilhas").glob("*.ogg"))
    if r.get("trilha", "travessa") not in [False, *musicas]:
        erros.append(f"música '{r['trilha']}' não existe: há {', '.join(musicas)}, ou false")
    for c in r["cenas"]:
        ditas = {limpo(p) for p in palavras(c["fala"])} | {""}
        for nome, pal, *_ in c.get("sons", []):
            if nome not in tab:
                erros.append(f"cena {c['id']}: som '{nome}' não existe. Lista em motor/sons/sons.json")
            if limpo(pal) not in ditas:
                erros.append(f"cena {c['id']}: o som '{nome}' pede a palavra '{pal}', que não está na fala")
        if c.get("ambiente") and not tab.get(c["ambiente"], {}).get("ambiente"):
            erros.append(f"cena {c['id']}: ambiente '{c['ambiente']}' não existe: há {', '.join(n for n, v in tab.items() if v['ambiente'])}")
    if erros:
        sys.exit("\n".join("ERRO  " + e for e in erros))
    return tab


def audio(d, r, tp):
    import numpy as np
    tab = conferir_sons(r)
    n = int(tp["duracao"] * SR); v = pcm(d / "voz.wav", SR); v = v / max(abs(v).max(), 1e-6) * .8
    x = np.zeros(n); x[:min(n, v.size)] += v[:n]
    if r.get("trilha", "travessa"):
        m = pcm(AQUI / f"trilhas/{r.get('trilha', 'travessa')}.ogg", SR); m = np.resize(m, n).copy()
        # A música abaixa enquanto alguém fala e volta nas pausas.
        fala = np.array(tp["volume"] + [0] * 40) > .1
        fala = np.convolve(np.convolve(fala, np.ones(15), "same") > 0, np.ones(9) / 9, "same")
        m *= 1 - .55 * np.interp(np.arange(n) / SR * 30, np.arange(fala.size), fala)
        fim = min(n, int(.8 * SR)); m[-fim:] *= np.linspace(1, 0, fim)
        x += m * r.get("volume_trilha", .25)
    def toca(nome, s, vol=1):
        e = pcm(AQUI / f"sons/{nome}.ogg", SR); p = int((s - tab[nome]["ponto"]) * SR)
        if p < 0:
            e, p = e[-p:], 0
        e = e[:max(0, n - p)]; x[p:p + e.size] += e * vol
    for c, rc in zip(tp["cenas"], r["cenas"]):
        if c["ini"]:
            toca("whoosh", c["ini"])
        if rc.get("ambiente"):
            a, b = int(c["ini"] * SR), min(n, int(c["fim"] * SR)); e = np.resize(pcm(AQUI / f"sons/{rc['ambiente']}.ogg", SR), b - a).copy()
            k = min((b - a) // 3, int(.25 * SR)); e[:k] *= np.linspace(0, 1, k); e[-k:] *= np.linspace(1, 0, k); x[a:b] += e
        for nome, pal, *vol in rc.get("sons", []):
            toca(nome, c["ini"] if not pal else next(p["ini"] for p in c["palavras"] if limpo(p["w"]) == limpo(pal)), *vol)
    x = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(str(d / ".mix.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())


def node(d, modo):
    if subprocess.run(["node", str(AQUI / "render.js"), str(d), modo]).returncode:
        sys.exit(f"Erro ao desenhar ({modo}): ver a mensagem acima")


def provas(d, r):
    node(d, "provas")
    n = len(list((d / ".provas").glob("*.jpg")))
    sh("ffmpeg", "-v", "error", "-y", "-i", d / ".provas/%05d.jpg", "-vf", f"scale=360:-1,tile=6x{-(-n // 6)}", "-frames:v", "1", d / "provas.jpg")
    shutil.rmtree(d / ".provas"); print(d / "provas.jpg")


def render(d, r):
    (d / "video.mp4").unlink(missing_ok=True)  # se falhar, não sobra um vídeo antigo para aprovar
    tp = json.load(open(d / "tempo.json")); audio(d, r, tp); node(d, "video")
    sh("ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", d / ".quadros/%05d.jpg", "-i", d / ".mix.wav",
       "-af", "loudnorm=I=-14:TP=-1.5:LRA=7", "-ar", "48000", "-c:v", "libx264", "-preset", "fast", "-crf", "18",
       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", d / "video.mp4")
    shutil.rmtree(d / ".quadros"); print(d / "video.mp4")


def revisar(d, r):
    import numpy as np
    v = d / "video.mp4"; ok = True
    j = json.loads(sh("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v, capture_output=True).stdout)
    s = next(x for x in j["streams"] if x["codec_type"] == "video"); dur = float(j["format"]["duration"])
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(v), "-af", "ebur128=peak=true", "-vf", "blackdetect=d=0.1,freezedetect=n=-60dB:d=1.5", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
    y = np.frombuffer(sh("ffmpeg", "-v", "error", "-i", v, "-vf", "fps=1,scale=54:96", "-f", "rawvideo", "-pix_fmt", "gray", "-", capture_output=True).stdout, np.uint8)
    luz = y.mean() / 255
    for nome, passou, valor in [("1080x1920", (s["width"], s["height"]) == (1080, 1920), f"{s['width']}x{s['height']}"),
                                ("tem áudio", any(x["codec_type"] == "audio" for x in j["streams"]), ""),
                                ("até 60 s", dur <= 60, f"{dur:.1f} s"), ("volume perto de -14", -16 <= lufs <= -12, f"{lufs} LUFS"),
                                ("claro o bastante", luz >= .4, f"{luz:.2f}"), ("sem tela preta", "black_start" not in e, ""), ("sem imagem parada", "freeze_start" not in e, "")]:
        ok &= passou; print("OK   " if passou else "FALHA", nome, valor)
    n = max(1, round(dur / 18 * 10) / 10)
    sh("ffmpeg", "-v", "error", "-y", "-i", v, "-vf", f"fps=1/{n},scale=300:-1,tile=6x3", "-frames:v", "1", d / "revisao.jpg")
    print(d / "revisao.jpg"); sys.exit(0 if ok else 1)


if __name__ == "__main__":
    F = {"texto": texto, "voz": voz, "tempo": tempo, "provas": provas, "render": render, "revisar": revisar, "capa": lambda d, r: node(d, "capa")}
    if len(sys.argv) != 3 or sys.argv[1] not in F:
        sys.exit(__doc__)
    pasta = Path(sys.argv[2]).resolve()
    F[sys.argv[1]](pasta, json.load(open(pasta / "roteiro.json", encoding="utf-8")))
