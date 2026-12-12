#!/usr/bin/env python3
"""Koostab PDF-raporti (reportlab + matplotlib)."""
import json, os, sys, collections, html
from urllib.parse import urlparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, Table, TableStyle,
                                Image, NextPageTemplate, KeepTogether)
from reportlab.platypus.tableofcontents import TableOfContents

BASE = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(BASE, "out"); DATA = os.path.join(BASE, "data")
jl = lambda p, d=None: json.load(open(p, encoding="utf-8")) if os.path.exists(p) else d
rows = jl(f"{OUT}/lubadused.json")["lubadused"]
koond = jl(f"{OUT}/koond.json"); leib = jl(f"{OUT}/leibkonnad.json", {}); koal = jl(f"{DATA}/koalitsioonid.json", {})
haal = (jl(f"{DATA}/haaletused.json", {}) or {}).get("haaletused", []); maj = jl(f"{DATA}/majandus.json", {})
nar = jl(f"{OUT}/narratiiv.json", {}); top20 = jl(f"{OUT}/top20.json", []); met = jl(f"{OUT}/metoodika.json", [])

FD = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", FD + "DejaVuSans.ttf")); pdfmetrics.registerFont(TTFont("DVB", FD + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")
plt.rcParams["font.family"] = "DejaVu Sans"

PARTIES = ["Reformierakond", "EKRE", "Keskerakond", "Eesti 200", "Isamaa", "SDE"]
PCOL = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"]
ST = ["TÄIDETUD", "OSALISELT TÄIDETUD", "ELLUVIIMISEL", "TÄITMATA", "VASTUPIDISELT TEGUTSETUD", "TÄHTAEG POLE SAABUNUD",
      "KONTROLLIMATU", "ENNE VALIMISI TÄIDETUD"]
STS = ["Täidetud", "Osaliselt", "Elluviimisel", "Täitmata", "Vastupidiselt", "Tähtaeg ees", "Kontrollimatu", "Enne valimisi"]
SCOL = ["#008a17", "#f2a600", "#257de0", "#ec4647", "#2b2b2b", "#f47230", "#b5b5b5", "#6a4ce2"]
SBG = ["#C6EFCE", "#FFEB9C", "#BDD7EE", "#F8CBAD", "#595959", "#FCE4D6", "#EDEDED", "#E4DFEC"]
ASS = ST[:5]

S = lambda name, **k: ParagraphStyle(name, fontName=k.pop("fontName", "DV"), **k)
st_body = S("b", fontSize=9, leading=12.5, spaceAfter=5)
st_small = S("s", fontSize=7, leading=9)
st_tiny = S("t", fontSize=6, leading=7.5)
st_cell = S("c", fontSize=6.8, leading=8.4)
st_cellb = S("cb", fontSize=6.8, leading=8.4, fontName="DVB")
st_cellw = S("cw", fontSize=6.8, leading=8.4, fontName="DVB", textColor=colors.white)
st_hs = S("hs", fontSize=5.2, leading=6.4, fontName="DVB", textColor=colors.white)
HS = lambda cols: [Paragraph(esc(c), st_hs) for c in cols]
st_h1 = S("h1", fontSize=16, leading=20, spaceBefore=4, spaceAfter=8, fontName="DVB", textColor=colors.HexColor("#1F3864"))
st_h2 = S("h2", fontSize=12, leading=15, spaceBefore=8, spaceAfter=5, fontName="DVB", textColor=colors.HexColor("#1F3864"))
st_h3 = S("h3", fontSize=10, leading=13, spaceBefore=6, spaceAfter=3, fontName="DVB")
st_title = S("title", fontSize=24, leading=30, fontName="DVB", textColor=colors.HexColor("#1F3864"))
st_bul = S("bul", fontSize=9, leading=12.5, leftIndent=12, bulletIndent=2, spaceAfter=3)
st_note = S("note", fontSize=8, leading=10.5, textColor=colors.HexColor("#555555"), spaceAfter=5)

esc = lambda s: html.escape("" if s is None else str(s), quote=False)
P = lambda s, style=st_body: Paragraph(esc(s), style)
PR = lambda s, style=st_body: Paragraph(s, style)  # juba märgendatud


