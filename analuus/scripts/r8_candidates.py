#!/usr/bin/env python3
"""8. voor: kandidaateelnõud igale TÕENDAMATA programmilubadusele (märksõnade kattuvus)."""
import json, re, math, collections, os
B = os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FR = {"REF": "Reformierakond", "EKRE": "EKRE", "KESK": "Keskerakond", "E200": "Eesti 200", "ISA": "Isamaa", "SDE": "SDE"}
STOP = set("seadus seaduse seaduste muutmise muutmine eelnõu eelnõus eesti riigi riiklik riiklikud kohaliku kohalike luuakse tagatakse toetatakse suurendatakse vähendatakse teiste sellega seonduvalt seotud aasta aastal ning kõigile inimeste inimestele kaudu peab peavad tuleb oleks olema muudetakse arendatakse".split())
def toks(s):
    return {w[:6] for w in re.findall(r"[a-zäöüõšž]{5,}", (s or "").lower()) if w not in STOP}
E = json.load(open(f"{B}/data/rk_eelnoud.json", encoding="utf-8"))["eelnoud"]
V = json.load(open(f"{B}/data/rk_loppaaletused.json", encoding="utf-8"))["haaletused"]
vby = collections.defaultdict(list)
for v in V:
    if v.get("eelnou_nr"): vby[v["eelnou_nr"]].append(v | {"liik": "lõpphääletus"})
for v in json.load(open(f"{B}/data/rk_muud_haaletused.json", encoding="utf-8"))["haaletused"]:
    if v.get("eelnou_nr"): vby[v["eelnou_nr"]].append(v)
docs = [(e, toks(e["pealkiri"] + " " + (e.get("kokkuvote") or ""))) for e in E]
df = collections.Counter(t for _, ts in docs for t in ts); N = len(docs)
idf = {t: math.log(N / (1 + c)) for t, c in df.items()}
for p, fr in FR.items():
    out = []
    for r in json.load(open(f"{B}/data/{p}.json", encoding="utf-8"))["lubadused"]:
        if r.get("tyyp", "programm") == "kampaania" or r.get("jarjepidevus") != "TÕENDAMATA": continue
        q = toks(" ".join(str(r.get(k) or "") for k in ("kokkuvote", "alamvaldkond", "originaalsonastus_viide")))
        sc = []
        for e, ts in docs:
            s = sum(idf[t] for t in q & ts)
            if fr in e["algatajate_fraktsioonid"]: s *= 1.5
            if s > 0: sc.append((s, e))
        sc.sort(key=lambda x: -x[0])
        cands = []
        for s, e in sc[:8]:
            vv = vby.get(e["eelnou_nr"], [])
            cands.append({"eelnou": e["eelnou_nr"], "pealkiri": e["pealkiri"], "algatajad": e["algatajate_fraktsioonid"], "seis": e["seis"],
                          "skoor": round(s, 1), "erakonna_algatus": fr in e["algatajate_fraktsioonid"],
                          "fraktsiooni_haal": [(v["kuupaev"], v["liik"], v.get("kirjeldus") or "", v["fraktsiooni_seisukoht"].get(fr), v["api_url"]) for v in vv][:6], "url": e["url"]})
        out.append({"id": r["id"], "staatus": r["staatus"], "erakonna_roll": r.get("erakonna_roll"), "kokkuvote": r["kokkuvote"], "kandidaadid": cands})
    json.dump(out, open(f"{B}/r8/kandidaadid_{p}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    strong = sum(1 for o in out if any(c["erakonna_algatus"] and c["skoor"] > 12 for c in o["kandidaadid"]))
    print(p, len(out), "tugeva erakonna algatusega kandidaat:", strong)
