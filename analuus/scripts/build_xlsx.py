#!/usr/bin/env python3
"""Koostab Erakondade_valimislubaduste_audit.xlsx (openpyxl, valemitega)."""
import json, os, sys, collections
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.formatting.rule import CellIsRule, FormulaRule, ColorScaleRule
from openpyxl.chart import BarChart, Reference
from openpyxl.worksheet.table import Table, TableStyleInfo

BASE = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(BASE, "out"); DATA = os.path.join(BASE, "data")


def jl(p, default=None):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


rows = jl(os.path.join(OUT, "lubadused.json"))["lubadused"]
koond = jl(os.path.join(OUT, "koond.json"))
leib = jl(os.path.join(OUT, "leibkonnad.json"), {})
koal = jl(os.path.join(DATA, "koalitsioonid.json"), {})
haal = jl(os.path.join(DATA, "haaletused.json"), {})
maj = jl(os.path.join(DATA, "majandus.json"), {})
top20 = jl(os.path.join(OUT, "top20.json"), [])

PARTIES = ["Reformierakond", "EKRE", "Keskerakond", "Eesti 200", "Isamaa", "SDE"]
SHEETNAME = {"Reformierakond": "Reformierakond", "EKRE": "EKRE", "Keskerakond": "Keskerakond",
             "Eesti 200": "Eesti200", "Isamaa": "Isamaa", "SDE": "SDE"}
STATUS_COL = collections.OrderedDict([
    ("TÄIDETUD", "C6EFCE"), ("OSALISELT TÄIDETUD", "FFEB9C"), ("ELLUVIIMISEL", "BDD7EE"),
    ("TÄITMATA", "F8CBAD"), ("VASTUPIDISELT TEGUTSETUD", "595959"), ("TÄHTAEG POLE SAABUNUD", "FCE4D6"),
    ("KONTROLLIMATU", "EDEDED"), ("ENNE VALIMISI TÄIDETUD", "E4DFEC")])
HEAT = collections.OrderedDict([
    ("Maksud", ["Maksupoliitika"]), ("Majandus", ["Majandus ja ettevõtlus", "Tööhõive ja palgad"]),
    ("Pensionid", ["Pensionid"]), ("Pered", ["Peretoetused ja sündimus"]),
    ("Haridus", ["Haridus", "Kõrgharidus ja teadus", "Eesti keel ja eestikeelne haridus"]),
    ("Tervishoid", ["Tervishoid", "Sotsiaalhoolekanne"]),
    ("Kaitse", ["Riigikaitse", "Siseturvalisus", "Elanikkonnakaitse"]),
    ("Energeetika", ["Energeetika", "Elektrihinnad"]),
    ("Regionaalpoliitika", ["Regionaalpoliitika", "Transport ja taristu", "Põllumajandus"]),
    ("Riigirahandus", ["Riigieelarve ja riigivõlg"])])
DOM2HEAT = {d: g for g, ds in HEAT.items() for d in ds}

F = "Arial"
HFONT = Font(name=F, bold=True, color="FFFFFF", size=10)
HFILL = PatternFill("solid", fgColor="1F3864")
BF = Font(name=F, size=10)
BOLD = Font(name=F, size=10, bold=True)
TITLE = Font(name=F, size=14, bold=True)
LINK = Font(name=F, size=10, color="0563C1", underline="single")
WRAP = Alignment(wrap_text=True, vertical="top")
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)

wb = Workbook()


def header(ws, r, cols, widths=None):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(r, i, c); cell.font = HFONT; cell.fill = HFILL
        cell.alignment = Alignment(wrap_text=True, vertical="center"); cell.border = BORDER
    if widths:
        for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w
    ws.row_dimensions[r].height = 30


def put(ws, r, c, v, font=BF, wrap=True, fmt=None, link=None):
    if isinstance(v, (list, dict)): v = json.dumps(v, ensure_ascii=False)
    if isinstance(v, str) and len(v) > 32000: v = v[:32000]
    if isinstance(v, str) and v[:1] in "=+-@" and not v.startswith("=") : v = "'" + v
    cell = ws.cell(r, c, v); cell.font = font
    if wrap: cell.alignment = WRAP
    if fmt: cell.number_format = fmt
    if link and isinstance(link, str) and link.startswith("http") and len(link) < 2000:
        cell.hyperlink = link; cell.font = LINK
    return cell


def status_cf(ws, rng):
    for s, col in STATUS_COL.items():
        font = Font(name=F, size=10, color="FFFFFF", bold=True) if s == "VASTUPIDISELT TEGUTSETUD" else None
        ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[f'"{s}"'],
                                                      fill=PatternFill("solid", bgColor=col, fgColor=col), font=font))


