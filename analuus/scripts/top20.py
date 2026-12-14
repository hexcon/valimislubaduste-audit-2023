#!/usr/bin/env python3
import os
"""Vastuolude erakondadeülene järjestus. Iga kriteerium 0–3 (koostaja hinnang, reeglid metoodikas).
Kriteeriumid: otsesus, mõjutatud inimesed, rahaline mõju, tõendite kvaliteet, erakonna otsustusõigus.
Arvesse lähevad ainult kirjed, mis on pärast faktikontrolli staatusega VASTUPIDISELT TEGUTSETUD või järjepidevusega VASTUOLUS."""
import json

BASE = os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
rows = json.load(open(f"{BASE}/out/lubadused.json", encoding="utf-8"))["lubadused"]
# (otsesus, inimesed, raha, tõendid, otsustusõigus)
SC = {
    "REF-025": (3, 3, 3, 3, 3), "REF-053": (3, 3, 2, 3, 3), "REF-K03": (2, 3, 3, 2, 3), "REF-024": (2, 2, 3, 3, 3),
    "REF-014": (2, 1, 2, 3, 3), "REF-050": (2, 2, 1, 2, 3), "REF-056": (2, 1, 1, 2, 3), "REF-051": (2, 0, 1, 2, 3),
    "E200-036": (2, 3, 3, 3, 2), "E200-050": (2, 2, 3, 3, 2), "E200-080": (3, 2, 2, 3, 2), "E200-078": (2, 3, 2, 3, 2), "E200-109": (2, 1, 2, 3, 2),
    "E200-018": (3, 1, 1, 2, 3), "E200-042": (2, 1, 1, 2, 2),
    "SDE-023": (3, 2, 2, 3, 2), "SDE-029": (3, 2, 1, 3, 2), "SDE-112": (3, 2, 0, 3, 3), "SDE-051": (3, 2, 1, 3, 2),
    "SDE-015": (2, 1, 1, 2, 2), "SDE-129": (2, 1, 1, 2, 2), "SDE-043": (2, 1, 1, 2, 1), "SDE-012": (1, 1, 2, 1, 2),
    "KESK-069": (2, 1, 0, 2, 1), "ISA-006": (1, 0, 0, 1, 0),
    "REF-029": (2, 2, 2, 2, 3), "REF-031": (2, 3, 1, 3, 3), "E200-115": (2, 1, 2, 3, 2), "KESK-056": (2, 2, 1, 2, 1), "KESK-055": (3, 2, 1, 3, 1), "KESK-081": (2, 1, 2, 3, 1), "SDE-064": (1, 1, 1, 3, 1),
}
RULES = {
    "otsesus": "3 = otsus on lubaduse otsene vastand; 2 = otsus liigub lubatust vastupidises suunas; 1 = kaudne vastuolu",
    "inimesed": "3 = kogu elanikkond või kõik palgasaajad; 2 = suur rühm (pered, pensionärid); 1 = kitsas rühm; 0 = mõju inimestele kaudne",
    "raha": "3 = sadu miljoneid eurot aastas; 2 = kümneid miljoneid; 1 = alla 10 mln; 0 = otsene rahaline mõju puudub",
    "toendid": "3 = nimeline hääletus või ministri otsus koos esmase allikaga; 2 = ajakirjandusallikas otsuse kohta; 1 = kaudne tõend (koondeelnõu)",
    "otsustusoigus": "3 = erakond juhtis otsust või tema hääled olid määravad; 2 = koalitsioonipartner; 1 = väike roll; 0 = roll puudub",
}
cand = [r for r in rows if r["staatus"] == "VASTUPIDISELT TEGUTSETUD" or r["jarjepidevus"] == "VASTUOLUS"]
out, missing = [], []
for r in cand:
    s = SC.get(r["id"])
    if not s: missing.append(r["id"]); continue
    out.append({"id": r["id"], "erakond": r["erakond"], "tyyp": r["tyyp"], "kokkuvote": r["kokkuvote"],
                "staatus": r["staatus"], "otsesus": s[0], "inimesed": s[1], "raha": s[2], "toendid": s[3],
                "otsustusoigus": s[4], "punkte": sum(s)})
out.sort(key=lambda x: (-x["punkte"], -x["toendid"], -x["otsesus"], x["id"]))
out = out[:20]
for i, x in enumerate(out, 1): x["koht"] = i
json.dump(out, open(f"{BASE}/out/top20.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(RULES, open(f"{BASE}/out/top20_reeglid.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("vastuolusid", len(cand), "järjestatud", len(out), "hinnanguta", missing)