class Doc(BaseDocTemplate):
    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name in ("h1", "h2"):
            lvl = 0 if f.style.name == "h1" else 1
            key = "h%d" % id(f); self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(f.getPlainText(), key, level=lvl)
            self.notify("TOCEntry", (lvl, f.getPlainText(), self.page, key))


def footer(c, d):
    c.saveState(); c.setFont("DV", 7); c.setFillColor(colors.HexColor("#666666"))
    w = d.pagesize[0]
    c.drawString(15 * mm, 8 * mm, "Eesti erakondade 2023. a valimislubaduste audit · seis 12.12.2026")
    c.drawRightString(w - 15 * mm, 8 * mm, "lk %d" % d.page); c.restoreState()


out_pdf = f"{OUT}/Erakondade_valimislubaduste_audit.pdf"
doc = Doc(out_pdf, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=15 * mm, bottomMargin=15 * mm,
          title="Eesti erakondade 2023. aasta Riigikogu valimislubaduste audit", author="Sõltumatu audit (koostatud Claude'i abil)")
PW, PH = A4; LW, LH = landscape(A4)
doc.addPageTemplates([
    PageTemplate("P", [Frame(15 * mm, 15 * mm, PW - 30 * mm, PH - 30 * mm, id="p")], onPage=footer, pagesize=A4),
    PageTemplate("L", [Frame(12 * mm, 15 * mm, LW - 24 * mm, LH - 30 * mm, id="l")], onPage=footer, pagesize=landscape(A4))])
WP = PW - 30 * mm; WL = LW - 24 * mm

# allikate nummerdus
SRC = collections.OrderedDict()
def ref(u):
    if not (isinstance(u, str) and u.startswith("http")): return None
    if u not in SRC: SRC[u] = len(SRC) + 1
    return SRC[u]
def reflinks(urls, limit=4):
    out = []
    for u in (urls or [])[:limit]:
        n = ref(u)
        if n: out.append(f'<link href="{esc(u)}" color="#0563C1">[{n}]</link>')
    return " ".join(out)

def tbl(data, widths, header=True, style_extra=None, repeat=1):
    t = Table(data, colWidths=widths, repeatRows=repeat if header else 0)
    ts = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#BFBFBF")),
          ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
          ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]
    if header: ts.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3864")))
    t.setStyle(TableStyle(ts + (style_extra or [])))
    return t
H = lambda cols: [Paragraph(esc(c), st_cellw) for c in cols]
C = lambda s: Paragraph(esc(s), st_cell)
fnum = lambda v, d=1: "–" if v is None else (f"{v:.{d}f}".replace(".", ","))

def fig(path, w_mm):
    from PIL import Image as PI
    im = PI.open(path); r = im.size[1] / im.size[0]
    return Image(path, width=w_mm * mm, height=w_mm * mm * r)

# ---------- graafikud ----------
K = koond["koond"]
present = [p for p in PARTIES if p in K]
def chart_stack():
    f, ax = plt.subplots(figsize=(9, 3.4))
    left = [0] * len(present)
    for s, lab, col in zip(ST, STS, SCOL):
        vals = [K[p][s] for p in present]
        ax.barh(present, vals, left=left, color=col, label=lab, edgecolor="white", linewidth=1.2, height=0.6)
        for i, v in enumerate(vals):
            if v >= 6: ax.text(left[i] + v / 2, i, str(v), ha="center", va="center", fontsize=7, color="white" if col in ("#2b2b2b", "#008a17", "#257de0", "#6a4ce2", "#ec4647") else "#191919")
        left = [a + b for a, b in zip(left, vals)]
    ax.invert_yaxis(); ax.spines[["top", "right", "left"]].set_visible(False); ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Lubaduste arv (ametlik programm)", fontsize=8); ax.tick_params(labelsize=8)
    ax.legend(ncol=4, fontsize=7, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.22))
    f.tight_layout(); p = f"{OUT}/_c_stack.png"; f.savefig(p, dpi=180); plt.close(f); return p
