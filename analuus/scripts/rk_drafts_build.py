#!/usr/bin/env python3
"""Koostab eelnõude registri: number, pealkiri, algatajad, algatajate fraktsioonid, seis, kokkuvõte, lingid."""
import json, os, csv, collections

ROOT = os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RK = os.path.join(ROOT, "rk")
raw = json.load(open(os.path.join(RK, "eelnoud_raw.json"), encoding="utf-8"))
votes = json.load(open(os.path.join(RK, "loppaaletused_raw.json"), encoding="utf-8"))

FMAP = {"Eesti Reformierakonna fraktsioon": "Reformierakond", "Eesti 200 fraktsioon": "Eesti 200",
        "Eesti Konservatiivse Rahvaerakonna fraktsioon": "EKRE", "Sotsiaaldemokraatliku Erakonna fraktsioon": "SDE",
        "Isamaa fraktsioon": "Isamaa", "Eesti Keskerakonna fraktsioon": "Keskerakond",
        "Fraktsiooni mittekuuluvad Riigikogu liikmed": "Fraktsioonitud"}
# Riigikogu liikme fraktsioon kuupäeva järgi (lõpphääletuste andmetest).
hist = collections.defaultdict(list)
for v in votes:
    day = v["startDateTime"][:10]
    for m in v.get("voters", []):
        f = FMAP.get((m.get("faction") or {}).get("name"))
        if f: hist[m["uuid"]].append((day, f))
for k in hist: hist[k].sort()


def faction_at(uuid, day):
    h = hist.get(uuid)
    if not h: return None
    before = [f for d, f in h if d <= day]
    return before[-1] if before else h[0][1]


STAGE = {"VASTU_VOETUD": "vastu võetud", "TAGASI_LYKATUD": "tagasi lükatud", "TAGASI_VOETUD": "tagasi võetud",
         "TAGASI_VOETUD_TAISKOGUL_MENETLEMATA": "tagasi võetud", "TAGASTATUD": "tagastatud",
         "MENETLUSSE_VOETUD": "menetluses", "ESIMENE_LUGEMINE": "menetluses (I lugemine)",
         "TEINE_LUGEMINE": "menetluses (II lugemine)", "KOLMAS_LUGEMINE": "menetluses (III lugemine)"}
out = []
for d in raw:
    day = d.get("initiated") or ""
    inits, facs = [], set()
    for i in d.get("initiators") or []:
        name = i.get("name") or ""
        inits.append(name)
        if name in FMAP: facs.add(FMAP[name])
        elif i.get("type") == "plenary-member":
            f = faction_at(i.get("uuid"), day)
            if f: facs.add(f)
        elif "Vabariigi Valitsus" in name:
            facs.add("Vabariigi Valitsus")
    events = [(e.get("date", "")[:10], e.get("status")) for rd in d.get("readings") or [] for e in rd.get("proceedingEvents") or [] if e.get("status")]
    out.append({
        "eelnou_nr": f'{d.get("mark")} {d.get("draftTypeCode")}', "pealkiri": d.get("title"), "algatatud": day,
        "seis": STAGE.get(d.get("activeDraftStage"), d.get("activeDraftStage")), "staatus_api": d.get("activeDraftStatus"),
        "seisu_kuupaev": d.get("activeDraftStatusDate"), "algatajad": inits, "algatajate_fraktsioonid": sorted(facs),
        "kokkuvote": (d.get("introduction") or "")[:700], "menetlus": events[-6:],
        "url": f'https://www.riigikogu.ee/tegevus/eelnoud/eelnou/{d["uuid"]}', "api_url": f'https://api.riigikogu.ee/api/volumes/drafts/{d["uuid"]}',
    })
out.sort(key=lambda r: r["algatatud"])
json.dump({"allikas": "Riigikogu avaandmete API (api.riigikogu.ee), laaditud " + __import__("datetime").date.today().strftime("%d.%m.%Y"),
           "selgitus": "XV Riigikogu kõik eelnõud. Algatajate fraktsioon: fraktsiooni algatatud eelnõu puhul see fraktsioon; "
                       "üksikliikmete puhul liikme fraktsioon algatamise ajal (lõpphääletuste andmetest).",
           "eelnoud": out}, open(os.path.join(ROOT, "data", "rk_eelnoud.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(os.path.join(ROOT, "out", "Riigikogu_eelnoud.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["Eelnõu", "Pealkiri", "Algatatud", "Seis", "Algatajad", "Algatajate fraktsioonid", "Kokkuvõte", "Riigikogu leht"])
    for r in out:
        w.writerow([r["eelnou_nr"], r["pealkiri"], r["algatatud"], r["seis"], "; ".join(r["algatajad"])[:400],
                    ", ".join(r["algatajate_fraktsioonid"]), r["kokkuvote"][:300], r["url"]])
c = collections.Counter(f for r in out for f in r["algatajate_fraktsioonid"])
print("eelnõusid", len(out), dict(c))
print("seis", collections.Counter(r["seis"] for r in out).most_common(8))
