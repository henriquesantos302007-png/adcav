#!/usr/bin/env python3
"""Compõe as músicas de fundo do canal. Uso: compor.py [nome...]   (sem nome: todas)

Precisa de: apt-get install -y fluidsynth fluid-soundfont-gm ; pip install mido
As melodias são originais, escritas aqui; os instrumentos são do Fluid R3 GM (licença MIT).
Música nova: acrescentar uma função com a mesma forma e rodar.
"""
import subprocess, sys, tempfile
from pathlib import Path
import mido

AQUI = Path(__file__).resolve().parent
SF = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
AC = {"C": [0, 4, 7], "Dm": [2, 5, 9], "D": [2, 6, 9], "D7": [2, 6, 9, 0], "E7": [4, 8, 11, 2], "Em": [4, 7, 11], "F": [5, 9, 0], "G": [7, 11, 2], "G7": [7, 11, 2, 5],
      "Am": [9, 0, 4], "Bb": [10, 2, 5], "A7": [9, 1, 4, 7], "A": [9, 1, 4], "Gm": [7, 10, 2], "Cm": [0, 3, 7], "Ab": [8, 0, 3], "Fm": [5, 8, 0]}


class Musica:
    def __init__(s, bpm):
        s.bpm, s.ev, s.canais = bpm, [], {}

    def nota(s, inst, t, dur, n, vel=80):
        """inst: número GM, ou 'bat' para percussão. t e dur em tempos."""
        c = 9 if inst == "bat" else s.canais.setdefault(inst, [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11][len([k for k in s.canais])] if inst not in s.canais else 0)
        s.ev += [(t, 1, mido.Message("note_on", channel=c, note=n, velocity=vel)), (t + dur * .95, 0, mido.Message("note_off", channel=c, note=n))]

    def grava(s, nome, segundos=64):
        m = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); m.tracks.append(tr)
        tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(s.bpm)))
        for inst, c in s.canais.items():
            tr.append(mido.Message("program_change", channel=c, program=inst))
        ant = 0
        for t, _, msg in sorted(s.ev, key=lambda e: (e[0], e[1])):
            k = round(t * 480); tr.append(msg.copy(time=k - ant)); ant = k
        with tempfile.TemporaryDirectory() as d:
            m.save(f"{d}/a.mid")
            subprocess.run(["fluidsynth", "-ni", "-g", "0.6", "-r", "48000", "-F", f"{d}/a.wav", SF, f"{d}/a.mid"], check=True, capture_output=True)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{d}/a.wav", "-t", str(segundos), "-af", "loudnorm=I=-18:TP=-2:LRA=9", "-ar", "48000", "-ac", "1",
                            "-c:a", "libopus", "-b:a", "72k", str(AQUI / f"{nome}.ogg")], check=True)
        print(nome, s.bpm)


def perto(pc, alvo):
    """Nota de classe pc mais próxima da altura alvo."""
    return min((pc + 12 * o for o in range(11)), key=lambda n: abs(n - alvo))