def chart_rates():
    f, axs = plt.subplots(1, 3, figsize=(9, 2.8), sharey=True)
    for ax, key, title in zip(axs, ["range_maar", "kaalutud_maar", "jarjepidevuse_indeks"], ["Range täitmise määr, %", "Kaalutud täitmise määr, %", "Järjepidevuse indeks, %"]):
        vals = [K[p][key] or 0 for p in present]
        ax.barh(present, vals, color=PCOL[:len(present)], height=0.6)
        for i, p in enumerate(present):
            v = K[p][key]; n = K[p]["hinnatavaid"] if key != "jarjepidevuse_indeks" else K[p]["hinnatava_tegevusega"]
            ax.text((v or 0) + 1.5, i, f"{fnum(v)} (n={n})", va="center", fontsize=7)
        ax.set_xlim(0, 125); ax.set_title(title, fontsize=8.5, loc="left"); ax.invert_yaxis()
        ax.spines[["top", "right", "left"]].set_visible(False); ax.tick_params(labelsize=8); ax.tick_params(axis="y", length=0)
        ax.set_xticks([0, 25, 50, 75, 100]); ax.grid(axis="x", color="#e5e5e5", linewidth=0.6); ax.set_axisbelow(True)
    f.tight_layout(); p = f"{OUT}/_c_rates.png"; f.savefig(p, dpi=180); plt.close(f); return p
def chart_heat():
    hm = koond["heatmap"]; groups = list(next(iter(hm.values())).keys())
    f, ax = plt.subplots(figsize=(9.5, 3.2))
    import numpy as np
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list("b", ["#efefef", "#9dc8f7", "#257de0", "#0e3d7e"])
    M = np.array([[(hm[p][g]["kaalutud"] if hm[p][g]["kaalutud"] is not None else np.nan) for g in groups] for p in present])
    ax.imshow(np.nan_to_num(M, nan=0), cmap=cmap, vmin=0, vmax=100, aspect="auto")
    for i, p in enumerate(present):
        for j, g in enumerate(groups):
            c = hm[p][g]
            if c["kaalutud"] is None:
                ax.add_patch(plt.Rectangle((j - .5, i - .5), 1, 1, color="white")); ax.text(j, i, "–", ha="center", va="center", fontsize=8, color="#888888")
            else:
                ax.text(j, i, f"{round(c['kaalutud'])}%\n(n={c['hinnatavaid']})", ha="center", va="center", fontsize=7, color="white" if c["kaalutud"] > 55 else "#191919")
    ax.set_xticks(range(len(groups))); ax.set_xticklabels(groups, fontsize=7.5); ax.set_yticks(range(len(present))); ax.set_yticklabels(present, fontsize=8)
    ax.set_xticks([x - .5 for x in range(1, len(groups))], minor=True); ax.set_yticks([y - .5 for y in range(1, len(present))], minor=True)
    ax.grid(which="minor", color="white", linewidth=2); ax.tick_params(which="both", length=0)
    for s in ax.spines.values(): s.set_visible(False)
    f.tight_layout(); p = f"{OUT}/_c_heat.png"; f.savefig(p, dpi=180); plt.close(f); return p

story = []
# ---------- kaas ----------
story += [Spacer(1, 60 * mm), Paragraph("Eesti erakondade 2023. aasta Riigikogu valimislubaduste audit", st_title), Spacer(1, 8 * mm),
          P("Sõltumatu tõenduspõhine analüüs: Reformierakond, EKRE, Keskerakond, Eesti 200, Isamaa, SDE", S("x", fontSize=12, leading=16)),
          Spacer(1, 6 * mm), P("Analüüsiperiood 5. märts 2023 – 12. detsember 2026", st_body),
          P("Koostatud 12.12.2026. Koostamisel kasutati tehisintellekti uurimisagente; iga hinnangu juures on allikaviited. "
            "Raport ei ole ametlik hinnang ega valimissoovitus.", st_note), Spacer(1, 10 * mm)]
