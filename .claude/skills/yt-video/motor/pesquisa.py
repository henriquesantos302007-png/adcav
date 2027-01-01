#!/usr/bin/env python3
"""Lê títulos e visualizações públicos do YouTube, sem gastar créditos.

pesquisa.py canal @nome        Shorts de um canal, do mais visto ao menos visto
pesquisa.py busca "tema"       Shorts que aparecem na busca por um tema
"""
import json, re, statistics, subprocess, sys, urllib.parse


def pagina(url):
    return subprocess.run(["curl", "-sSL", "-m", "30", "-A", "Mozilla/5.0", "-H", "Accept-Language: pt-BR",
                           "-b", "SOCS=CAI", url], capture_output=True, text=True, check=True).stdout


def views(txt):
    n, mult = re.match(r"([\d.,]+)\s*(mil|mi|bi)?", txt).groups()
    n = float(n.replace(".", "").replace(",", "."))
    return int(n * {"mil": 1e3, "mi": 1e6, "bi": 1e9}.get(mult, 1))


def main(a):
    if len(a) != 2 or a[0] not in ("canal", "busca"):
        sys.exit(__doc__)
    q = urllib.parse.quote
    url = (f"https://www.youtube.com/@{q(a[1].lstrip('@'))}/shorts" if a[0] == "canal"
           else f"https://www.youtube.com/results?hl=pt-BR&gl=BR&search_query={q(a[1] + ' #shorts')}")
    achados = dict.fromkeys(re.findall(r'"accessibilityText":"((?:[^"\\]|\\.)*?), ([\d.,]+(?:\s(?:mil|mi|bi))?)(?: de)? visualizaç', pagina(url)))
    linhas = sorted(((views(v), json.loads(f'"{t}"')) for t, v in achados), reverse=True)
    if not linhas:
        sys.exit("Nada encontrado: o YouTube pode ter mudado a página ou recusado a leitura. Usar WebSearch.")
    meio = statistics.median(v for v, _ in linhas)
    print(f"{len(linhas)} Shorts, mediana de {meio:,.0f} views")
    for v, t in linhas[:25]:
        print(f"{v:>12,}  {v / max(meio, 1):5.1f}x  {t}")


if __name__ == "__main__":
    main(sys.argv[1:])
