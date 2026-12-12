#!/usr/bin/env python3
"""Teise vooru töönimekirjad teemaklastrite kaupa."""
import json, os
BASE = os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
rows = json.load(open(f"{BASE}/out/lubadused.json", encoding="utf-8"))["lubadused"]
CL = {
    "A_julgeolek": ["Riigikaitse", "Siseturvalisus", "Elanikkonnakaitse", "Välispoliitika", "Euroopa Liit ja NATO",
                    "Ukraina toetamine", "Kodakondsus ja immigratsioon"],
    "B1_maksud_toetused": ["Maksupoliitika", "Riigieelarve ja riigivõlg", "Pensionid", "Peretoetused ja sündimus"],
    "B2_majandus_riik": ["Majandus ja ettevõtlus", "Tööhõive ja palgad", "Elamumajandus", "Riigireform ja bürokraatia",
                         "Digitaliseerimine ja e-riik", "Muud valdkonnad"],
    "C_haridus_kultuur": ["Haridus", "Kõrgharidus ja teadus", "Eesti keel ja eestikeelne haridus", "Kultuur ja sport"],
    "D_tervis_oigus": ["Tervishoid", "Sotsiaalhoolekanne", "Õigusriik ja demokraatia", "Valimissüsteem"],
    "E_energia_regioon": ["Energeetika", "Elektrihinnad", "Keskkond ja kliimapoliitika", "Metsandus", "Põllumajandus",
                          "Regionaalpoliitika", "Transport ja taristu"],
}
os.makedirs(f"{BASE}/work2", exist_ok=True)
for name, doms in CL.items():
    sel = [r for r in rows if r["valdkond"] in doms]
    sel.sort(key=lambda r: (r["valdkond"], r.get("alamvaldkond") or "", r["id"]))
    out = []
    for r in sel:
        out.append({k: r.get(k) for k in ["id", "erakond", "tyyp", "valdkond", "alamvaldkond", "kokkuvote", "algvaartus",
                                           "sihtvaartus", "mootuhik", "tahtaeg", "tegelik_vaartus", "staatus",
                                           "taitmise_protsent", "erakonna_roll", "jarjepidevus", "vastuolu_liik",
                                           "toendusmaterjal", "allikate_urlid", "pohjendus", "usaldusvaarsus"]})
    json.dump(out, open(f"{BASE}/work2/{name}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    unv = sum(1 for r in sel if r["staatus"] == "KONTROLLIMATU")
    print(name, "kirjeid", len(sel), "kontrollimata", unv, "bytes", os.path.getsize(f"{BASE}/work2/{name}.json"))