for t in nar.get("kaanehoiatus", []): story.append(P(t, st_note))
story.append(PageBreak())
toc = TableOfContents(); toc.levelStyles = [S("t1", fontSize=10, leading=14, fontName="DVB"), S("t2", fontSize=9, leading=12, leftIndent=12)]
story += [Paragraph("Sisukord", S("toch", fontSize=16, leading=20, fontName="DVB", spaceAfter=8)), toc, PageBreak()]

# ---------- A ----------
story.append(Paragraph("A. Juhtkonna kokkuvõte", st_h1))
for sec in nar.get("kokkuvote", []):
    story.append(Paragraph(esc(sec["pealkiri"]), st_h3))
    for b in sec.get("punktid", []): story.append(Paragraph(esc(b), st_bul, bulletText="•"))
story.append(PageBreak())

# ---------- metoodika ----------
story.append(Paragraph("Metoodika ja piirangud", st_h1))
for sec in met:
    story.append(Paragraph(esc(sec["pealkiri"]), st_h3)); story.append(P(sec["tekst"]))
story.append(Paragraph("Programmide katvus", st_h2))
d = [H(["Erakond", "Lubadusi andmestikus (programm)", "Hinnanguline katvus, %", "Programmi allikas ja märkused"])]
for pref, m in koond["meta"].items():
    k = m.get("katvus") or {}; pg = m.get("programm") or {}
    d.append([C(m["erakond"]), C(K.get(m["erakond"], {}).get("kokku")), C(k.get("hinnanguline_katvus_protsent")),
              Paragraph(f'<link href="{esc(pg.get("url"))}" color="#0563C1">{esc(pg.get("pealkiri"))}</link>. ' + esc((k.get("markused") or "")[:600]), st_cell)])
story.append(tbl(d, [25 * mm, 25 * mm, 22 * mm, WP - 72 * mm])); story.append(PageBreak())

# ---------- valitsused ----------
story.append(Paragraph("Valitsused ja erakondade roll 2023–2026", st_h1))
d = [H(["Valitsus", "Algus", "Lõpp", "Erakonnad", "Märkused"])]
for g in koal.get("valitsused", []):
    d.append([C(g.get("nimi")), C(g.get("algus")), C(g.get("lopp") or "ametis"), C(", ".join(g.get("erakonnad", []))), C(g.get("markused"))])
story.append(tbl(d, [38 * mm, 18 * mm, 18 * mm, 32 * mm, WP - 106 * mm])); story.append(Spacer(1, 4 * mm))
d = [H(["Erakond", "Päevi valitsuses", "Päevi opositsioonis", "Osakaal valitsuses, %", "Ministeeriumid"])]
for e in koal.get("erakonnad", []):
    d.append([C(e["erakond"]), C(e["paevi_valitsuses"]), C(e["paevi_opositsioonis"]), C(fnum(e["osakaal_valitsuses_protsent"])), C("; ".join(e.get("ministeeriumid", [])))])
story.append(tbl(d, [25 * mm, 18 * mm, 20 * mm, 20 * mm, WP - 83 * mm]))
story.append(P(koal.get("markused", ""), st_note))
story.append(Paragraph("Ministrid", st_h2))
d = [H(["Nimi", "Erakond", "Ametikoht", "Algus", "Lõpp", "Allikas"])]
for m in koal.get("ministrid", []):
    d.append([C(m.get("nimi")), C(m.get("erakond")), C(m.get("ametikoht")), C(m.get("algus")), C(m.get("lopp") or "ametis"), Paragraph(reflinks([m.get("allikas")]), st_cell)])
story.append(tbl(d, [38 * mm, 28 * mm, WP - 126 * mm, 20 * mm, 20 * mm, 20 * mm]))
story.append(Paragraph("Fraktsioonide muutused", st_h2))
d = [H(["Kuupäev", "Muutus", "Allikas"])]
for f in koal.get("fraktsioonide_muutused", []):
    d.append([C(f.get("kuupaev") or "täpsustamata"), C(f.get("kirjeldus")), Paragraph(reflinks([f.get("allikas")]), st_cell)])
story.append(tbl(d, [22 * mm, WP - 40 * mm, 18 * mm])); story.append(PageBreak())

