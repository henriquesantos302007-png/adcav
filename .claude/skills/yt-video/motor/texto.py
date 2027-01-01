"""Acusa frase pronta e cara de IA nas falas, manchetes, capa e post. Chamado por: video.py texto <pasta>"""
import json, re, unicodedata

PRONTAS = {
    "suspense vazio": r"voce nao vai acreditar|ninguem esperava|o que aconteceu (depois|a seguir)|mal sabia|vai te surpreender|ate o final|era so o comeco|tudo mudou|adivinh[ae]|de repente|e o resultado|o resultado foi|(nunca|jamais) imagin\w+|algo (estranho|inesperado|incrivel)|deu (muito )?(errado|ruim)",
    "elogio vazio": r"incrive(l|is)|inacreditave(l|is)|surpreendentes?|epic[oa]s?|hilari[oa]s?|genia(l|is)|fascinantes?|impressionantes?|magic[oa]s?|emocionantes?|divertid[oa]s?|inesquecive(l|is)|plano perfeito|ideia brilhante",
    "fala de anúncio": r"descubra|confira|mergulhe|embarque|prepare-se|se prepare|nao perca|junte-se|jornada|aventuras?|universo de|mundo de|desvend\w+|explor(e|ar)|repleto de|cheio de surpresas",
    "abertura gasta": r"voce sabia|ja parou (pra|para) pensar|imagin[ea] (so|se|que)|era uma vez|no video de hoje|neste video|fala,? galera|ola,? pessoal|no momento em que",
    "contraste de IA": r"nao (e|era|foi) (so|apenas|somente)|nao (so|apenas) .{1,40} (mas|como) tambem|mais do que (um|uma)|muito mais que",
    "fecho de redação": r"no fim das contas|no final das contas|uma coisa e certa|moral da historia|a licao|ou seja|em resumo|alem disso|no entanto|portanto|dessa forma|vale (lembrar|ressaltar)",
    "muleta": r"literalmente|simplesmente|verdadeir[oa]s?|confusao total|caos total|muita confusao|altas confusoes",
    "chamada pronta": r"curta e se inscreva|se inscreva|deixe? (o )?(seu )?like|ativ[ea] o sininho|comente aqui|deixe nos comentarios|marque um amigo|me conta nos comentarios",
}


def _liso(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def _textos(x, onde):
    if isinstance(x, str):
        yield onde, x
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from _textos(v, f"{onde} {i + 1}")
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from _textos(v, f"{onde} {k}".strip())


def conferir(d, r):
    itens = [(f"fala de {c['id']}", re.sub(r"<[^>]*>", "", c["fala"]).strip()) for c in r["cenas"]]
    itens += [(f"manchete de {c['id']}", " ".join(c["manchete"])) for c in r["cenas"] if c.get("manchete")]
    post = json.load(open(d / "post.json", encoding="utf-8")) if (d / "post.json").exists() else {}
    itens += [(o, t) for o, t in _textos(post, "") if not o.startswith("tags")]
    achados = []
    for onde, t in itens:
        l = _liso(t)
        for tipo, rx in PRONTAS.items():
            achados += [f"{onde}: \"{m.group(0)}\" ({tipo})" for m in re.finditer(rf"\b(?:{rx})\b", l)]
        if re.search(r"[—–;]", t):
            achados.append(f"{onde}: travessão ou ponto e vírgula; usar ponto ou vírgula")
        if re.search(r"#(viral|fyp|foryou|parati|explore|trending)\b", l):
            achados.append(f"{onde}: hashtag que não diz nada do vídeo")
    for t in post.get("titulos", []):
        if len(t) > 60:
            achados.append(f"título com {len(t)} letras (máximo 60): {t}")
        if len(re.findall("[\U0001F300-\U0001FAFF\u2600-\u27BF]", t)) > 1:
            achados.append(f"título com mais de um emoji: {t}")
    falas = [f for c in r["cenas"] for f in re.split(r"(?<=[.!?])\s+", re.sub(r"<[^>]*>", "", c["fala"]).strip()) if f]
    n = [len(f.split()) for f in falas]
    for i in range(len(falas) - 2):
        a = [_liso(f.split()[0]) for f in falas[i:i + 3]]
        if len(set(a)) == 1:
            achados.append(f"três frases seguidas começam com \"{a[0]}\"")
    if len(n) >= 5 and max(n) - min(n) <= 2:
        achados.append("todas as frases têm quase o mesmo tamanho: misturar curta com comprida")
    return achados, bool(post)