# ---------- Kõik lubadused ----------
ALL = "Kõik lubadused"
COLS = [("ID", "id", 10), ("Erakond", "erakond", 14), ("Tüüp", "tyyp", 10), ("Valdkond", "valdkond", 20),
        ("Alamvaldkond", "alamvaldkond", 18), ("Neutraalne kokkuvõte", "kokkuvote", 50),
        ("Viide originaalile", "originaalsonastus_viide", 28), ("Programmi URL", "allika_url", 18),
        ("Lubaduse kuupäev", "lubaduse_kuupaev", 12), ("Algväärtus", "algvaartus", 10),
        ("Sihtväärtus", "sihtvaartus", 10), ("Ühik", "mootuhik", 12), ("Tähtaeg", "tahtaeg", 14),
        ("Tegelik väärtus", "tegelik_vaartus", 10), ("Viimane kontroll", "viimase_kontrolli_kuupaev", 12),
        ("Staatus", "staatus", 24), ("Täitmine %", "taitmise_protsent", 10), ("Hilinemine", "hilinemine", 12),
        ("Erakonna roll", "erakonna_roll", 20), ("Järjepidevus", "jarjepidevus", 18),
        ("Vastuolu liik", "vastuolu_liik", 18), ("Tõendusmaterjal", "toendusmaterjal", 60),
        ("Põhjendus", "pohjendus", 50), ("Usaldusväärsus", "usaldusvaarsus", 12),
        ("Allikas 1", None, 16), ("Allikas 2", None, 16), ("Allikas 3", None, 16), ("Kõik allikad", None, 30),
        ("Koondrühm", None, 16), ("Hinnatav (1/0)", None, 10), ("Kaal", None, 8)]
CI = {k: i for i, (_, k, _) in enumerate(COLS, 1) if k}
C_STATUS = L(CI["staatus"]); C_PARTY = L(CI["erakond"]); C_TYPE = L(CI["tyyp"]); C_CONS = L(CI["jarjepidevus"])
C_GRP = L(29); C_ASS = L(30); C_W = L(31)


def write_promises(ws, data, formulas=True):
    header(ws, 1, [c[0] for c in COLS], [c[2] for c in COLS])
    for r, p in enumerate(data, 2):
        for i, (_, k, _) in enumerate(COLS, 1):
            if k:
                v = p.get(k)
                put(ws, r, i, v, link=v if k == "allika_url" else None)
        urls = [u for u in p.get("allikate_urlid", []) if isinstance(u, str)]
        for j in range(3):
            if j < len(urls): put(ws, r, 25 + j, urls[j], link=urls[j])
        put(ws, r, 28, " | ".join(urls))
        put(ws, r, 29, DOM2HEAT.get(p.get("valdkond"), "Muu"))
        if formulas:
            s = f"{C_STATUS}{r}"
            put(ws, r, 30, f'=IF(OR({s}="TÄIDETUD",{s}="OSALISELT TÄIDETUD",{s}="ELLUVIIMISEL",{s}="TÄITMATA",'
                           f'{s}="VASTUPIDISELT TEGUTSETUD"),1,0)')
            put(ws, r, 31, f'=IF({s}="TÄIDETUD",Metoodika!$B$4,IF({s}="OSALISELT TÄIDETUD",Metoodika!$B$5,'
                           f'IF({s}="ELLUVIIMISEL",Metoodika!$B$6,0)))', fmt="0.00")
        ws.row_dimensions[r].height = 60
    n = len(data) + 1
    ws.freeze_panes = "G2"
    ws.auto_filter.ref = f"A1:{L(len(COLS))}{n}"
    status_cf(ws, f"{C_STATUS}2:{C_STATUS}{max(n, 2)}")
    return n


ws_dash = wb.active; ws_dash.title = "Dashboard"
ws_k = wb.create_sheet("Koondtulemused")
ws_all = wb.create_sheet(ALL)
N = write_promises(ws_all, rows)
A = f"'{ALL}'!"
rng = lambda col: f"{A}${col}$2:${col}${N}"

# ---------- Metoodika (kaalud on sisendlahtrid) ----------
ws_m = wb.create_sheet("Metoodika")

# ---------- Koondtulemused ----------
KC = ["Erakond", "Kokku (programm)", "Täidetud", "Osaliselt", "Elluviimisel", "Täitmata", "Vastupidiselt",
      "Tähtaeg ees", "Kontrollimatu", "Enne valimisi täidetud", "Hinnatavaid", "Range %", "Kaalutud %",
      "Kooskõlas", "Osaliselt kooskõlas", "Vastuolus", "Tõendamata", "Järjepidevus %", "Vastupidise tegevuse %",
      "Kampaanialubadusi", "Programmi katvus % (hinnang)"]
