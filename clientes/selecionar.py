"""Escolhe os melhores contactos do ficheiro criado por extrair.py.

Uso: python3 selecionar.py entrada.parquet leads.json leads.csv [máximo]
Fica só quem tem telefone português, nenhum site conhecido e confiança >= 0,9.
"""
import collections, csv, json, re, sys, unicodedata
import pyarrow.parquet as pq

ent, sj, sc = sys.argv[1:4]
MAX = int(sys.argv[4]) if len(sys.argv) > 4 else 1200

SUL = "Almada Seixal Barreiro Moita Montijo Alcochete Sesimbra Palmela Setúbal Amora Corroios Pinhal_Novo Costa_da_Caparica Charneca_de_Caparica Quinta_do_Conde".split()
SUL = {s.replace("_", " ") for s in SUL}
# sector -> (categorias, peso)
SECT = {
    "Beleza e barbearias": ({"personal_or_beauty_service", "wellness_service"}, 20),
    "Restaurantes e cafés": ({"restaurant", "casual_eatery", "coffee_shop", "cafe", "bar", "fast_food_restaurant"}, 16),
    "Obras e casa": ({"home_service", "building_or_construction_service", "design_service"}, 20),
    "Oficinas e stands": ({"automotive_service", "auto_dealer", "vehicle_service"}, 14),
    "Saúde": ({"dental_clinic", "physical_medicine_and_rehabilitation", "complementary_and_alternative_medicine", "vision_or_eye_care_clinic"}, 18),
    "Ginásios": ({"gym", "fitness_studio", "sport_or_fitness_facility"}, 16),
    "Eventos e festas": ({"event_or_party_service"}, 18),
    "Alojamento": ({"private_lodging", "bed_and_breakfast", "lodging", "hotel"}, 14),
    "Animais": ({"animal_or_pet_service", "animal_and_pet_store"}, 14),
    "Lojas": ({"fashion_and_apparel_store", "flowers_and_gifts_store", "personal_care_and_beauty_store"}, 12),
}
CAT = {c: s for s, (cs, _) in SECT.items() for c in cs}
GRATIS = re.compile(r"@(gmail|hotmail|outlook|live|yahoo|sapo|icloud|msn|netcabo|mail|iol|clix|aol|me|ymail|googlemail)\.", re.I)

def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)

def tels(x):
    return [p.replace(" ", "") for p in x["phones"] or []]

todos = pq.read_table(ent).to_pylist()
com_site_tel, com_site_nome, usos = set(), set(), collections.Counter()
for x in todos:
    for p in set(tels(x)):
        usos[p] += 1
        if x["websites"]:
            com_site_tel.add(p)
    if x["websites"]:
        com_site_nome.add(norm(x["names"]["primary"]))

fora, bons = collections.Counter(), []
for x in todos:
    nome = (x["names"]["primary"] or "").strip()
    sector = CAT.get(x["basic_category"])
    pt = [p for p in tels(x) if re.fullmatch(r"\+351[29]\d{8}", p)]
    emails = x["emails"] or []
    end = (x["addresses"] or [{}])[0]
    mot = ("sector fora da lista" if not sector else "tem site" if x["websites"] else
           "sem telefone português" if not pt else "confiança baixa" if x["confidence"] < .9 else
           "fechado" if x["operating_status"] not in (None, "open") else
           "marca/cadeia" if x["brand"] and (x["brand"].get("names") or {}).get("primary") else
           "telefone repetido" if any(usos[p] > 1 for p in pt) else
           "nome igual a outro com site" if norm(nome) in com_site_nome else
           "email com domínio próprio" if any(not GRATIS.search(e) for e in emails) else
           "sem morada" if not end.get("freeform") or not end.get("locality") else None)
    if mot:
        fora[mot] += 1
        continue
    pt.sort(key=lambda p: p[4] != "9")
    loc = {"Lisbon": "Lisboa", "Lissabon": "Lisboa"}.get(end["locality"], end["locality"])
    zona = "Margem Sul" if loc in SUL else "Lisboa" if loc == "Lisboa" else "Arredores"
    pontos = SECT[sector][1] + 40 * (x["confidence"] - .9) * 10 / 4
    pontos += 25 * (pt[0][4] == "9") + 15 * (zona != "Arredores") + 5 * bool(emails)
    fb = next((s for s in x["socials"] or [] if "facebook.com" in s), "")
    ig = next((s for s in x["socials"] or [] if "instagram.com" in s), "")
    bons.append(dict(id=x["id"], nome=nome, sector=sector, zona=zona, local=loc, morada=end["freeform"].strip(),
                     tel=pt[0], email=emails[0] if emails else "", fb=fb, ig=ig, pontos=round(pontos),
                     visto=max(s["update_time"] for s in x["sources"] if s["dataset"] != "Overture")[:10]))

# reparte por sector e zona para não vir tudo de restaurantes
grupos = collections.defaultdict(list)
for b in sorted(bons, key=lambda b: (-b["pontos"], b["id"])):
    grupos[b["sector"], b["zona"]].append(b)
esc = []
while len(esc) < min(MAX, len(bons)):
    for (s, z), g in grupos.items():
        for _ in range(1 if z == "Arredores" else 3):
            if g and len(esc) < MAX:
                esc.append(g.pop(0))
esc.sort(key=lambda b: (-b["pontos"], b["id"]))
json.dump(esc, open(sj, "w"), ensure_ascii=False, separators=(",", ":"))
with open(sc, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, esc[0].keys(), delimiter=";"); w.writeheader(); w.writerows(esc)
print("excluídos:", dict(fora)); print("aprovados:", len(bons), "escolhidos:", len(esc))
for k in ("zona", "sector", "local"):
    print(k, collections.Counter(b[k] for b in esc).most_common(16))
print("telemóvel:", sum(b["tel"][4] == "9" for b in esc), "email:", sum(bool(b["email"]) for b in esc))
