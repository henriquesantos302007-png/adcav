"""Cria a fila da tarefa diária: um negócio por linha, só telemóveis,
Margem Sul primeiro, depois Lisboa e arredores, alternando sectores.

Uso: python3 fila.py dados/leads.json dados/fila.json
"""
import collections, json, sys
L = json.load(open(sys.argv[1])); out = []
for z in ("Margem Sul", "Lisboa", "Arredores"):
    g = collections.OrderedDict()
    for l in L:
        if l["zona"] == z and l["tel"][4] == "9":
            g.setdefault(l["sector"], []).append(l)
    while any(g.values()):
        out += [v.pop(0) for v in g.values() if v]
cs = ("id", "nome", "sector", "zona", "local", "morada", "tel")
open(sys.argv[2], "w").write("[\n" + ",\n".join(json.dumps({c: l[c] for c in cs}, ensure_ascii=False) for l in out) + "\n]\n")
print(len(out), collections.Counter(l["zona"] for l in out))
