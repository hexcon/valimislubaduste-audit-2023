#!/usr/bin/env python3
"""Koondarvutused: loeb erakondade JSON-failid, normaliseerib, arvutab skoorid."""
import math
import json, csv, sys, os, collections, itertools

BASE = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(BASE, "data")
OUT = os.path.join(BASE, "out")
os.makedirs(OUT, exist_ok=True)

PARTIES = [("REF", "Reformierakond"), ("EKRE", "EKRE"), ("KESK", "Keskerakond"),
           ("E200", "Eesti 200"), ("ISA", "Isamaa"), ("SDE", "SDE")]
STATUSES = ["TÄIDETUD", "OSALISELT TÄIDETUD", "ELLUVIIMISEL", "TÄITMATA",
            "VASTUPIDISELT TEGUTSETUD", "TÄHTAEG POLE SAABUNUD", "KONTROLLIMATU",
            "ENNE VALIMISI TÄIDETUD"]
ASSESSABLE = STATUSES[:5]
CONS = ["KOOSKÕLAS", "OSALISELT KOOSKÕLAS", "VASTUOLUS", "TÕENDAMATA"]
DOMAINS = ["Maksupoliitika", "Riigieelarve ja riigivõlg", "Majandus ja ettevõtlus", "Tööhõive ja palgad",
           "Pensionid", "Peretoetused ja sündimus", "Haridus", "Kõrgharidus ja teadus", "Tervishoid",
           "Sotsiaalhoolekanne", "Riigikaitse", "Siseturvalisus", "Elanikkonnakaitse", "Välispoliitika",
           "Euroopa Liit ja NATO", "Ukraina toetamine", "Kodakondsus ja immigratsioon",
           "Eesti keel ja eestikeelne haridus", "Energeetika", "Elektrihinnad", "Keskkond ja kliimapoliitika",
           "Metsandus", "Põllumajandus", "Regionaalpoliitika", "Transport ja taristu", "Elamumajandus",
           "Digitaliseerimine ja e-riik", "Õigusriik ja demokraatia", "Valimissüsteem",
           "Riigireform ja bürokraatia", "Kultuur ja sport", "Muud valdkonnad"]
HEAT = collections.OrderedDict([
    ("Maksud", ["Maksupoliitika"]),
    ("Majandus", ["Majandus ja ettevõtlus", "Tööhõive ja palgad"]),
    ("Pensionid", ["Pensionid"]),
    ("Pered", ["Peretoetused ja sündimus"]),
    ("Haridus", ["Haridus", "Kõrgharidus ja teadus", "Eesti keel ja eestikeelne haridus"]),
    ("Tervishoid", ["Tervishoid", "Sotsiaalhoolekanne"]),
    ("Kaitse", ["Riigikaitse", "Siseturvalisus", "Elanikkonnakaitse"]),
    ("Energeetika", ["Energeetika", "Elektrihinnad"]),
    ("Regionaalpoliitika", ["Regionaalpoliitika", "Transport ja taristu", "Põllumajandus"]),
    ("Riigirahandus", ["Riigieelarve ja riigivõlg"]),
])
WEIGHT_SETS = collections.OrderedDict([
    ("Põhikaalud (1 / 0,5 / 0,25)", (1, .5, .25)),
    ("Range (1 / 0,25 / 0)", (1, .25, 0)),
    ("Ilma elluviimiseta (1 / 0,5 / 0)", (1, .5, 0)),
    ("Lahke (1 / 0,75 / 0,5)", (1, .75, .5)),
])


def load():
    rows, meta, problems = [], {}, []
    for pref, name in PARTIES:
        p = os.path.join(DATA, pref + ".json")
        if not os.path.exists(p):
            problems.append(f"{pref}: fail puudub"); continue
        d = json.load(open(p, encoding="utf-8"))
        meta[pref] = {"erakond": name, "programm": d.get("programm"), "katvus": d.get("katvus"),
                      "markused": d.get("markused")}
        seen = set()
        for r in d.get("lubadused", []):
            r = dict(r); r["prefiks"] = pref; r["erakond"] = name
            if r.get("id") in seen: problems.append(f"{pref}: topelt-ID {r.get('id')}")
            seen.add(r.get("id"))
            if r.get("staatus") not in STATUSES:
                problems.append(f"{r.get('id')}: tundmatu staatus {r.get('staatus')!r}"); r["staatus"] = "KONTROLLIMATU"
            if r.get("jarjepidevus") not in CONS:
                problems.append(f"{r.get('id')}: tundmatu järjepidevus {r.get('jarjepidevus')!r}"); r["jarjepidevus"] = "TÕENDAMATA"
            if r.get("valdkond") not in DOMAINS:
                problems.append(f"{r.get('id')}: tundmatu valdkond {r.get('valdkond')!r}"); r["valdkond"] = "Muud valdkonnad"
            r.setdefault("tyyp", "programm")
            if not isinstance(r.get("allikate_urlid"), list): r["allikate_urlid"] = []
            rows.append(r)
    return rows, meta, problems


def r1(x):
    # Pool üles ühe komakohani, samade tehetega nagu veebirakenduses (assets/js/util.js fmt).
    return math.floor(x * 10 + 1e-9 + 0.5) / 10


def pct(a, b):
    return r1(100 * a / b) if b else None


