#!/usr/bin/env python3
"""Ekspordib veebirakenduse andmed (assets/data/*.json) analüüsi väljunditest.
Vaikimisi on analüüsi kaust (AUDIT_BASE) see kaust ja rakenduse kaust (AUDIT_APP_DIR) repo juurkaust."""
import json, os

BASE = os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
APP = os.environ.get("AUDIT_APP_DIR", os.path.dirname(BASE))
OUT = os.path.join(BASE, "out")
DATA = os.path.join(APP, "assets", "data")
os.makedirs(DATA, exist_ok=True)

rows = json.load(open(os.path.join(OUT, "lubadused.json"), encoding="utf-8"))["lubadused"]
koond = json.load(open(os.path.join(OUT, "koond.json"), encoding="utf-8"))
koal = json.load(open(os.path.join(BASE, "data", "koalitsioonid.json"), encoding="utf-8"))

KEEP = ["id", "erakond", "tyyp", "valdkond", "alamvaldkond", "kokkuvote", "originaalsonastus_viide", "allika_url",
        "algvaartus", "sihtvaartus", "mootuhik", "tahtaeg", "tegelik_vaartus", "staatus", "taitmise_protsent",
        "hilinemine", "erakonna_roll", "jarjepidevus", "vastuolu_liik", "toendusmaterjal", "allikate_urlid",
        "pohjendus", "usaldusvaarsus", "viimase_kontrolli_kuupaev"]
gov = {e["erakond"]: e for e in koal.get("erakonnad", [])}
meta = {m["erakond"]: {"katvus": (m.get("katvus") or {}).get("hinnanguline_katvus_protsent"),
                       "valitsuses": (gov.get(m["erakond"]) or {}).get("osakaal_valitsuses_protsent")}
        for m in koond["meta"].values()}

FILES = [
    ("Erakondade_valimislubaduste_audit.pdf", "Täielik raport (PDF)", "Kõige parem lugemiseks. Kokkuvõte, metoodika, iga erakonna lubadused, vastuolud, hääletused ja kõik allikad. Umbes 155 lehekülge."),
    ("Erakondade_valimislubaduste_audit.xlsx", "Exceli tabel", "Kõik lubadused, filtrid ja valemid. Hea, kui tahad ise sorteerida või arvutada. Avaneb Excelis, LibreOffice'is ja Google Sheetsis."),
    ("Riigikogu_loppaaletused.csv", "Riigikogu hääletused (CSV)", "Kõik 598 lõpphääletust aastatel 2023–2026: kuidas iga fraktsioon hääletas. Avaneb Excelis."),
    ("Riigikogu_muud_haaletused.csv", "Riigikogu muud hääletused (CSV)", "Kõik 1369 muud täiskogu hääletust aastatel 2023–2026: eelnõude tagasilükkamised, muudatusettepanekud ja katkestamised fraktsioonide kaupa. Tagasilükkamisel tähendab „poolt” tagasilükkamise poolt. Avaneb Excelis."),
    ("Riigikogu_eelnoud.csv", "Riigikogu eelnõud (CSV)", "Kõik 1123 eelnõu aastatel 2023–2026: kes algatas, mis sai (vastu võetud, tagasi lükatud) ja lühikokkuvõte. Avaneb Excelis."),
    ("Erakondade_valimislubaduste_audit.csv", "Lubadused tabelina (CSV)", "Samad lubadused lihtsa tabelina. Avaneb Excelis."),
    ("Erakondade_valimislubaduste_audit.json", "Masinloetavad andmed (JSON)", "Programmeerijatele ja andmeanalüütikutele: kõik lubadused, koondtulemused ja metoodika."),
    ("Faktikontrolli_aruanne.md", "Faktikontrolli aruanne", "Mida sõltumatu kontroll üle vaatas ja mida parandas. Tekstifail."),
    ("valimislubadused_offline.html", "Võrguühenduseta versioon (HTML)", "See sama leht ühe failina. Töötab ka ilma internetita: lae alla ja ava brauseris."),
]


def size(fn):
    for d in (os.path.join(APP, "failid"), OUT):
        p = os.path.join(d, fn)
        if os.path.exists(p):
            b = os.path.getsize(p)
            return f"{b / 1048576:.1f} MB".replace(".", ",") if b > 1048576 else f"{max(1, round(b / 1024))} kB"
    return ""


files = [{"fail": f, "pealkiri": t, "kirjeldus": d, "vorming": f.rsplit(".", 1)[1].upper(), "suurus": size(f)} for f, t, d in FILES]
for name, obj in (("lubadused", [{k: r.get(k) for k in KEEP} for r in rows]), ("meta", meta), ("failid", files)):
    with open(os.path.join(DATA, name + ".json"), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
print("eksporditud", DATA, len(rows), "lubadust")
