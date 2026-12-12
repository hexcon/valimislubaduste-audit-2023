#!/usr/bin/env python3
"""Rakendab teise vooru parandused erakondade JSON-failidele (varukoopia kaustas data/v1)."""
import json, os, glob, shutil, collections
BASE = os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = f"{BASE}/data"
PREF = ["REF", "EKRE", "KESK", "E200", "ISA", "SDE"]
ALLOWED = {"staatus", "algvaartus", "sihtvaartus", "mootuhik", "tegelik_vaartus", "taitmise_protsent", "hilinemine", "erakonna_roll",
           "jarjepidevus", "vastuolu_liik", "toendusmaterjal", "allikate_urlid", "pohjendus", "usaldusvaarsus",
           "viimase_kontrolli_kuupaev", "tahtaeg", "kokkuvote", "originaalsonastus_viide", "peatykk"}
STATUSES = {"TÄIDETUD", "OSALISELT TÄIDETUD", "ELLUVIIMISEL", "TÄITMATA", "VASTUPIDISELT TEGUTSETUD",
            "TÄHTAEG POLE SAABUNUD", "KONTROLLIMATU", "ENNE VALIMISI TÄIDETUD"}
os.makedirs(f"{D}/v1", exist_ok=True)
os.makedirs(f"{BASE}/out", exist_ok=True)
files = {}
for p in PREF:
    if not os.path.exists(f"{D}/v1/{p}.json"): shutil.copy(f"{D}/{p}.json", f"{D}/v1/{p}.json")
    files[p] = json.load(open(f"{D}/v1/{p}.json", encoding="utf-8"))  # alati lähtutakse v1-st
idx = {r["id"]: r for p in PREF for r in files[p]["lubadused"]}
stat = collections.Counter(); log = []
for pf in sorted(glob.glob(f"{BASE}/patch/*.json")):
    try: d = json.load(open(pf, encoding="utf-8"))
    except Exception as e: print("VIGANE", pf, e); continue
    # Uued kirjed (katvuse laiendamine): lisatakse erakonna faili, kui sellist ID-d veel pole.
    for rec in d.get("uued_kirjed", []):
        pref = rec.get("id", "").split("-")[0]
        if pref not in files or rec["id"] in idx: stat["uus kirje vahele jäetud"] += 1; continue
        if rec.get("staatus") not in STATUSES: stat["uus kirje vigane staatus"] += 1; continue
        rec = dict(rec); rec["kontrollivoor"] = d.get("voor", 5)
        files[pref]["lubadused"].append(rec); idx[rec["id"]] = rec; stat["uusi kirjeid"] += 1
    # Katvuse hinnangu uuendus erakonna kohta.
    for pref, kat in (d.get("katvus") or {}).items():
        if pref in files: files[pref]["katvus"] = kat; stat["katvus uuendatud"] += 1
    for pt in d.get("patches", []):
        r = idx.get(pt.get("id"))
        if not r: stat["tundmatu id"] += 1; continue
        if "staatus" in pt and pt["staatus"] not in STATUSES: stat["vigane staatus"] += 1; continue
        old = r["staatus"]
        for k, v in pt.items():
            if k in ALLOWED: r[k] = v
        r["kontrollivoor"] = 2
        stat["rakendatud"] += 1
        if r["staatus"] != old: log.append((pt["id"], old, r["staatus"], os.path.basename(pf)))
for p in PREF:
    json.dump(files[p], open(f"{D}/{p}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(dict(stat)); print("staatuse muutusi", len(log))
print(collections.Counter((a, b) for _, a, b, _ in log).most_common(30))
json.dump(log, open(f"{BASE}/out/staatuse_muutused.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