put(ws_k, 1, 1, "Koondtulemused (ainult ametliku programmi lubadused; kampaanialubadused eraldi veerus)", TITLE, wrap=False)
header(ws_k, 3, KC, [16] + [12] * (len(KC) - 1))
ST = list(STATUS_COL.keys())
for i, p in enumerate(PARTIES):
    r = 4 + i
    put(ws_k, r, 1, p, BOLD)
    base = f'{rng(C_PARTY)},$A{r},{rng(C_TYPE)},"programm"'
    put(ws_k, r, 2, f"=COUNTIFS({base})")
    for j, s in enumerate(ST):
        put(ws_k, r, 3 + j, f'=COUNTIFS({base},{rng(C_STATUS)},"{s}")')
    put(ws_k, r, 11, f"=SUM(C{r}:G{r})")
    put(ws_k, r, 12, f'=IF(K{r}=0,"",C{r}/K{r})', fmt="0.0%")
    put(ws_k, r, 13, f'=IF(K{r}=0,"",SUMIFS({rng(C_W)},{rng(C_PARTY)},$A{r},{rng(C_TYPE)},"programm")/K{r})', fmt="0.0%")
    for j, s in enumerate(["KOOSKÕLAS", "OSALISELT KOOSKÕLAS", "VASTUOLUS", "TÕENDAMATA"]):
        put(ws_k, r, 14 + j, f'=COUNTIFS({base},{rng(C_CONS)},"{s}")')
    put(ws_k, r, 18, f'=IF(SUM(N{r}:P{r})=0,"",(N{r}+0.5*O{r})/SUM(N{r}:P{r}))', fmt="0.0%")
    put(ws_k, r, 19, f'=IF(SUM(N{r}:P{r})=0,"",P{r}/SUM(N{r}:P{r}))', fmt="0.0%")
    put(ws_k, r, 20, f'=COUNTIFS({rng(C_PARTY)},$A{r},{rng(C_TYPE)},"kampaania")')
    pref = {"Reformierakond": "REF", "EKRE": "EKRE", "Keskerakond": "KESK", "Eesti 200": "E200", "Isamaa": "ISA", "SDE": "SDE"}[p]
    kat = ((koond.get("meta", {}).get(pref) or {}).get("katvus") or {}).get("hinnanguline_katvus_protsent")
    put(ws_k, r, 21, kat)
r = 4 + len(PARTIES)
put(ws_k, r, 1, "KOKKU", BOLD)
for c in list(range(2, 12)) + [14, 15, 16, 17, 20]:
    put(ws_k, r, c, f"=SUM({L(c)}4:{L(c)}{r-1})", BOLD)
put(ws_k, r + 1, 1, "Kontroll: staatuste summa = kokku", BF, wrap=False)
for i in range(len(PARTIES)):
    put(ws_k, r + 1, 2 + i, f'=IF(SUM(C{4+i}:J{4+i})=B{4+i},"OK","VIGA")')
ws_k.conditional_formatting.add(f"M4:M{r-1}", ColorScaleRule(start_type="num", start_value=0, start_color="F8696B",
                                mid_type="num", mid_value=0.5, mid_color="FFEB84", end_type="num", end_value=1, end_color="63BE7B"))
ws_k.freeze_panes = "B4"

# Heatmap
hr = r + 4
put(ws_k, hr - 1, 1, "Valdkondlik võrdlus: kaalutud täitmise määr (tühi = hinnatavaid lubadusi pole)", BOLD, wrap=False)
header(ws_k, hr, ["Erakond"] + list(HEAT.keys()))
for i, p in enumerate(PARTIES):
    rr = hr + 1 + i
    put(ws_k, rr, 1, p, BOLD)
    for j, g in enumerate(HEAT.keys()):
        cond = f'{rng(C_PARTY)},$A{rr},{rng(C_TYPE)},"programm",{rng(C_GRP)},"{g}"'
        put(ws_k, rr, 2 + j, f'=IF(SUMIFS({rng(C_ASS)},{cond})=0,"",SUMIFS({rng(C_W)},{cond})/SUMIFS({rng(C_ASS)},{cond}))', fmt="0%")
ws_k.conditional_formatting.add(f"B{hr+1}:{L(1+len(HEAT))}{hr+len(PARTIES)}",
    ColorScaleRule(start_type="num", start_value=0, start_color="F8696B", mid_type="num", mid_value=0.5,
                   mid_color="FFEB84", end_type="num", end_value=1, end_color="63BE7B"))
nr = hr + len(PARTIES) + 2
put(ws_k, nr, 1, "Hinnatavate lubaduste arv valdkonniti (väike arv = ebausaldusväärne protsent)", BOLD, wrap=False)
header(ws_k, nr + 1, ["Erakond"] + list(HEAT.keys()))
for i, p in enumerate(PARTIES):
    rr = nr + 2 + i
    put(ws_k, rr, 1, p, BOLD)
    for j, g in enumerate(HEAT.keys()):
        put(ws_k, rr, 2 + j, f'=SUMIFS({rng(C_ASS)},{rng(C_PARTY)},$A{rr},{rng(C_TYPE)},"programm",{rng(C_GRP)},"{g}")')
# Tundlikkus (Pythonis arvutatud, staatiline)
tr = nr + len(PARTIES) + 4
put(ws_k, tr, 1, "Tundlikkusanalüüs: kaalutud määr (%) eri kaaludega (arvutatud Pythonis, staatilised väärtused)", BOLD, wrap=False)
sens = koond.get("tundlikkus", {})
keys = list(next(iter(sens.values())).keys()) if sens else []
header(ws_k, tr + 1, ["Erakond"] + keys)
for i, (p, vals) in enumerate(sens.items()):
    put(ws_k, tr + 2 + i, 1, p, BOLD)
    for j, k in enumerate(keys): put(ws_k, tr + 2 + i, 2 + j, vals[k], fmt="0.0")
