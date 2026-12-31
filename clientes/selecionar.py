"""Escolhe os melhores contactos do ficheiro criado por extrair.py.

Uso: python3 selecionar.py entrada.parquet leads.json leads.csv [máximo] [manter.json]
Fica só quem tem telemóvel, nenhum site conhecido, confiança >= 0,9 e sinais de
negócio pequeno: tipo de negócio de bairro, nome único, sem marca nem cadeia, sem
email de empresa, fora de centros comerciais. O tamanho é deduzido, a fonte não o traz.
manter.json: lista de ids que ficam sempre (os já marcados na página).
"""
import collections, csv, json, re, sys, unicodedata
import pyarrow.parquet as pq

ent, sj, sc = sys.argv[1:4]
MAX = int(sys.argv[4]) if len(sys.argv) > 4 else 1200
MANTER = set(json.load(open(sys.argv[5]))) if len(sys.argv) > 5 else set()

SUL = "Almada Seixal Barreiro Moita Montijo Alcochete Sesimbra Palmela Setúbal Amora Corroios Pinhal_Novo Costa_da_Caparica Charneca_de_Caparica Quinta_do_Conde".split()
SUL = {s.replace("_", " ") for s in SUL}
# sector -> (categorias, peso)
SECT = {
    "Beleza e barbearias": ({"personal_or_beauty_service", "wellness_service"}, 20),
    "Restaurantes e cafés": ({"restaurant", "casual_eatery", "coffee_shop", "cafe", "bar", "fast_food_restaurant"}, 16),
    "Obras e casa": ({"home_service", "building_or_construction_service", "design_service"}, 20),
    "Oficinas e stands": ({"automotive_service", "auto_dealer", "vehicle_service"}, 14),
    "Saúde": ({"dental_clinic", "physical_medicine_and_rehabilitation", "complementary_and_alternative_medicine", "vision_or_eye_care_clinic"}, 18),
    "Estúdios e treino": ({"gym", "fitness_studio", "sport_or_fitness_facility"}, 16),
    "Eventos e festas": ({"event_or_party_service"}, 18),
    "Alojamento": ({"private_lodging", "bed_and_breakfast", "lodging", "hotel"}, 14),
    "Animais": ({"animal_or_pet_service", "animal_and_pet_store"}, 14),
    "Lojas": ({"fashion_and_apparel_store", "flowers_and_gifts_store", "personal_care_and_beauty_store"}, 12),
}
CAT = {c: s for s, (cs, _) in SECT.items() for c in cs}
# tipos em que o normal é ser um negócio de bairro ou de uma pessoa
PEQUENOS = set("""beauty_salon barber hair_salon nail_salon tattoo_and_piercing massage_therapy spa shoe_repair
flowers_and_gifts_store clothing_store womens_clothing_store mens_clothing_store childrens_clothing_store lingerie_store
shoe_store jewelry_store fashion_boutique fashion_accessories_store beauty_supply_store
pet_groomer pet_store pet_boarding animal_or_pet_service veterinarian
automotive_repair motorcycle_repair auto_detailing tire_dealer_and_repair car_wash auto_customization
party_and_event_planning caterer bartender
restaurant portuguese_restaurant coffee_shop cafe bar bakery tapas_bar seafood_restaurant pizza_restaurant sushi_restaurant
barbecue_restaurant brazilian_restaurant indian_restaurant italian_restaurant burger_restaurant vegetarian_restaurant wine_bar
ice_cream_shop african_restaurant fast_food_restaurant gastropub
physical_therapy acupuncture naturopathic_medicine
yoga_studio pilates_studio dance_studio fitness_trainer
sewing_and_alterations home_service interior_design key_and_locksmith electrician plumber plumbing painter contractor carpenter
appliance_repair_service furniture_assembly glass_and_mirror_sales_service graphic_designer
holiday_rental_home bed_and_breakfast""".split())
GRANDE = re.compile(r"hote[lie]|hostel|resort|hospital|grupo|shopping|centro|f[oó]rum|\bs\.? ?a\.?$|holding|academia|clube|\bclub\b|"
                    r"associa|sociedade f|sociedade r|recreativ|\bgym\b|^quinta|bowling|outlet|mega|franchis|universi|cl[ií]nica|clinic|policl|farm[aá]cia|\bvip\b|cooperativa|funda[cç]|federa", re.I)
MALL = re.compile(r"shopping|leclerc|continente|intermarch|pingo doce|centro com|^c\.? ?c\b|f[oó]rum|outlet|retail|centro vasco|colombo|mercado municipal|aeroporto|metro d", re.I)
GRATIS = re.compile(r"@(gmail|hotmail|outlook|live|yahoo|sapo|icloud|msn|netcabo|mail|iol|clix|aol|me|ymail|googlemail)\.", re.I)

def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)

def tels(x):
    return [p.replace(" ", "") for p in x["phones"] or []]

todos = pq.read_table(ent).to_pylist()
nomes = collections.Counter(norm(x["names"]["primary"]) for x in todos)
marcas = {norm((x["brand"].get("names") or {}).get("primary")) for x in todos if x["brand"]}
marcas = {m for m in marcas if len(m) >= 6}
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
    tipo = (x["taxonomy"] or {}).get("primary")
    n0 = norm(nome)
    mot = ("sector fora da lista" if not sector else "tem site" if x["websites"] else
           "sem telefone português" if not pt else "confiança baixa" if x["confidence"] < .9 else
           "tipo de negócio maior" if tipo not in PEQUENOS else "nome de negócio maior" if GRANDE.search(nome) else
           "sem telemóvel" if not any(p[4] == "9" for p in pt) else
           "nome repetido" if nomes[n0] > 1 else "nome de marca" if any(n0.startswith(m) for m in marcas) else
           "centro comercial" if MALL.search(end.get("freeform") or "") else
           "fechado" if x["operating_status"] not in (None, "open") else
           "marca/cadeia" if x["brand"] and (x["brand"].get("names") or {}).get("primary") else
           "telefone repetido" if any(usos[p] > 1 for p in pt) else
           "nome igual a outro com site" if norm(nome) in com_site_nome else
           "email com domínio próprio" if any(not GRATIS.search(e) for e in emails) else
           "sem morada" if not end.get("freeform") or not end.get("locality") else None)
    if mot and not (x["id"] in MANTER and sector and pt):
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
esc = [b for b in bons if b["id"] in MANTER]
grupos = {k: [b for b in g if b["id"] not in MANTER] for k, g in grupos.items()}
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
