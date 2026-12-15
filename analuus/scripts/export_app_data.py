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

def _count(fn, key):
    try:
        return len(json.load(open(os.path.join(BASE, "data", fn), encoding="utf-8"))[key])
    except (OSError, KeyError, ValueError):
        return None


N_FINAL, N_OTHER, N_BILLS = _count("rk_loppaaletused.json", "haaletused"), _count("rk_muud_haaletused.json", "haaletused"), _count("rk_eelnoud.json", "eelnoud")
en_num = lambda n: f"{n:,}"

# (fail, pealkiri, kirjeldus, pealkiri inglise keeles, kirjeldus inglise keeles)
FILES = [
    ("Erakondade_valimislubaduste_audit.pdf", "Täielik raport (PDF)", "Kõige parem lugemiseks. Kokkuvõte, metoodika, iga erakonna lubadused, vastuolud, hääletused ja kõik allikad. Umbes 170 lehekülge.",
     "Full report (PDF, in Estonian)", "Best for reading: summary, methodology, each party's promises, contradictions, votes and all sources. About 170 pages."),
    ("Erakondade_valimislubaduste_audit.xlsx", "Exceli tabel", "Kõik lubadused, filtrid ja valemid. Hea, kui tahad ise sorteerida või arvutada. Avaneb Excelis, LibreOffice'is ja Google Sheetsis.",
     "Excel workbook (in Estonian)", "All promises with filters and formulas, for your own sorting and calculations. Opens in Excel, LibreOffice and Google Sheets."),
    ("Riigikogu_loppaaletused.csv", "Riigikogu hääletused (CSV)", f"Kõik {N_FINAL} lõpphääletust aastatel 2023–2026: kuidas iga fraktsioon hääletas. Avaneb Excelis.",
     "Riigikogu final votes (CSV)", f"All {en_num(N_FINAL or 0)} final votes in 2023–2026 and how each faction voted. Opens in Excel."),
    ("Riigikogu_muud_haaletused.csv", "Riigikogu muud hääletused (CSV)", f"Kõik {N_OTHER} muud täiskogu hääletust aastatel 2023–2026: eelnõude tagasilükkamised, muudatusettepanekud ja katkestamised fraktsioonide kaupa. Tagasilükkamisel tähendab „poolt” tagasilükkamise poolt. Avaneb Excelis.",
     "Other Riigikogu votes (CSV)", f"All {en_num(N_OTHER or 0)} other plenary votes in 2023–2026 by faction: rejections of bills, amendments and suspended readings. On a rejection vote, “poolt” (for) means for rejecting the bill. Opens in Excel."),
    ("Riigikogu_eelnoud.csv", "Riigikogu eelnõud (CSV)", f"Kõik {N_BILLS} eelnõu aastatel 2023–2026: kes algatas, mis sai (vastu võetud, tagasi lükatud) ja lühikokkuvõte. Avaneb Excelis.",
     "Riigikogu bills (CSV)", f"All {en_num(N_BILLS or 0)} bills in 2023–2026: who initiated them, what happened (adopted, rejected) and a short summary. Opens in Excel."),
    ("Erakondade_valimislubaduste_audit.csv", "Lubadused tabelina (CSV)", "Samad lubadused lihtsa tabelina. Avaneb Excelis.",
     "Promises as a table (CSV, in Estonian)", "The same promises as a simple table. Opens in Excel."),
    ("Erakondade_valimislubaduste_audit.json", "Masinloetavad andmed (JSON)", "Programmeerijatele ja andmeanalüütikutele: kõik lubadused, koondtulemused ja metoodika.",
     "Machine-readable data (JSON)", "For developers and data analysts: all promises, summary results and methodology."),
    ("Faktikontrolli_aruanne.md", "Faktikontrolli aruanne", "Mida sõltumatu kontroll üle vaatas ja mida parandas. Tekstifail.",
     "Fact-check report (in Estonian)", "What the independent checks reviewed and corrected. Text file."),
    ("valimislubadused_offline.html", "Võrguühenduseta versioon (HTML)", "See sama leht ühe failina. Töötab ka ilma internetita: lae alla ja ava brauseris.",
     "Offline version (HTML, in Estonian)", "This page as a single file. Works without internet: download it and open it in a browser."),
]

def size(fn):
    for d in (os.path.join(APP, "failid"), OUT):
        p = os.path.join(d, fn)
        if os.path.exists(p):
            b = os.path.getsize(p)
            return f"{b / 1048576:.1f} MB".replace(".", ",") if b > 1048576 else f"{max(1, round(b / 1024))} kB"
    return ""


files = [{"fail": f, "pealkiri": t, "kirjeldus": d, "pealkiri_en": te, "kirjeldus_en": de, "vorming": f.rsplit(".", 1)[1].upper(), "suurus": size(f)}
         for f, t, d, te, de in FILES]

# Ingliskeelsed kokkuvõtted: tõlge läheb kaasa ainult siis, kui eestikeelne tekst pole pärast tõlkimist muutunud.
EN = {}
try:
    EN = json.load(open(os.path.join(BASE, "data", "en", "kokkuvote_en.json"), encoding="utf-8"))
except OSError:
    pass
out_rows, stale = [], []
for r in rows:
    o = {k: r.get(k) for k in KEEP}
    t = EN.get(r["id"])
    if t and t.get("et") == r.get("kokkuvote"):
        o["kokkuvote_en"] = t["en"]
    else:
        stale.append(r["id"])
    out_rows.append(o)
if stale:
    print("NB: ingliskeelne kokkuvõte puudub või on aegunud:", len(stale), ", ".join(stale[:20]))

# Ingliskeelsed üksikasjad (põhjendus, tõendid, lühiväljad) eraldi failis, mida laeb ainult ingliskeelne leht.
DETAIL_FIELDS = ("toendusmaterjal", "pohjendus", "alamvaldkond", "tahtaeg", "hilinemine", "mootuhik")
DET = {}
try:
    DET = json.load(open(os.path.join(BASE, "data", "en", "detail_en.json"), encoding="utf-8"))
except OSError:
    pass
detail_en, stale_d = {}, set()
for r in rows:
    tr = DET.get(r["id"], {})
    out = {}
    for fld in DETAIL_FIELDS:
        v = r.get(fld)
        if not isinstance(v, str) or not v.strip():
            continue
        t = tr.get(fld)
        if t and t.get("et") == v:
            out[fld] = t["en"]
        else:
            stale_d.add(r["id"])
    if out:
        detail_en[r["id"]] = out
if stale_d:
    print("NB: ingliskeelne põhjendus või tõend puudub või on aegunud:", len(stale_d), ", ".join(sorted(stale_d)[:20]))

# Muudatuste logi (uusim enne).
log = json.load(open(os.path.join(BASE, "data", "muudatused.json"), encoding="utf-8"))
log.sort(key=lambda e: e["kuupaev"], reverse=True)
for name, obj in (("lubadused", out_rows), ("meta", meta), ("failid", files), ("muudatused", log), ("detail_en", detail_en)):
    with open(os.path.join(DATA, name + ".json"), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
print("eksporditud", DATA, len(rows), "lubadust")