rr = tr + 3 + len(sens)
put(ws_k, rr, 1, "Järjestus", BOLD)
for j, k in enumerate(keys): put(ws_k, rr, 2 + j, " > ".join(koond.get("jarjestused", {}).get(k, [])))
ws_k.row_dimensions[rr].height = 75

# ---------- Erakondade lehed ----------
for p in PARTIES:
    ws = wb.create_sheet(SHEETNAME[p])
    write_promises(ws, [x for x in rows if x["erakond"] == p], formulas=False)

# ---------- Hääletused ----------
ws = wb.create_sheet("Hääletused")
HC = [("Eelnõu nr", "eelnou_nr", 12), ("Nimetus", "nimetus", 40), ("Algataja", "algataja", 18),
      ("Algatatud", "algatamise_kuupaev", 12), ("Vastu võetud", "vastuvotmise_kuupaev", 12),
      ("Jõustus", "joustumise_kuupaev", 14), ("Usaldushääletus", "usaldushaaletus", 10),
      ("Koondeelnõu", "koondeelnou", 10), ("Poolt", "poolt_kokku", 8), ("Vastu", "vastu_kokku", 8),
      ("Erapooletuid", "erapooletuid", 8), ("Hääletus erakonniti", "haaletus_erakonniti", 50),
      ("Sisu", "sisu_kokkuvote", 50), ("Seotud teemad", "seotud_lubaduste_teemad", 25),
      ("Märkused", "markused", 40), ("Allikas 1", None, 18), ("Allikas 2", None, 18)]
header(ws, 1, [c[0] for c in HC], [c[2] for c in HC])
hl = haal if isinstance(haal, list) else (haal.get("haaletused") or haal.get("eelnoud") or [])
for r, h in enumerate(hl, 2):
    for i, (_, k, _) in enumerate(HC, 1):
        if not k: continue
        v = h.get(k)
        if isinstance(v, bool): v = "jah" if v else "ei"
        if isinstance(v, dict): v = "; ".join(f"{a}: {b}" for a, b in v.items())
        if isinstance(v, list): v = ", ".join(map(str, v))
        put(ws, r, i, v)
    us = [u for u in (h.get("allikad") or []) if isinstance(u, str)]
    for j in range(2):
        if j < len(us): put(ws, r, 16 + j, us[j], link=us[j])
    ws.row_dimensions[r].height = 75
ws.freeze_panes = "C2"; ws.auto_filter.ref = f"A1:{L(len(HC))}{max(2, len(hl)+1)}"
if not hl: put(ws, 2, 1, "Hääletuste andmestik puudub.")


# ---------- Riigikogu lõpphääletused (API) ----------
rk = jl(os.path.join(DATA, "rk_loppaaletused.json"), {}).get("haaletused", [])
if rk:
    ws = wb.create_sheet("RK lõpphääletused")
    PP = ["Reformierakond", "Eesti 200", "SDE", "Isamaa", "Keskerakond", "EKRE", "Fraktsioonitud"]
    header(ws, 1, ["Kuupäev", "Eelnõu", "Pealkiri", "Poolt", "Vastu", "Erap."] + PP + ["Allikas (API)"],
           [11, 10, 60, 7, 7, 7] + [14] * 7 + [18])
    for r_, h in enumerate(rk, 2):
        vals = [h["kuupaev"], h.get("eelnou_nr"), h.get("pealkiri"), h.get("poolt"), h.get("vastu"), h.get("erapooletuid")]
        for i, v in enumerate(vals, 1): put(ws, r_, i, v, wrap=(i == 3))
        for j, p_ in enumerate(PP):
            fc = h["fraktsioonid"].get(p_)
            if fc is None: continue
            put(ws, r_, 7 + j, f'{h["fraktsiooni_seisukoht"].get(p_)} ({fc.get("poolt", 0)}/{fc.get("vastu", 0)}/{fc.get("erapooletu", 0)})', wrap=False)
        put(ws, r_, 7 + len(PP), h["api_url"], link=h["api_url"], wrap=False)
    n = len(rk) + 1
    ws.freeze_panes = "D2"; ws.auto_filter.ref = f"A1:{L(7 + len(PP))}{n}"
    for col in range(7, 7 + len(PP)):
        c = L(col)
        ws.conditional_formatting.add(f"{c}2:{c}{n}", FormulaRule(formula=[f'LEFT({c}2,5)="poolt"'], fill=PatternFill("solid", bgColor="C6EFCE", fgColor="C6EFCE")))
        ws.conditional_formatting.add(f"{c}2:{c}{n}", FormulaRule(formula=[f'LEFT({c}2,5)="vastu"'], fill=PatternFill("solid", bgColor="F8CBAD", fgColor="F8CBAD")))
    put(ws, n + 2, 3, "Allikas: Riigikogu avaandmete API (api.riigikogu.ee), XV koosseisu lõpphääletused. Sulgudes poolt/vastu/erapooletu. Fraktsiooni seisukoht = üle poole fraktsiooni liikmetest; 'ei osalenud' = üle poole ei hääletanud või puudus. Kas eelnõu võeti vastu, vaata eelnõu lehelt.", wrap=False)