# ---------- B ----------
story.append(Paragraph("B. Kõigi erakondade võrdlustabel", st_h1))
story.append(P("Tabel hõlmab ainult ametliku programmi lubadusi. Protsendid on arvutatud hinnatavate lubaduste põhjal; saabumata tähtajaga, "
               "kontrollimatud ja enne valimisi täidetud lubadused on nimetajast väljas. Väikese nimetaja korral on protsent ebausaldusväärne.", st_note))
d = [HS(["Erakond", "Kokku", "Täid.", "Osal.", "Ellu-v.", "Täitm.", "Vastup.", "Ees", "Kontr.", "Enne v.", "Hinn.", "Range %", "Kaal. %", "Järjep. %", "Vast. %", "Kamp."])]
for p in present:
    s = K[p]
    d.append([Paragraph(esc(p), st_cellb)] + [C(s[x]) for x in ["kokku"] + ST] + [C(s["hinnatavaid"]), C(fnum(s["range_maar"])), C(fnum(s["kaalutud_maar"])),
              C(f'{fnum(s["jarjepidevuse_indeks"])} (n={s["hinnatava_tegevusega"]})'), C(fnum(s["vastupidise_tegevuse_maar"])), C(s["kampaanialubadusi"])])
story.append(tbl(d, [24 * mm] + [10 * mm] * 12 + [16 * mm] + [10 * mm] * 2))
story.append(P("Lühendid: Täid. = täidetud; Osal. = osaliselt täidetud; Ellu-v. = elluviimisel; Täitm. = täitmata; Vastup. = vastupidiselt tegutsetud; Ees = tähtaeg pole saabunud; Kontr. = kontrollimatu; Enne v. = enne valimisi täidetud; Hinn. = hinnatavaid; Kaal. = kaalutud; Järjep. = järjepidevuse indeks (n = tõendatud tegevusega lubadused); Vast. = vastupidise tegevuse määr; Kamp. = kampaanialubadused (eraldi, statistikas ei ole).", st_note))
story += [Spacer(1, 4 * mm), fig(chart_stack(), 175), Spacer(1, 3 * mm), fig(chart_rates(), 175)]
story.append(Paragraph("Tundlikkusanalüüs", st_h2))
sens = koond["tundlikkus"]; keys = list(next(iter(sens.values())).keys())
d = [H(["Erakond"] + keys)]
for p in present: d.append([Paragraph(esc(p), st_cellb)] + [C(fnum(sens[p][k])) for k in keys])
d.append([Paragraph("Järjestus", st_cellb)] + [C(" > ".join(koond["jarjestused"].get(k, []))) for k in keys])
story.append(tbl(d, [24 * mm] + [(WP - 24 * mm) / len(keys)] * len(keys)))
for t in nar.get("tundlikkus", []): story.append(P(t, st_note))

# ---------- C ----------
PRI = ["Maksupoliitika", "Riigieelarve ja riigivõlg", "Pensionid", "Peretoetused ja sündimus", "Riigikaitse", "Haridus", "Tervishoid",
       "Energeetika", "Elektrihinnad", "Tööhõive ja palgad", "Majandus ja ettevõtlus", "Eesti keel ja eestikeelne haridus"]
conf = {"kõrge": 0, "keskmine": 1, "madal": 2}
def key_rank(r): return (conf.get(r.get("usaldusvaarsus"), 3), PRI.index(r["valdkond"]) if r["valdkond"] in PRI else 99, r["id"])
def bullets(rs, n=10):
    out = []
    for r in sorted(rs, key=key_rank)[:n]:
        out.append(Paragraph(f'<b>{esc(r["id"])}</b> {esc(r["kokkuvote"])} <font color="#555555">{esc((r.get("pohjendus") or "")[:260])}</font> {reflinks(r.get("allikate_urlid"), 3)}', st_bul, bulletText="•"))
    return out or [P("Tõendatud juhtumeid ei leitud.", st_note)]
