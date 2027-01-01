#!/usr/bin/env python3
"""Gera voz com o Gemini TTS. Uso em .claude/rules/voz-google.md. A chave é posta pelo proxy."""
import base64, io, json, os, sys, urllib.error, urllib.request, wave

API = "https://generativelanguage.googleapis.com/v1beta/"
# Plano grátis: cerca de 10 chamadas por dia em cada modelo. Acabou uma cota, passa para o seguinte.
MODELOS = ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"]
PAUSA = 0.4


def pedir(caminho, corpo=None):
    dados = json.dumps(corpo).encode() if corpo is not None else None
    cab = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"):
        cab["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    req = urllib.request.Request(API + caminho, dados, cab)
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            sys.exit("403: a chave do Google não está salva em Network secrets, ou foi recusada.")
        erro = f"Erro {e.code}: {e.read().decode()[:500]}"
        if e.code == 429 and corpo and corpo.get("model") in MODELOS[:-1]:
            print(f"Cota do dia acabou em {MODELOS.pop(0)}: usando {MODELOS[0]}", file=sys.stderr)
            return pedir(caminho, {**corpo, "model": MODELOS[0]})
        sys.exit(erro)


def falar(fala):
    item = {"type": "text", "text": fala["texto"]}
    if fala.get("estilo"):
        item["annotations"] = [{"type": "speech_metadata", "style": fala["estilo"]}]
    r = pedir("interactions", {
        "model": MODELOS[0],
        "input": [{"type": "user_input", "content": [item]}],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": [{"voice": fala["voz"]}]},
    })
    audios = [c["data"] for s in r.get("steps", []) if s["type"] == "model_output"
              for c in s["content"] if c["type"] == "audio"]
    if not audios:
        sys.exit(f"Sem áudio para: {fala['texto'][:80]}")
    with wave.open(io.BytesIO(base64.b64decode(audios[-1]))) as w:
        return w.getparams(), w.readframes(w.getnframes())


def main(a):
    if a[:1] == ["vozes"]:
        for v in pedir("voices?language_code=pt-BR&page_size=200").get("voices", []):
            print(v["id"], v.get("gender"), v.get("pitch"), v.get("description", ""), sep=" | ")
    elif a[:1] == ["criar"] and len(a) == 3:
        v = pedir("voices", {"type": "prompted", "display_name": a[1], "store": True,
                             "prompted": {"input": a[2]}})
        print(v["id"])
        amostra = v.get("sample_audio")
        amostra = amostra.get("data") if isinstance(amostra, dict) else amostra
        if amostra:
            with open(v["id"] + ".wav", "wb") as f:
                f.write(base64.b64decode(amostra))
    elif a[:1] == ["falar"] and len(a) == 3:
        with open(a[1], encoding="utf-8") as f:
            partes = [falar(x) for x in json.load(f)]
        p = partes[0][0]
        silencio = b"\0" * (int(p.framerate * PAUSA) * p.sampwidth * p.nchannels)
        with wave.open(a[2], "wb") as w:
            w.setnchannels(p.nchannels); w.setsampwidth(p.sampwidth); w.setframerate(p.framerate)
            w.writeframes(silencio.join(x[1] for x in partes))
        print(a[2])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
