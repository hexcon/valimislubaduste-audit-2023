#!/usr/bin/env python3
"""Näidisleibkondade maksude ja toetuste netomõju: 2023. a reeglid vs 2026. a reeglid.
Brutopalk hoitakse muutumatuna, et eristada poliitikamuudatuste mõju palgakasvust."""
import json, os, sys

BASE = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = json.load(open(os.path.join(BASE, "data", "maksuparameetrid.json"), encoding="utf-8"))
Y = {a["aasta"]: a for a in P["aastad"]}


def v(year, key):
    return Y[year][key]["vaartus"]


def exemption(year, gross):
    m = v(year, "maksuvaba_tulu")
    if m["tyyp"] == "ühetaoline":
        return m["kuus"]
    lo, hi, mx = m["vahenemise_algus_kuus"], m["null_alates_kuus"], m["maksimum_kuus"]
    if gross <= lo: return mx
    if gross >= hi: return 0.0
    return mx - mx / (hi - lo) * (gross - lo)


def net_wage(year, gross, extra_exempt=0.0):
    ui = gross * v(year, "tootuskindlustusmakse_tootaja_protsent") / 100
    p2 = gross * v(year, "kogumispension_II_sammas_protsent")["vaikimisi"] / 100
    ex = exemption(year, gross) + extra_exempt
    taxable = max(0.0, gross - ui - p2 - ex)
    tax = taxable * v(year, "tulumaksumaar_protsent") / 100
    return gross - ui - p2 - tax


def child_benefits(year, n):
    lt = v(year, "lapsetoetus_kuus")
    tot = 0
    for i in range(1, n + 1):
        tot += lt["esimene_laps"] if i == 1 else lt["teine_laps"] if i == 2 else lt["kolmas_ja_jargmine"]
    if 3 <= n <= 6: tot += v(year, "lasterikka_pere_toetus_kuus")["3_kuni_6_last"]
    if n >= 7: tot += v(year, "lasterikka_pere_toetus_kuus")["7_ja_enam"]
    return tot


def child_extra_exempt(year, n):
    t = v(year, "taiendav_maksuvaba_tulu_laste_eest_aastas")
    tot = 0
    for i in range(2, n + 1):
        tot += t["teine_laps"] if i == 2 else t["kolmas_ja_iga_jargmine"]
    return tot / 12


def pension_net(year, pension):
    ex = v(year, "pensioniea_maksuvaba_tulu")["kuus"]
    return pension - max(0.0, pension - ex) * v(year, "tulumaksumaar_protsent") / 100


VAT_SHARE = 0.55  # eeldus: 55% netosissetulekust kulub standardmääraga käibemaksustatud kaupadele/teenustele


def vat_cost(net, rate_old=20, rate_new=24):
    base = net * VAT_SHARE / (1 + rate_old / 100)
    return base * (rate_new - rate_old) / 100


def household(name, wages, kids):
    r = {}
    for y in (2023, 2026):
        ex_extra = child_extra_exempt(y, kids)
        nets = [net_wage(y, wages[0], ex_extra)] + [net_wage(y, w) for w in wages[1:]]
        r[y] = {"netopalk": sum(nets), "toetused": child_benefits(y, kids)}
        r[y]["kokku"] = r[y]["netopalk"] + r[y]["toetused"]
    d_direct = r[2026]["kokku"] - r[2023]["kokku"]
    vat = vat_cost(r[2023]["kokku"])
    return {"leibkond": name, "bruto_kuus": sum(wages), "lapsi": kids,
            "neto_2023": round(r[2023]["netopalk"], 2), "toetused_2023": r[2023]["toetused"],
            "neto_2026": round(r[2026]["netopalk"], 2), "toetused_2026": r[2026]["toetused"],
            "otsene_moju_kuus": round(d_direct, 2), "otsene_moju_aastas": round(d_direct * 12, 2),
            "kaibemaksu_hinnang_kuus": round(-vat, 2), "kaibemaksu_hinnang_aastas": round(-vat * 12, 2),
            "kokku_kuus": round(d_direct - vat, 2), "kokku_aastas": round((d_direct - vat) * 12, 2)}


def pensioner():
    p23 = v(2023, "keskmine_vanaduspension_kuus")["alates_01_04"]
    p26 = v(2026, "keskmine_vanaduspension_kuus")["alates_01_04"]
    # poliitikamõju: sama (2026. a) pension 2023. ja 2026. a maksureeglitega; lisaks tegelik nominaalne muutus
    tax23_rule_on_p26 = p26 - pension_net(2023, p26)
    tax26 = p26 - pension_net(2026, p26)
    vat = vat_cost(pension_net(2023, p23))
    return {"leibkond": "Üksi elav keskmise vanaduspensioni saaja", "pension_2023": p23, "pension_2026": p26,
            "neto_2023": round(pension_net(2023, p23), 2), "neto_2026": round(pension_net(2026, p26), 2),
            "tulumaks_2026_kuus": round(tax26, 2),
            "tulumaks_2026_pensionilt_2023_reeglitega": round(tax23_rule_on_p26, 2),
            "nominaalne_netomuutus_kuus": round(pension_net(2026, p26) - pension_net(2023, p23), 2),
            "kaibemaksu_hinnang_kuus": round(-vat, 2), "kaibemaksu_hinnang_aastas": round(-vat * 12, 2)}


res = {
    "eeldused": [
        "Võrreldakse 2023. ja 2026. aasta maksu- ja toetusreegleid; brutopalk on mõlemal aastal sama.",
        "Töötaja töötuskindlustusmakse 1,6% ja II samba makse 2%.",
        "Maksuvaba tulu: 2023 tulust sõltuv (kuni 654 €/kuu, väheneb 1200–2100 € vahel); 2026 ühetaoline 700 €/kuu.",
        "Tulumaksumäär 2023: 20%; 2026: 22%.",
        "Laste täiendav maksuvaba tulu (kehtis 2023, kaotati 2024) arvestatakse ühele vanemale.",
        "Lapsetoetus 80/80/100 €; lasterikka pere toetus 3–6 lapsega 650 € (2023) ja 450 € (2026).",
        "Käibemaksu mõju on hinnang: 55% netosissetulekust kulub standardmääraga kaupadele; määr 20% -> 24%; "
        "eeldatakse täielikku kandumist hindadesse. See ei ole mõõdetud väärtus.",
        "Arvestamata: mootorsõidukimaks, aktsiisid, maamaks, kohalikud toetused, palgakasv ja inflatsioon.",
        "Pensionär: keskmine vanaduspension pärast 1. aprilli indekseerimist (2023: 700 €, 2026: 860 €); "
        "pensioniea maksuvaba tulu 704 € (2023) ja 776 € (2026).",
    ],
    "leibkonnad": [
        household("Üksik inimene, bruto 1500 €", [1500], 0),
        household("Üksik inimene, bruto 2500 €", [2500], 0),
        household("Üksik inimene, bruto 4000 €", [4000], 0),
        household("Kahe lapsega pere, mõlemal vanemal bruto 2000 €", [2000, 2000], 2),
        household("Kolme lapsega pere, mõlemal vanemal bruto 2000 €", [2000, 2000], 3),
    ],
    "pensionar": pensioner(),
}
os.makedirs(os.path.join(BASE, "out"), exist_ok=True)
json.dump(res, open(os.path.join(BASE, "out", "leibkonnad.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for h in res["leibkonnad"]:
    print(h)
print(res["pensionar"])
