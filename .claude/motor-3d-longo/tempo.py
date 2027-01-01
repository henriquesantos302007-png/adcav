#!/usr/bin/env python3
"""Casa o roteiro com a narração (ouvido.json) e grava tempo.json e legendas.srt."""
import difflib, json, re, unicodedata
from pathlib import Path
D = Path(__file__).resolve().parent
limpo = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()))
ouv = json.load(open(D / "ouvido.json")); B = [(limpo(w), a, b) for w, a, b in ouv["p"] if limpo(w)]
planos, blocos = [], []
for l in (D / "roteiro.txt").read_text(encoding="utf-8").splitlines():
    if l.startswith("=="): blocos.append({"titulo": l[2:].strip(), "de": len(planos)})
    elif l.strip() and l[0] != "#":
        i, f = l.split("|", 1); planos.append({"id": i.strip(), "fala": f.strip()})
A = [(n, w, limpo(w)) for n, p in enumerate(planos) for w in p["fala"].split() if limpo(w)]
t = [None] * len(A)
for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, [x[2] for x in A], [x[0] for x in B], autojunk=False).get_opcodes():
    if a1 == a0: continue
    if b1 == b0: continue
    for j in range(a1 - a0):
        if op == "equal": t[a0 + j] = (B[b0 + j][1], B[b0 + j][2])
        else:
            x, y = B[b0][1], B[b1 - 1][2]; n = a1 - a0; t[a0 + j] = (x + (y - x) * j / n, x + (y - x) * (j + 1) / n)
for j in range(len(t)):
    if t[j] is None: t[j] = (t[j - 1][1], t[j - 1][1] + .05)
for n, p in enumerate(planos):
    w = [(A[j][1], *t[j]) for j in range(len(A)) if A[j][0] == n]
    p["palavras"] = [[a, round(b, 2), round(c, 2)] for a, b, c in w]; p["ini"] = 0 if n == 0 else round(w[0][1] - .12, 3)
dur = ouv["dur"] + 1.5
for n, p in enumerate(planos): p["fim"] = planos[n + 1]["ini"] if n + 1 < len(planos) else dur
json.dump({"duracao": dur, "planos": planos, "blocos": blocos}, open(D / "tempo.json", "w"), ensure_ascii=False, indent=0)
h = lambda s: "%02d:%02d:%02d,%03d" % (s // 3600, s // 60 % 60, s % 60, s * 1000 % 1000)
leg, cur = [], []
for p in planos:
    for w in p["palavras"]:
        cur.append(w)
        if re.search(r'[.!?:,]"?$', w[0]) and sum(len(x[0]) + 1 for x in cur) > 24 or sum(len(x[0]) + 1 for x in cur) > 60 or re.search(r'[.!?]"?$', w[0]): leg.append(cur); cur = []
if cur: leg.append(cur)
(D / "legendas.srt").write_text("\n".join(f"{i+1}\n{h(l[0][1])} --> {h(min(l[-1][2]+.3, leg[i+1][0][1] if i+1<len(leg) else 1e9))}\n{' '.join(w[0] for w in l)}\n" for i, l in enumerate(leg)), encoding="utf-8")
print(len(planos), "planos", dur); print(" ".join(f"{p['id']}:{p['fim']-p['ini']:.1f}" for p in planos))