# ---------- Riigikogu eelnõud (API) ----------
ee = jl(os.path.join(DATA, "rk_eelnoud.json"), {}).get("eelnoud", [])
if ee:
    ws = wb.create_sheet("RK eelnõud")
    header(ws, 1, ["Eelnõu", "Pealkiri", "Algatatud", "Seis", "Algatajate fraktsioonid", "Algatajad", "Kokkuvõte", "Riigikogu leht"],
           [10, 55, 11, 16, 22, 30, 60, 18])
    for r_, h in enumerate(ee, 2):
        vals = [h["eelnou_nr"], h["pealkiri"], h["algatatud"], h["seis"], ", ".join(h["algatajate_fraktsioonid"]),
                "; ".join(h["algatajad"])[:500], h["kokkuvote"][:600]]
        for i, v in enumerate(vals, 1): put(ws, r_, i, v, wrap=(i in (2, 7)))
        put(ws, r_, 8, h["url"], link=h["url"], wrap=False)
    n = len(ee) + 1
    ws.freeze_panes = "C2"; ws.auto_filter.ref = f"A1:H{n}"
    ws.conditional_formatting.add(f"D2:D{n}", CellIsRule(operator="equal", formula=['"vastu võetud"'], fill=PatternFill("solid", bgColor="C6EFCE", fgColor="C6EFCE")))
    ws.conditional_formatting.add(f"D2:D{n}", CellIsRule(operator="equal", formula=['"tagasi lükatud"'], fill=PatternFill("solid", bgColor="F8CBAD", fgColor="F8CBAD")))
    put(ws, n + 2, 2, "Allikas: Riigikogu avaandmete API (api.riigikogu.ee), XV koosseisu kõik eelnõud. Üksikliikmete algatatud eelnõude fraktsioon on liikme fraktsioon algatamise ajal.", wrap=False)

# ---------- Vastupidised otsused ----------
ws = wb.create_sheet("Vastupidised otsused")
VC = ["ID", "Erakond", "Tüüp", "Valdkond", "Lubadus (kokkuvõte)", "Staatus", "Järjepidevus", "Vastuolu liik",
      "Erakonna roll", "Tõendid (otsus, kuupäev, hääletus)", "Põhjendus", "Usaldusväärsus", "Allikas 1", "Allikas 2"]
header(ws, 1, VC, [10, 14, 10, 18, 45, 22, 16, 20, 18, 60, 50, 12, 18, 18])
contra = [x for x in rows if x["staatus"] == "VASTUPIDISELT TEGUTSETUD" or x["jarjepidevus"] == "VASTUOLUS"]
for r, x in enumerate(contra, 2):
    vals = [x["id"], x["erakond"], x["tyyp"], x["valdkond"], x.get("kokkuvote"), x["staatus"], x["jarjepidevus"],
            x.get("vastuolu_liik"), x.get("erakonna_roll"), x.get("toendusmaterjal"), x.get("pohjendus"), x.get("usaldusvaarsus")]
    for i, v in enumerate(vals, 1): put(ws, r, i, v)
    us = x.get("allikate_urlid", [])
    for j in range(2):
        if j < len(us): put(ws, r, 13 + j, us[j], link=us[j])
    ws.row_dimensions[r].height = 90
status_cf(ws, f"F2:F{max(2, len(contra)+1)}")
ws.freeze_panes = "E2"; ws.auto_filter.ref = f"A1:N{max(2, len(contra)+1)}"
if top20:
    r0 = len(contra) + 4
    put(ws, r0, 1, "Erakondadeülene järjestus: kõige selgemalt tõendatud vastuolud (punktisumma metoodika lehel Metoodika)", BOLD, wrap=False)
    header(ws, r0 + 1, ["Koht", "ID", "Erakond", "Lubadus", "Otsesus (0–3)", "Mõjutatud inimesed (0–3)", "Rahaline mõju (0–3)",
                        "Tõendite kvaliteet (0–3)", "Otsustusõigus (0–3)", "Punkte"])
    for i, t in enumerate(top20):
        rr = r0 + 2 + i
        for j, k in enumerate(["koht", "id", "erakond", "kokkuvote", "otsesus", "inimesed", "raha", "toendid", "otsustusoigus"], 1):
            put(ws, rr, j, t.get(k))
        put(ws, rr, 10, f"=SUM(E{rr}:I{rr})")

# ---------- Koalitsioonid ----------
ws = wb.create_sheet("Koalitsioonid")
put(ws, 1, 1, "Valitsused 05.03.2023–12.12.2026", TITLE, wrap=False)
header(ws, 2, ["Valitsus", "Peaminister", "Algus", "Lõpp", "Erakonnad", "Märkused", "Allikas"], [40, 16, 12, 12, 30, 70, 20])
r = 3
for g in koal.get("valitsused", []):
    for i, v in enumerate([g.get("nimi"), g.get("peaminister"), g.get("algus"), g.get("lopp") or "ametis",
                           ", ".join(g.get("erakonnad", [])), g.get("markused")], 1): put(ws, r, i, v)
    al = g.get("allikad") or []
    if al: put(ws, r, 7, al[0], link=al[0])
    r += 1
