#!/usr/bin/env python3
"""8. voor: laeb XV koosseisu kõik muud hääletused (tagasilükkamised, muudatusettepanekud, katkestamised jm) ja arvutab fraktsioonide seisukohad."""
import json, os, glob, time, collections, urllib.request, concurrent.futures as cf, csv, sys
B = os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); CACHE = f"{B}/rk/cache"; API = "https://api.riigikogu.ee/api"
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
sess = []
if os.path.exists(f"{CACHE}/sessions_all.json"):  # rk_fetch.py kirjutab kogu nimekirja siia
    sess = json.load(open(f"{CACHE}/sessions_all.json", encoding="utf-8"))
else:
    for f in sorted(glob.glob(f"{CACHE}/list_*.json")): sess += json.load(open(f, encoding="utf-8"))
votes = [v for s in sess for v in s.get("votings", []) if v.get("type", {}).get("code") != "KOHALOLEKU_KONTROLL"
         and "lõpphääletus" not in (v.get("description") or "").lower()]
print("muid hääletusi", len(votes), flush=True)
det = []
with cf.ThreadPoolExecutor(3) as ex:
    for i, d in enumerate(ex.map(lambda v: get(f"{API}/votings/{v['uuid']}?lang=et", f"{CACHE}/v_{v['uuid']}.json"), votes), 1):
        det.append(d)
        if i % 200 == 0: print(" detaile", i, flush=True)
E = json.load(open(f"{B}/data/rk_eelnoud.json", encoding="utf-8"))["eelnoud"]
byuuid = {e["api_url"].rsplit("/", 1)[-1]: e for e in E}
FMAP = {"Eesti Reformierakonna fraktsioon": "Reformierakond", "Eesti 200 fraktsioon": "Eesti 200",
        "Eesti Konservatiivse Rahvaerakonna fraktsioon": "EKRE", "Sotsiaaldemokraatliku Erakonna fraktsioon": "SDE",
        "Isamaa fraktsioon": "Isamaa", "Eesti Keskerakonna fraktsioon": "Keskerakond",
        "Fraktsiooni mittekuuluvad Riigikogu liikmed": "Fraktsioonitud"}
DEC = {"POOLT": "poolt", "VASTU": "vastu", "ERAPOOLETU": "erapooletu", "EI_HAALETANUD": "ei hääletanud", "PUUDUB": "puudus"}
def summ(c):
    tot = sum(c.values()); p, a = c["poolt"], c["vastu"]
    return "poolt" if p and p >= max(a, c["erapooletu"]) and p > tot / 2 else "vastu" if a and a > tot / 2 else \
           "ei osalenud" if c["ei hääletanud"] + c["puudus"] > tot / 2 else "jagunenud"
def kind(desc):
    d = (desc or "").lower()
    return "tagasilükkamine" if "tagasi" in d else "muudatusettepanek" if "muudatusettepan" in d else "katkestamine" if "katkest" in d else "muu"
out = []
for x in det:
    rd = x.get("relatedDraft") or {}
    e = byuuid.get(rd.get("uuid"))
    byf = collections.defaultdict(collections.Counter)
    for v in x.get("voters", []):
        f = FMAP.get((v.get("faction") or {}).get("name"), "teadmata")
        byf[f][DEC.get(v["decision"]["code"], v["decision"]["code"])] += 1
    out.append({"kuupaev": x["startDateTime"][:10], "haaletuse_nr": x["votingNumber"], "liik": kind(x.get("description")),
                "kirjeldus": x.get("description"), "eelnou_nr": e["eelnou_nr"] if e else None,
                "eelnou_pealkiri": rd.get("title"), "eelnou_algatajad": e["algatajate_fraktsioonid"] if e else None,
                "poolt": x.get("inFavor"), "vastu": x.get("against"), "erapooletuid": x.get("abstained"),
                "fraktsioonid": {f: dict(c) for f, c in byf.items()}, "fraktsiooni_seisukoht": {f: summ(c) for f, c in byf.items()},
                "api_url": f"{API}/votings/{x['uuid']}", "eelnou_url": e["url"] if e else None})
out.sort(key=lambda r: (r["kuupaev"], r["haaletuse_nr"]))
json.dump({"allikas": "Riigikogu avaandmete API (api.riigikogu.ee), laaditud " + __import__("datetime").date.today().strftime("%d.%m.%Y"),
           "selgitus": "XV koosseisu kõik hääletused peale lõpphääletuste ja kohaloleku kontrolli. Tagasilükkamise hääletusel tähendab 'poolt' eelnõu tagasilükkamise poolt olemist.",
           "haaletused": out}, open(f"{B}/data/rk_muud_haaletused.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
FR = ["Reformierakond", "Eesti 200", "SDE", "Isamaa", "Keskerakond", "EKRE"]
with open(f"{B}/out/Riigikogu_muud_haaletused.csv", "w", encoding="utf-8-sig", newline="") as fh:
    w = csv.writer(fh); w.writerow(["kuupäev", "liik", "kirjeldus", "eelnõu", "eelnõu pealkiri", "poolt", "vastu", "erapooletuid"] + FR + ["API"])
    for r in out:
        w.writerow([r["kuupaev"], r["liik"], r["kirjeldus"], r["eelnou_nr"] or "", r["eelnou_pealkiri"] or "", r["poolt"], r["vastu"], r["erapooletuid"]] +
                   [r["fraktsiooni_seisukoht"].get(f, "") for f in FR] + [r["api_url"]])
print("valmis", len(out), collections.Counter(r["liik"] for r in out), "eelnõuga seotud", sum(1 for r in out if r["eelnou_nr"]))
