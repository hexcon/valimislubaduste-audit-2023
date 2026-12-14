#!/usr/bin/env python3
"""Seob lõpphääletused päevakorrapunktidega (eelnõu pealkiri ja number) ja arvutab hääletused fraktsioonide kaupa."""
import json, os, re, time, datetime as dt, urllib.request, collections, csv

BASE = os.path.join(os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "rk"); CACHE = f"{BASE}/cache"; API = "https://api.riigikogu.ee/api"


def get(url, path):
    if os.path.exists(path): return json.load(open(path, encoding="utf-8"))
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"Accept": "application/json"}), timeout=90) as r:
                d = json.loads(r.read().decode("utf-8"))
            json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False); return d
        except Exception as e:
            err = e; time.sleep(3 * (i + 1))
    raise err


raw = json.load(open(f"{BASE}/loppaaletused_raw.json", encoding="utf-8"))
days = sorted({x["startDateTime"][:10] for x in raw})
v2item = {}
for day in days:
    ag = get(f"{API}/agenda/plenary?startDate={day}&endDate={day}&lang=et", f"{CACHE}/ag_{day}.json")
    for s in ag.get("sittings", []) or []:
        for it in s.get("agendaItems", []) or []:
            for v in it.get("votings", []) or []:
                v2item[v["uuid"]] = {"title": it.get("title"), "type": (it.get("type") or {}).get("value"),
                                     "initiators": [i.get("name") for i in it.get("initiators", []) or []],
                                     "steno": ((it.get("_links") or {}).get("steno") or {}).get("href")}

FMAP = {"Eesti Reformierakonna fraktsioon": "Reformierakond", "Eesti 200 fraktsioon": "Eesti 200",
        "Eesti Konservatiivse Rahvaerakonna fraktsioon": "EKRE", "Sotsiaaldemokraatliku Erakonna fraktsioon": "SDE",
        "Isamaa fraktsioon": "Isamaa", "Eesti Keskerakonna fraktsioon": "Keskerakond",
        "Fraktsiooni mittekuuluvad Riigikogu liikmed": "Fraktsioonitud"}
DEC = {"POOLT": "poolt", "VASTU": "vastu", "ERAPOOLETU": "erapooletu", "EI_HAALETANUD": "ei hääletanud", "PUUDUB": "puudus"}
mark_re = re.compile(r"\((\d{1,4}\s*(?:SE|OE|AE|UA))", re.I)
recs = []
for x in raw:
    it = v2item.get(x["uuid"], {})
    title = it.get("title") or (x.get("relatedDocument") or {}).get("title") or ""
    m = mark_re.search(title)
    byf = collections.defaultdict(collections.Counter)
    for v in x.get("voters", []):
        f = FMAP.get((v.get("faction") or {}).get("name"), (v.get("faction") or {}).get("name") or "teadmata")
        byf[f][DEC.get(v["decision"]["code"], v["decision"]["code"])] += 1
    def summ(c):
        tot = sum(c.values()); p, a = c["poolt"], c["vastu"]
        pos = "poolt" if p and p >= max(a, c["erapooletu"]) and p > tot / 2 else "vastu" if a and a > tot / 2 else \
              "ei osalenud" if c["ei hääletanud"] + c["puudus"] > tot / 2 else "jagunenud"
        return pos
    recs.append({"kuupaev": x["startDateTime"][:10], "haaletuse_nr": x["votingNumber"], "uuid": x["uuid"],
                 "eelnou_nr": re.sub(r"\s+", " ", m.group(1)).upper() if m else None, "pealkiri": title,
                 "paevakorra_liik": it.get("type"), "algatajad": it.get("initiators"),
                 "usaldusküsimus": "usaldusküsimus" in title.lower(),
                 "poolt": x.get("inFavor"), "vastu": x.get("against"), "erapooletuid": x.get("abstained"),
                 "fraktsioonid": {f: dict(c) for f, c in byf.items()},
                 "fraktsiooni_seisukoht": {f: summ(c) for f, c in byf.items()},
                 "api_url": f"{API}/votings/{x['uuid']}", "stenogramm": it.get("steno")})
recs.sort(key=lambda r: (r["kuupaev"], r["haaletuse_nr"]))
json.dump({"allikas": "Riigikogu avaandmete API (api.riigikogu.ee), laaditud " + __import__("datetime").date.today().strftime("%d.%m.%Y"),
           "selgitus": "XV Riigikogu täiskogu lõpphääletused 10.04.2023–" + __import__("datetime").date.today().strftime("%d.%m.%Y") + ". Fraktsioon on liikme fraktsioon hääletuse hetkel. "
                       "'Fraktsioonitud' on fraktsiooni mittekuuluvad liikmed. Fraktsiooni seisukoht: poolt/vastu, kui üle poole fraktsiooni liikmetest hääletas nii; "
                       "'ei osalenud', kui üle poole ei hääletanud või puudus; muidu 'jagunenud'. Eelnõu vastuvõtmist ei saa häälte arvust järeldada (osa otsuseid vajab koosseisu häälteenamust); vaata eelnõu lehte.",
           "haaletused": recs}, open(f"{BASE}/../data/rk_loppaaletused.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
PARTIES = ["Reformierakond", "Eesti 200", "SDE", "Isamaa", "Keskerakond", "EKRE", "Fraktsioonitud"]
with open(f"{BASE}/../out/Riigikogu_loppaaletused.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["Kuupäev", "Eelnõu", "Pealkiri", "Poolt", "Vastu", "Erapooletuid"] +
               [f"{p} (seisukoht)" for p in PARTIES] + [f"{p} poolt/vastu/erap/ei hääl/puudus" for p in PARTIES] + ["API"])
    for r in recs:
        fc = r["fraktsioonid"]
        w.writerow([r["kuupaev"], r["eelnou_nr"] or "", r["pealkiri"], r["poolt"], r["vastu"], r["erapooletuid"]] +
                   [r["fraktsiooni_seisukoht"].get(p, "") for p in PARTIES] +
                   ["/".join(str(fc.get(p, {}).get(k, 0)) for k in ["poolt", "vastu", "erapooletu", "ei hääletanud", "puudus"]) if p in fc else "" for p in PARTIES] +
                   [r["api_url"]])
print("kirjeid", len(recs), "eelnõu numbriga", sum(1 for r in recs if r["eelnou_nr"]), "päevakorrata", sum(1 for r in recs if not r["pealkiri"]))
