"""Confere se uma narração mantém o tom da voz do canal. Uso: python3 conferir.py audio.mp3 (precisa de numpy e ffmpeg)"""
import json, pathlib, subprocess, sys
import numpy as np

def tom(caminho):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(caminho), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a, notas = np.frombuffer(pcm, np.float32), []
    for i in range(0, len(a) - 1024, 320):
        x = a[i:i + 1024] * np.hanning(1024)
        if np.sqrt((x ** 2).mean()) < .012:
            continue
        r = np.fft.irfft(np.abs(np.fft.rfft(x, 2048)) ** 2)
        k = 50 + r[50:230].argmax()
        if r[k] / r[0] > .45:
            notas.append(16000 / k)
    if not notas:
        sys.exit("Sem voz detetável no áudio.")
    return float(np.median(notas))

if __name__ == "__main__":
    lo, hi = json.loads((pathlib.Path(__file__).parent / "voz.json").read_text())["tom_hz"]
    t = tom(sys.argv[1])
    print(f"tom {t:.0f} Hz, esperado {lo} a {hi}:", "OK" if lo <= t <= hi else "FORA DA VOZ DO CANAL")
    sys.exit(not lo <= t <= hi)