story.append(NextPageTemplate("L")); story.append(PageBreak())
story.append(Paragraph("C. Erakondade detailne audit", st_h1))
story.append(P("Loendid „olulisemad” on järjestatud reegli alusel: esmalt kõrgema usaldusväärsusega hinnangud, seejärel valdkonna kaal "
               "(maksud, eelarve, pensionid, pered, riigikaitse, haridus, tervishoid, energeetika). Kui tõendatud juhtumeid on alla kümne, on loend lühem.", st_note))
for p in present:
    pr = [r for r in rows if r["erakond"] == p and r["tyyp"] == "programm"]; ca = [r for r in rows if r["erakond"] == p and r["tyyp"] != "programm"]
    s = K[p]; e = next((x for x in koal.get("erakonnad", []) if x["erakond"] == p), {})
    story.append(Paragraph(p, st_h1))
    story.append(P(f'Programmilubadusi andmestikus {s["kokku"]}, neist hinnatavaid {s["hinnatavaid"]}. Range täitmise määr {fnum(s["range_maar"])}%, '
                   f'kaalutud {fnum(s["kaalutud_maar"])}%, järjepidevuse indeks {fnum(s["jarjepidevuse_indeks"])}% (n={s["hinnatava_tegevusega"]}). '
                   f'Valitsuses {e.get("paevi_valitsuses", "?")} päeva 1379-st ({fnum(e.get("osakaal_valitsuses_protsent"))}%). Kampaanialubadusi eraldi: {len(ca)}.'))
    pn = (nar.get("erakonnad") or {}).get(p, {})
    for lab, k in [("Suurimad saavutused", "saavutused"), ("Suurimad ebaõnnestumised", "ebaonnestumised"), ("Valitsuses või opositsioonis tegutsemise mõju", "positsioon")]:
        if pn.get(k): story.append(Paragraph(lab, st_h3)); story.append(P(pn[k]))
    story.append(Paragraph("Olulisemad täidetud lubadused", st_h3)); story += bullets([r for r in pr if r["staatus"] == "TÄIDETUD"])
    story.append(Paragraph("Olulisemad täitmata lubadused", st_h3)); story += bullets([r for r in pr if r["staatus"] == "TÄITMATA"])
    story.append(Paragraph("Olulisemad vastuolud (vastupidine tegevus või lubadusega vastuolus käitumine)", st_h3))
    story += bullets([r for r in pr + ca if r["staatus"] == "VASTUPIDISELT TEGUTSETUD" or r["jarjepidevus"] == "VASTUOLUS"])
    story.append(Paragraph(f"{p}: kõik lubadused", st_h2))
    d = [H(["ID", "Valimislubadus", "Alg", "Eesmärk", "Tegelik", "Staatus", "%", "Erakonna tegevus", "Põhjendus ja tõendid"])]; ex = []
    for i, r in enumerate(sorted(pr + ca, key=lambda r: (r["tyyp"] != "programm", r["id"])), 1):
        si = ST.index(r["staatus"])
        tgt = "" if r.get("sihtvaartus") is None else f'{r["sihtvaartus"]} {r.get("mootuhik") or ""}'
        d.append([C(r["id"]), C(("[K] " if r["tyyp"] != "programm" else "") + (r.get("kokkuvote") or "")), C(r.get("algvaartus")), C(tgt), C(r.get("tegelik_vaartus")),
                  Paragraph(esc(STS[si]), st_cellw if si == 4 else st_cellb), C("" if r.get("taitmise_protsent") is None else round(r["taitmise_protsent"])),
                  C(f'{(r.get("jarjepidevus") or "").capitalize()}; {(r.get("erakonna_roll") or "").lower()}'),
                  Paragraph(esc((r.get("pohjendus") or "")[:420]) + " " + reflinks(r.get("allikate_urlid"), 4), st_cell)])
        ex.append(("BACKGROUND", (5, i), (5, i), colors.HexColor(SBG[si])))
    story.append(tbl(d, [15 * mm, 68 * mm, 12 * mm, 18 * mm, 16 * mm, 24 * mm, 9 * mm, 30 * mm, WL - 192 * mm], style_extra=ex))
    story.append(P("[K] = kampaanialubadus (ei kuulu programmi statistikasse). Nurksulgudes numbrid viitavad allikate registrile (osa F).", st_note))
    story.append(PageBreak())