r += 1
put(ws, r, 1, "Erakondade aeg valitsuses ja opositsioonis", BOLD, wrap=False); r += 1
header(ws, r, ["Erakond", "Päevi valitsuses", "Päevi opositsioonis", "Osakaal valitsuses", "Ministeeriumid", "Märkused"])
r += 1
for e in koal.get("erakonnad", []):
    put(ws, r, 1, e.get("erakond"), BOLD); put(ws, r, 2, e.get("paevi_valitsuses")); put(ws, r, 3, e.get("paevi_opositsioonis"))
    put(ws, r, 4, f'=IF(B{r}+C{r}=0,"",B{r}/(B{r}+C{r}))', fmt="0.0%")
    put(ws, r, 5, "; ".join(e.get("ministeeriumid", []))); put(ws, r, 6, e.get("markused")); r += 1
r += 1
put(ws, r, 1, "Ministrid", BOLD, wrap=False); r += 1
header(ws, r, ["Nimi", "Erakond", "Ametikoht", "Ministeerium", "Algus", "Lõpp", "Allikas"]); r += 1
for m in koal.get("ministrid", []):
    for i, k in enumerate(["nimi", "erakond", "ametikoht", "ministeerium", "algus", "lopp"], 1): put(ws, r, i, m.get(k) or ("ametis" if k == "lopp" else None))
    put(ws, r, 7, m.get("allikas"), link=m.get("allikas")); r += 1
r += 1
put(ws, r, 1, "Fraktsioonide muutused", BOLD, wrap=False); r += 1
header(ws, r, ["Kuupäev", "Kirjeldus", "Allikas"]); r += 1
for f in koal.get("fraktsioonide_muutused", []):
    put(ws, r, 1, f.get("kuupaev")); c = put(ws, r, 2, f.get("kirjeldus")); put(ws, r, 3, f.get("allikas"), link=f.get("allikas"))
    ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=3); r += 1
put(ws, r + 1, 1, koal.get("markused"))
ws.merge_cells(start_row=r + 1, start_column=1, end_row=r + 1, end_column=6); ws.row_dimensions[r + 1].height = 160

# ---------- Majandusnäitajad ----------
ws = wb.create_sheet("Majandusnäitajad")
header(ws, 1, ["Näitaja", "Ühik", "Periood", "Väärtus", "Liik (tegelik/prognoos)", "Allikas", "Märkused"], [38, 20, 26, 40, 14, 22, 60])
r = 2
for n in maj.get("naitajad", []):
    first = True
    for v in n.get("vaartused", []):
        put(ws, r, 1, n.get("naitaja"), BOLD if first else BF); put(ws, r, 2, n.get("uhik")); put(ws, r, 3, v.get("periood"))
        put(ws, r, 4, v.get("vaartus")); put(ws, r, 5, v.get("liik")); put(ws, r, 6, v.get("allikas_url"), link=v.get("allikas_url"))
        if first: put(ws, r, 7, n.get("markused"))
        first = False; r += 1
ws.freeze_panes = "A2"; ws.auto_filter.ref = f"A1:G{max(2, r-1)}"
ws.conditional_formatting.add(f"E2:E{max(2, r-1)}", CellIsRule(operator="equal", formula=['"prognoos"'], fill=PatternFill("solid", bgColor="FFEB9C", fgColor="FFEB9C")))

# ---------- Leibkondade mõju ----------
ws = wb.create_sheet("Leibkondade mõju")
put(ws, 1, 1, "Maksu- ja toetusreeglite muutuse mõju näidisleibkondadele: 2023 vs 2026 (sama brutopalk)", TITLE, wrap=False)
LC = ["Leibkond", "Bruto kuus kokku", "Lapsi", "Netopalk 2023", "Toetused 2023", "Netopalk 2026", "Toetused 2026",
      "Otsene mõju kuus", "Otsene mõju aastas", "Käibemaksu hinnang kuus", "Käibemaksu hinnang aastas", "Kokku kuus", "Kokku aastas"]
header(ws, 3, LC, [46] + [14] * 12)
r = 4
for h in leib.get("leibkonnad", []):
    put(ws, r, 1, h["leibkond"], BOLD)
    for i, k in enumerate(["bruto_kuus", "lapsi", "neto_2023", "toetused_2023", "neto_2026", "toetused_2026"], 2):
        put(ws, r, i, h[k], fmt="#,##0.00" if i != 3 else "0")
    put(ws, r, 8, f"=(F{r}+G{r})-(D{r}+E{r})", fmt="#,##0.00"); put(ws, r, 9, f"=H{r}*12", fmt="#,##0.00")
    put(ws, r, 10, h["kaibemaksu_hinnang_kuus"], fmt="#,##0.00"); put(ws, r, 11, f"=J{r}*12", fmt="#,##0.00")
    put(ws, r, 12, f"=H{r}+J{r}", fmt="#,##0.00"); put(ws, r, 13, f"=L{r}*12", fmt="#,##0.00"); r += 1