def score(rows, w=(1, .5, .25), use_pct=False, future_as_zero=False):
    c = collections.Counter(r["staatus"] for r in rows)
    n = sum(c[s] for s in ASSESSABLE)
    if future_as_zero: n += c["TÄHTAEG POLE SAABUNUD"]
    if not n: return None
    if use_pct:
        tot = 0.0
        for r in rows:
            s = r["staatus"]
            if s not in ASSESSABLE: continue
            tp = r.get("taitmise_protsent")
            if isinstance(tp, (int, float)) and s != "VASTUPIDISELT TEGUTSETUD":
                tot += max(0, min(100, tp)) / 100
            else:
                tot += {"TÄIDETUD": w[0], "OSALISELT TÄIDETUD": w[1], "ELLUVIIMISEL": w[2]}.get(s, 0)
    else:
        tot = c["TÄIDETUD"] * w[0] + c["OSALISELT TÄIDETUD"] * w[1] + c["ELLUVIIMISEL"] * w[2]
    return r1(100 * tot / n)


def summarize(rows):
    c = collections.Counter(r["staatus"] for r in rows)
    j = collections.Counter(r["jarjepidevus"] for r in rows)
    n_ass = sum(c[s] for s in ASSESSABLE)
    n_act = j["KOOSKÕLAS"] + j["OSALISELT KOOSKÕLAS"] + j["VASTUOLUS"]
    out = {"kokku": len(rows), "hinnatavaid": n_ass, "hinnatava_tegevusega": n_act}
    for s in STATUSES:
        out[s] = c[s]; out[s + " %"] = pct(c[s], len(rows))
    for k in CONS: out["J:" + k] = j[k]
    out["range_maar"] = pct(c["TÄIDETUD"], n_ass)
    out["kaalutud_maar"] = score(rows)
    out["jarjepidevuse_indeks"] = pct(j["KOOSKÕLAS"] + .5 * j["OSALISELT KOOSKÕLAS"], n_act)
    out["vastupidise_tegevuse_maar"] = pct(j["VASTUOLUS"], n_act)
    return out


def main():
    rows, meta, problems = load()
    prog = [r for r in rows if r["tyyp"] == "programm"]
    camp = [r for r in rows if r["tyyp"] != "programm"]
    summary, sens, heat = {}, {}, {}
    for pref, name in PARTIES:
        pr = [r for r in prog if r["prefiks"] == pref]
        if not pr: continue
        s = summarize(pr)
        assert sum(s[x] for x in STATUSES) == s["kokku"], pref
        s["kampaanialubadusi"] = len([r for r in camp if r["prefiks"] == pref])
        summary[name] = s
        sens[name] = collections.OrderedDict((k, score(pr, w)) for k, w in WEIGHT_SETS.items())
        sens[name]["Mõõdetud täitmisprotsendiga (0–100% piiratud)"] = score(pr, use_pct=True)
        sens[name]["Saabumata tähtaeg loetud nulliks"] = score(pr, future_as_zero=True)
        heat[name] = {}
        for g, doms in HEAT.items():
            gr = [r for r in pr if r["valdkond"] in doms]
            heat[name][g] = {"n": len(gr), "hinnatavaid": sum(1 for r in gr if r["staatus"] in ASSESSABLE),
                             "kaalutud": score(gr)}
    # järjestused tundlikkusanalüüsis
    rank = {}
    keys = list(next(iter(sens.values())).keys()) if sens else []
    for k in keys:
        order = sorted([(v[k], n) for n, v in sens.items() if v[k] is not None], reverse=True)
        rank[k] = [n for _, n in order]
    json.dump({"lubadused": rows}, open(os.path.join(OUT, "lubadused.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    json.dump({"koond": summary, "tundlikkus": sens, "jarjestused": rank, "heatmap": heat, "meta": meta,
               "probleemid": problems}, open(os.path.join(OUT, "koond.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    cols = ["id", "erakond", "tyyp", "valdkond", "alamvaldkond", "kokkuvote", "originaalsonastus_viide",
            "allika_url", "peatykk", "lubaduse_kuupaev", "algvaartus", "sihtvaartus", "mootuhik", "tahtaeg",
            "tegelik_vaartus", "viimase_kontrolli_kuupaev", "staatus", "taitmise_protsent", "hilinemine",
            "erakonna_roll", "jarjepidevus", "vastuolu_liik", "toendusmaterjal", "allikate_urlid", "pohjendus",
            "usaldusvaarsus"]
    with open(os.path.join(OUT, "Erakondade_valimislubaduste_audit.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(cols)
        for r in rows:
            w.writerow([" | ".join(r[c]) if isinstance(r.get(c), list) else ("" if r.get(c) is None else r.get(c))
                        for c in cols])
    print("ridu", len(rows), "programm", len(prog), "kampaania", len(camp))
    for n, s in summary.items():
        print(f"{n:15} kokku {s['kokku']:4} hinnatavaid {s['hinnatavaid']:4} range {s['range_maar']} "
              f"kaalutud {s['kaalutud_maar']} järjep {s['jarjepidevuse_indeks']} vastup {s['vastupidise_tegevuse_maar']}")
    print("probleeme", len(problems)); [print("  ", p) for p in problems[:40]]


if __name__ == "__main__":
    main()