# ---------- D ----------
story.append(NextPageTemplate("P")); story.append(PageBreak())
story.append(Paragraph("D. Erakondade valdkondlik võrdlus", st_h1))
story.append(P("Lahtris on kaalutud täitmise määr ja sulgudes hinnatavate lubaduste arv. Kriips tähendab, et selles valdkonnas hinnatavaid lubadusi ei ole. "
               "Enamikus lahtrites on n väga väike, seega on tegu kirjeldava, mitte statistiliselt usaldusväärse võrdlusega.", st_note))
story.append(fig(chart_heat(), 180))

# ---------- E ----------
story.append(Paragraph("E. Vastupidiselt tegutsemise analüüs", st_h1))
for t in nar.get("vastuolud_sissejuhatus", []): story.append(P(t))
if top20:
    story.append(Paragraph(f"Kõige selgemalt tõendatud vastuolud ({len(top20)} juhtumit)", st_h2))
    d = [HS(["Koht", "ID", "Erakond", "Lubadus ja hilisem otsus", "Liik", "Otse", "Inim.", "Raha", "Tõend.", "Õigus", "Kokku"])]
    for t in top20:
        r = next((x for x in rows if x["id"] == t["id"]), {})
        d.append([C(t["koht"]), C(t["id"]), C(t["erakond"]), Paragraph(f'<b>{esc(t["kokkuvote"])}</b><br/>{esc((r.get("toendusmaterjal") or "")[:380])} {reflinks(r.get("allikate_urlid"), 3)}', st_cell),
                  C(r.get("vastuolu_liik")), C(t["otsesus"]), C(t["inimesed"]), C(t["raha"]), C(t["toendid"]), C(t["otsustusoigus"]), C(t["otsesus"] + t["inimesed"] + t["raha"] + t["toendid"] + t["otsustusoigus"])])
    story.append(tbl(d, [9 * mm, 15 * mm, 22 * mm, WP - 122 * mm, 22 * mm, 10 * mm, 11 * mm, 9 * mm, 11 * mm, 13 * mm]))
    R = jl(f"{OUT}/top20_reeglid.json", {})
    story.append(P("Punktid 0–3 igas kriteeriumis on koostaja hinnang alljärgnevate reeglite alusel, mitte mõõtmistulemus. Otse = vastuolu otsesus; Inim. = mõjutatud inimesed; Tõend. = tõendite kvaliteet; Õigus = erakonna otsustusõigus.", st_note))
    for k_, v_ in R.items(): story.append(Paragraph(f"<b>{esc(k_)}</b>: {esc(v_)}", st_small))
story.append(PageBreak())

# ---------- majandus ----------
story.append(Paragraph("Majandusnäitajad 2023–2026", st_h1))
story.append(P("Makronäitajate muutust ei saa omistada ühele erakonnale. Prognoosid on märgitud eraldi.", st_note))
d = [H(["Näitaja", "Ühik", "Periood", "Väärtus", "Liik", "Allikas"])]
for n in maj.get("naitajad", []):
    for i, v in enumerate(n.get("vaartused", [])):
        val = v.get("vaartus"); val = json.dumps(val, ensure_ascii=False) if isinstance(val, (dict, list)) else val
        d.append([Paragraph(esc(n["naitaja"]) if i == 0 else "", st_cellb), C(n.get("uhik") if i == 0 else ""), C(v.get("periood")), C(str(val)[:300]), C(v.get("liik")), Paragraph(reflinks([v.get("allikas_url")]), st_cell)])
story.append(tbl(d, [42 * mm, 22 * mm, 32 * mm, WP - 126 * mm, 14 * mm, 16 * mm]))
story.append(Paragraph("Näidisleibkondade mõju", st_h2))
d = [H(["Leibkond", "Neto 2023", "Toetused 2023", "Neto 2026", "Toetused 2026", "Otsene mõju kuus", "Otsene mõju aastas", "Käibemaksu hinnang kuus", "Kokku kuus", "Kokku aastas"])]
for h in leib.get("leibkonnad", []):
    d.append([C(h["leibkond"])] + [C(fnum(h[k], 2)) for k in ["neto_2023", "toetused_2023", "neto_2026", "toetused_2026", "otsene_moju_kuus", "otsene_moju_aastas", "kaibemaksu_hinnang_kuus", "kokku_kuus", "kokku_aastas"]])