pz = leib.get("pensionar")
if pz:
    r += 1
    header(ws, r, ["Pensionär", "Pension 2023", "Pension 2026", "Neto 2023", "Neto 2026", "Tulumaks 2026 kuus",
                   "Nominaalne netomuutus kuus", "Käibemaksu hinnang kuus", "Käibemaksu hinnang aastas"])
    r += 1
    put(ws, r, 1, pz["leibkond"], BOLD)
    for i, k in enumerate(["pension_2023", "pension_2026", "neto_2023", "neto_2026", "tulumaks_2026_kuus"], 2): put(ws, r, i, pz[k], fmt="#,##0.00")
    put(ws, r, 7, f"=E{r}-D{r}", fmt="#,##0.00"); put(ws, r, 8, pz["kaibemaksu_hinnang_kuus"], fmt="#,##0.00"); put(ws, r, 9, f"=H{r}*12", fmt="#,##0.00")
    r += 1
r += 1
put(ws, r, 1, "Eeldused", BOLD); r += 1
for e in leib.get("eeldused", []):
    put(ws, r, 1, e); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=10); ws.row_dimensions[r].height = 28; r += 1
ws.conditional_formatting.add("H4:M9", CellIsRule(operator="lessThan", formula=["0"], font=Font(name=F, size=10, color="C00000")))

# ---------- Metoodika sisu ----------
ws = ws_m
ws.column_dimensions["A"].width = 44; ws.column_dimensions["B"].width = 16; ws.column_dimensions["C"].width = 90
put(ws, 1, 1, "Metoodika", TITLE, wrap=False)
put(ws, 3, 1, "Kaalud (muudetavad sisendid, sinine)", BOLD)
for i, (n, v) in enumerate([("Täidetud", 1), ("Osaliselt täidetud", 0.5), ("Elluviimisel", 0.25)]):
    put(ws, 4 + i, 1, n); c = put(ws, 4 + i, 2, v, Font(name=F, size=10, color="0000FF"), fmt="0.00")
    c.fill = PatternFill("solid", fgColor="FFFF00")