def frase(m, inst, t0, acorde, alvo, desenho, vel):
    """desenho: [(tempo, duração, grau)]. Grau 0, 1, 2 = notas do acorde; 3 = a primeira uma oitava acima; 'b'/'c' = meio tom abaixo/acima da primeira."""
    a = AC[acorde]; base = perto(a[0], alvo)
    for t, d, g in desenho:
        if isinstance(g, str):
            n = base + {"b": -1, "c": 1, "d": 2}[g]
        else:
            n = base + 12 * (g // 3) + (a[g % 3] - a[0]) % 12
        m.nota(inst, t0 + t, d, n, vel)


def travessa():
    m = Musica(108); H = ["Am", "Am", "Dm", "E7", "Am", "F", "E7", "Am"]
    A = [[(0, .5, 0), (.5, .5, "b"), (1, .5, 0), (2, .5, 1), (2.5, .5, 2)], [(0, .5, 2), (1, .5, 1), (2, 1, 0)], [(0, .5, 0), (.5, .5, 1), (1, .5, 2), (2.5, .5, 1), (3, .5, 0)], [(0, .5, 1), (1, .5, 0), (2, .5, "b"), (2.5, .5, 0)]]
    for c in range(32):
        t, h, a = c * 4, H[c % 8], AC[H[c % 8]]; parte = c // 8
        for b, g in ((0, 0), (1, 2), (2, 0), (3, 1)):
            m.nota(45, t + b, .4, perto(a[g], 45), 84)
        for b in (1, 3):
            for g in range(3):
                m.nota(45, t + b + .5, .3, perto(a[g], 62), 52)
        m.nota("bat", t + 1, .2, 76, 44); m.nota("bat", t + 3, .2, 76, 44); m.nota("bat", t + 3.5, .2, 77, 34)
        frase(m, 70 if parte % 2 == 0 else 71, t, h, 57 if parte % 2 == 0 else 72, A[c % 4], 78)
        if parte >= 2 and c % 2:
            frase(m, 9, t, h, 84, [(3, .5, 2), (3.5, .5, 3)], 50)
    m.grava("travessa")


def correria():
    m = Musica(164); H = ["G", "G", "C", "G", "G", "Em", "D7", "G"]
    A = [[(0, .5, 0), (.5, .5, 1), (1, .5, 2), (1.5, .5, 1), (2, .5, 3), (2.5, .5, 2), (3, .5, 1), (3.5, .5, 2)], [(0, .5, 3), (.5, .5, 2), (1, .5, 1), (1.5, .5, 2), (2, 1, 0)]]
    for c in range(46):
        t, h = c * 4, H[c % 8]; a = AC[h]; alto = c // 8 % 2
        for b, g in ((0, 0), (2, 2)):
            m.nota(58, t + b, .6, perto(a[g], 40), 82); m.nota("bat", t + b, .2, 36, 66)
        for b in (1, 3):
            for g in range(3):
                m.nota(105, t + b, .3, perto(a[g], 62), 62)
            m.nota("bat", t + b, .2, 38, 50)
        for k in range(8):
            m.nota("bat", t + k / 2, .1, 42, 30)
        frase(m, 13, t, h, 79 if alto else 72, A[c % 2], 80)
    m.grava("correria")


def forro():
    m = Musica(126); H = ["D", "D", "C", "G", "D", "G", "C", "D"]
    A = [[(0, .75, 0), (.75, .75, 1), (1.5, .5, 2), (2, .75, 2), (2.75, .5, 1), (3.5, .5, 2)], [(0, 1, 1), (1.5, .5, 0), (2, 1.5, 0)], [(0, .5, 2), (.5, .5, 2), (1, .5, 1), (1.5, .5, 2), (2, .75, 3), (3, .5, 2)], [(0, .75, 2), (.75, .75, 1), (1.5, .5, 0), (2, 1.5, 0)]]
    for c in range(36):
        t, h = c * 4, H[c % 8]; a = AC[h]; r = perto(a[0], 41)
        for b in (0, 2):  # baião: 1, 2e meio
            m.nota("bat", t + b, .3, 41, 88); m.nota("bat", t + b + .75, .3, 41, 74); m.nota("bat", t + b + 1, .1, 37, 60)
            m.nota(32, t + b, .6, r, 84); m.nota(32, t + b + .75, .6, perto(a[2], r), 76)
            for g in range(3):
                m.nota(21, t + b + .5, .2, perto(a[g], 60), 46); m.nota(21, t + b + 1.5, .2, perto(a[g], 60), 46)
        for k in range(16):  # triângulo
            m.nota("bat", t + k / 4, .2, 81 if k % 4 == 2 else 80, 54 if k % 4 == 2 else 34)
        if c // 8 % 2 == 0 or c % 2:
            frase(m, 21, t, h, 74, A[c % 4], 84)
    m.grava("forro")


def suspense():
    m = Musica(84); H = ["Cm", "Cm", "Ab", "G7", "Cm", "Fm", "G7", "Cm"]
    A = [[(0, .5, 2), (.5, .5, 0), (1, .5, 1), (2, 1.5, 2)], [(1, .5, 1), (1.5, .5, 0), (2, 1.5, "b")]]
    for c in range(24):
        t, h = c * 4, H[c % 8]; a = AC[h]
        for g in range(3):
            m.nota(44, t, 4, perto(a[g], 55), 50)
        for b in (0, 1.5, 3):
            m.nota(45, t + b, .5, perto(a[0], 38), 80)
        frase(m, 8, t, h, 76, A[c % 2], 72)
        if c % 4 == 3:
            for k in range(8):
                m.nota(47, t + 2 + k / 4, .25, 43, 40 + k * 5)
        if c >= 8:
            m.nota(71, t + 2, 2, perto(a[1], 60), 54)
    m.grava("suspense")


def fofa():
    m = Musica(100); H = ["C", "Am", "F", "G", "C", "Em", "F", "G"]
    A = [[(0, 1, 2), (1, .5, 1), (1.5, .5, 2), (2, 1.5, 3)], [(0, 1, 2), (1, 1, 1), (2, 1.5, 0)], [(0, .5, 0), (.5, .5, 1), (1, 1, 2), (2.5, .5, 1), (3, 1, 0)], [(0, 1, 1), (1, .5, 2), (1.5, .5, 1), (2, 2, 0)]]
    for c in range(30):
        t, h = c * 4, H[c % 8]; a = AC[h]; r = perto(a[0], 48)
        for k, g in enumerate((0, 1, 2, 1, 3, 1, 2, 1)):
            frase(m, 24, t, h, 55, [(k / 2, .9, g)], 62 if k % 4 == 0 else 50)
        m.nota(32, t, 1.5, r - 12, 74); m.nota(32, t + 2, 1.5, perto(a[2], r - 12), 66)
        m.nota("bat", t + 1, .1, 70, 30); m.nota("bat", t + 3, .1, 70, 36)
        frase(m, 12 if c // 8 % 2 else 9, t, h, 72 if c // 8 % 2 else 79, A[c % 4], 62)
    m.grava("fofa")


if __name__ == "__main__":
    T = dict(travessa=travessa, correria=correria, forro=forro, suspense=suspense, fofa=fofa)
    for n in sys.argv[1:] or T:
        T[n]()