story.append(tbl(d, [48 * mm] + [(WP - 48 * mm) / 9] * 9))
pz = leib.get("pensionar")
if pz: story.append(P(f'Pensionär: keskmine vanaduspension {fnum(pz["pension_2023"], 0)} € (2023) ja {fnum(pz["pension_2026"], 0)} € (2026); neto {fnum(pz["neto_2023"], 2)} € ja {fnum(pz["neto_2026"], 2)} €. '
                       f'2026. aastal peetakse keskmiselt pensionilt tulumaksu {fnum(pz["tulumaks_2026_kuus"], 2)} € kuus. Käibemaksutõusu hinnanguline kulu {fnum(-pz["kaibemaksu_hinnang_kuus"], 2)} € kuus.'))
for e in leib.get("eeldused", []): story.append(Paragraph(esc(e), S("e", fontSize=7.5, leading=10, leftIndent=10, bulletIndent=2), bulletText="•"))
story.append(PageBreak())

# ---------- hääletused ----------
story.append(NextPageTemplate("L")); story.append(PageBreak())
story.append(Paragraph("Olulisemad hääletused", st_h1))
story.append(P("Koondeelnõu või usaldushääletusega seotud eelnõu poolt hääletamine ei tõenda, et erakond toetas iga üksikut punkti. Tühi lahter = kontrollimata.", st_note))
d = [H(["Eelnõu", "Nimetus ja sisu", "Vastu võetud", "Usaldus-hääletus", "Koond", "Poolt / vastu / erap.", "Hääletus erakonniti", "Märkused", "Allikad"])]
for h in haal:
    he = h.get("haaletus_erakonniti"); he = "; ".join(f"{a}: {b}" for a, b in he.items()) if isinstance(he, dict) else (he or "")
    yn = lambda v: "" if v is None else ("jah" if v else "ei")
    d.append([C(h.get("eelnou_nr")), Paragraph(f'<b>{esc(h.get("nimetus"))}</b><br/>{esc((h.get("sisu_kokkuvote") or "")[:330])}', st_cell), C(h.get("vastuvotmise_kuupaev")), C(yn(h.get("usaldushaaletus"))), C(yn(h.get("koondeelnou"))),
              C(" / ".join("?" if h.get(k) is None else str(h.get(k)) for k in ["poolt_kokku", "vastu_kokku", "erapooletuid"])), C(he[:420]), C((h.get("markused") or "")[:300]), Paragraph(reflinks(h.get("allikad"), 3), st_cell)])
story.append(tbl(d, [20 * mm, 75 * mm, 18 * mm, 13 * mm, 11 * mm, 20 * mm, 55 * mm, WL - 230 * mm, 18 * mm]))

# ---------- F ----------
story.append(NextPageTemplate("P")); story.append(PageBreak())
story.append(Paragraph("F. Allikate register", st_h1))
for r in rows:
    ref(r.get("allika_url"))
    for u in r.get("allikate_urlid", []): ref(u)
story.append(P(f"Kokku {len(SRC)} allikat. Numbrid vastavad raporti nurksulgudes viidetele. Kõigi kirjete täielikud allikaloendid on Exceli, CSV- ja JSON-failis.", st_note))
story.append("__SRC__")

def build_sources():
    d = []
    for u, n in SRC.items():
        d.append([Paragraph(str(n), st_tiny), Paragraph(f'<link href="{esc(u)}" color="#0563C1">{esc(u[:150])}</link>', st_tiny)])
    t = Table(d, colWidths=[10 * mm, WP - 10 * mm]); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 0.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 0.5)]))
    return t
story[story.index("__SRC__")] = build_sources()
doc.multiBuild(story)
print("salvestatud", out_pdf, "allikaid", len(SRC))