put(ws, 4, 3, "Muuda neid lahtreid: lehe Koondtulemused kaalutud määr ja valdkondlik võrdlus arvutuvad ümber.")
txt = jl(os.path.join(OUT, "metoodika.json"), [])
r = 9
for sec in txt:
    put(ws, r, 1, sec["pealkiri"], BOLD); put(ws, r, 3, sec["tekst"]); ws.row_dimensions[r].height = max(30, 15 * (len(sec["tekst"]) // 110 + 1)); r += 1
r += 1
put(ws, r, 1, "Programmide katvus", BOLD); r += 1
header(ws, r, ["Erakond", "Katvus % (hinnang)", "Programm, märkused"]); r += 1
for pref, m in (koond.get("meta") or {}).items():
    k = m.get("katvus") or {}; pg = m.get("programm") or {}
    put(ws, r, 1, m.get("erakond"), BOLD); put(ws, r, 2, k.get("hinnanguline_katvus_protsent"))
    put(ws, r, 3, f"{pg.get('pealkiri','')} | {pg.get('url','')} | Peatükke kaetud {k.get('peatykke_kaetud')}/{k.get('peatykke_kokku')}. {k.get('markused','')} Muudetud pärast valimisi: {pg.get('muudetud_parast_valimisi')}")
    ws.row_dimensions[r].height = 120; r += 1

# ---------- Allikad ----------
ws = wb.create_sheet("Allikad")
header(ws, 1, ["URL", "Domeen", "Tase", "Viidatud kirjetes (arv)", "Kirjed"], [70, 24, 10, 12, 60])
src = collections.OrderedDict()
def add(u, ref):
    if isinstance(u, str) and u.startswith("http"): src.setdefault(u, []).append(ref)
for x in rows:
    add(x.get("allika_url"), x["id"])
    for u in x.get("allikate_urlid", []): add(u, x["id"])
for h in hl:
    for u in h.get("allikad") or []: add(u, "hääletus " + str(h.get("eelnou_nr") or ""))
for n in maj.get("naitajad", []):
    for v in n.get("vaartused", []): add(v.get("allikas_url"), "majandus")
for g in koal.get("valitsused", []):
    for u in g.get("allikad") or []: add(u, "koalitsioonid")
for m in koal.get("ministrid", []): add(m.get("allikas"), "koalitsioonid")
T1 = ["riigiteataja.ee", "riigikogu.ee", "valitsus.ee", "fin.ee", "stat.ee", "emta.ee", "riigikontroll.ee", "eestipank.ee",
      "sotsiaalkindlustusamet.ee", "tervisekassa.ee", "hm.ee", "sm.ee", "kaitseministeerium.ee", "valimised.ee",
      "europa.eu", "oecd.org", "kliimaministeerium.ee", "mkm.ee", "president.ee", "riigikohus.ee", "elering.ee", "agri.ee", "siseministeerium.ee"]
T2 = ["err.ee", "eelarvenoukogu.ee", "arenguseire.ee", "praxis.ee", "ut.ee", "taltech.ee", "tlu.ee"]
def tier(dom):
    if any(dom == t or dom.endswith("." + t) for t in T1): return 1
    if any(dom == t or dom.endswith("." + t) for t in T2): return 2
    return 3
from urllib.parse import urlparse
for r, (u, refs) in enumerate(src.items(), 2):
    dom = urlparse(u).netloc.replace("www.", "")
    put(ws, r, 1, u, link=u, wrap=False); put(ws, r, 2, dom); put(ws, r, 3, tier(dom)); put(ws, r, 4, len(refs))
    put(ws, r, 5, ", ".join(sorted(set(refs)))[:500], wrap=False)
ws.freeze_panes = "A2"; ws.auto_filter.ref = f"A1:E{max(2, len(src)+1)}"

# ---------- Dashboard ----------
ws = ws_dash
ws.column_dimensions["A"].width = 20
for c in "BCDEFGHIJ": ws.column_dimensions[c].width = 14
put(ws, 1, 1, "Eesti erakondade 2023. aasta Riigikogu valimislubaduste audit", Font(name=F, size=16, bold=True), wrap=False)
put(ws, 2, 1, "Seis 12.12.2026. Analüüsiperiood 05.03.2023–12.12.2026. Arvud arvutuvad lehelt 'Kõik lubadused'.", BF, wrap=False)
header(ws, 4, ["Erakond", "Lubadusi (programm)", "Hinnatavaid", "Täidetud", "Vastupidiselt", "Range %", "Kaalutud %", "Järjepidevus %", "Päevi valitsuses", "Katvus %"])
gd = {e.get("erakond"): e.get("paevi_valitsuses") for e in koal.get("erakonnad", [])}
for i, p in enumerate(PARTIES):
    r = 5 + i; kr = 4 + i
    put(ws, r, 1, p, BOLD)
    for c, ref, fmt in [(2, "B", "0"), (3, "K", "0"), (4, "C", "0"), (5, "G", "0"), (6, "L", "0.0%"), (7, "M", "0.0%"), (8, "R", "0.0%"), (10, "U", "0")]:
        put(ws, r, c, f"=Koondtulemused!{ref}{kr}", fmt=fmt)
    put(ws, r, 9, gd.get(p))
ws.conditional_formatting.add("G5:G10", ColorScaleRule(start_type="num", start_value=0, start_color="F8696B", mid_type="num", mid_value=0.5, mid_color="FFEB84", end_type="num", end_value=1, end_color="63BE7B"))
put(ws, 12, 1, "NB! Protsendid ei ole erakondade vahel otse võrreldavad: programmide katvus, kontrollimatute lubaduste osakaal ja "
               "valitsuses oldud aeg erinevad. Loe lehte Metoodika.", Font(name=F, size=10, bold=True, color="C00000"), wrap=False)
ch = BarChart(); ch.type = "col"; ch.title = "Kaalutud ja range täitmise määr"; ch.roundedCorners = False
ch.add_data(Reference(ws, min_col=6, max_col=7, min_row=4, max_row=10), titles_from_data=True)
ch.set_categories(Reference(ws, min_col=1, min_row=5, max_row=10))
ch.legend.overlay = False; ch.title.overlay = False if hasattr(ch.title, "overlay") else None
ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.number_format = "0%"; ch.height = 9; ch.width = 18
ws.add_chart(ch, "A14")
put(ws, 34, 1, "Staatuste jaotus (programm)", BOLD, wrap=False)
header(ws, 35, ["Erakond"] + ["Täidetud", "Osaliselt", "Elluviimisel", "Täitmata", "Vastupidiselt", "Tähtaeg ees", "Kontrollimatu", "Enne valimisi"])
for i, p in enumerate(PARTIES):
    put(ws, 36 + i, 1, p, BOLD)
    for j in range(8): put(ws, 36 + i, 2 + j, f"=Koondtulemused!{L(3+j)}{4+i}")
ch2 = BarChart(); ch2.type = "bar"; ch2.grouping = "percentStacked"; ch2.overlap = 100; ch2.title = "Staatuste jaotus"; ch2.roundedCorners = False
ch2.add_data(Reference(ws, min_col=2, max_col=9, min_row=35, max_row=41), titles_from_data=True)
ch2.set_categories(Reference(ws, min_col=1, min_row=36, max_row=41))
ch2.legend.overlay = False; ch2.x_axis.delete = False; ch2.y_axis.delete = False; ch2.height = 9; ch2.width = 22
cols = ["63BE7B", "FFD966", "5B9BD5", "F4B183", "404040", "F8CBAD", "BFBFBF", "B4A7D6"]
for s, c in zip(ch2.series, cols):
    s.graphicalProperties.solidFill = c
ws.add_chart(ch2, "A43")

order = ["Dashboard", "Koondtulemused", ALL] + [SHEETNAME[p] for p in PARTIES] + ["Hääletused", "RK lõpphääletused", "RK eelnõud", "Vastupidised otsused",
         "Koalitsioonid", "Majandusnäitajad", "Leibkondade mõju", "Metoodika", "Allikad"]
wb._sheets = [wb[n] for n in order]
out = os.path.join(OUT, "Erakondade_valimislubaduste_audit.xlsx")
wb.save(out)
print("salvestatud", out, "ridu", len(rows), "allikaid", len(src), "vastuolusid", len(contra), "hääletusi", len(hl))
