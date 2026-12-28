#!/usr/bin/env python3
"""2027. aasta lubadused: täitmise tõenäosus ja veebilehe andmefail assets/data/lubadused2027.json.

Mudel (sama kõigile erakondadele):
  P = summa üle võimalike valitsuste v:  kaal(v) * (P_valitsus, kui lubaja või sama lubaduse andnud partner on v-s,
      muidu P_opositsioon)
  P_valitsus ja P_opositsioon tulevad logistilisest mudelist, mis on õpitud 2023. aasta lubaduste tegelikust täitmisest.
  kaal(v) tuleb küsitluste keskmisest, juhuslikust küsitlusveast, 5% künnisest ja kohtade jaotusest.

Kasutus:  python3 lubadused2027.py            arvutab ja kirjutab veebilehe faili
          python3 lubadused2027.py --kontroll  ainult järelkontroll 2023. aasta andmetel
Ainult Pythoni standardteek."""
import collections, itertools, json, math, os, random, sys

BAAS = os.environ.get("AUDIT_BASE") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.environ.get("AUDIT_APP_DIR") or os.path.dirname(BAAS)
KAUST = os.path.join(BAAS, "data", "2027")

KOODID = ["REF", "EKRE", "KESK", "ISA", "SDE", "PAR"]
# Osa ajast, mil erakond oli valitsuses perioodil 04.2023 kuni 12.2026 (vaata analuus/out/koond.json, "koalitsioon").
ROLL_2023 = {"Reformierakond": 1.0, "Eesti 200": 0.969, "SDE": 0.534}
VALITSUSES_2023 = {"REF", "SDE"}
LIIGID = ["HOIA", "TARISTU", "TULEMUS", "RAHA", "SEADUS", "HOIAK"]  # võrdlusrühm: TEGEVUS
# POHISEADUS loeb mudelis tavalise seadusena: selle liigi 5 täidetud lubadust on ainult 2 sündmust (Ottawa leping, hääleõigus).
LIIK = {"POHISEADUS": "SEADUS"}
POHISEADUSE_HAALED = 61  # põhiseaduse muutmine ühe koosseisu ajal vajab vähemalt 3/5 häältest

RIDGE = 2.0            # mudeli kokkutõmme: väikesed rühmad liiguvad keskmise poole
VEA_SD = 3.0           # küsitlusvea standardhälve 25% toetuse juures, protsendipunkti
VALISTUSE_KAAL = 0.25  # iga avaliku välistuse rikkumine jagab valitsuse kaalu neljaga
VAREM_M = 4            # varasem tulemus loeb ühe vaatlusena mudeli nelja vastu
VAREM_X = {"TÄIDETUD": 1.0, "OSALISELT TÄIDETUD": 0.5, "ELLUVIIMISEL": 0.25}
SIMU = 20000
BOOT = 200
SEIS = "28.12.2026"    # andmete kuupäev, kuvatakse lehel
LOPP = 2031            # järgmise Riigikogu volituste lõpp


def loe(*tee):
    with open(os.path.join(*tee), encoding="utf-8") as f:
        return json.load(f)


# ---------- logistiline mudel ----------
def tunnused(kood, roll, hiline):
    x = [1.0, roll] + [1.0 if LIIK.get(kood["liik"], kood["liik"]) == l else 0.0 for l in LIIGID]
    return x + [kood["kulu"] / 3, float(kood["konkreetne"]), float(kood["valissoltuvus"]), 1.0 if hiline else 0.0]


def sig(z):
    return 1 / (1 + math.exp(-max(-30, min(30, z))))


def lahenda(A, b):
    n = len(b)
    M = [r[:] + [b[i]] for i, r in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            if f:
                for c in range(i, n + 1):
                    M[r][c] -= f * M[i][c]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (M[i][n] - sum(M[i][c] * x[c] for c in range(i + 1, n))) / M[i][i]
    return x


def opi(read):
    """read: [(tunnused, y)]. Ühesugused read liidetakse, siis on arvutus kiire."""
    g = collections.defaultdict(lambda: [0, 0])
    for x, y in read:
        g[tuple(x)][0] += 1
        g[tuple(x)][1] += y
    k = len(read[0][0])
    kesk = sum(y for _, y in read) / len(read)
    w = [0.0] * k
    w[0] = math.log(max(kesk, 1e-3) / max(1 - kesk, 1e-3))
    for _ in range(25):
        A = [[0.0] * k for _ in range(k)]
        b = [0.0] * k
        for i in range(1, k):
            A[i][i] = RIDGE
            b[i] = -RIDGE * w[i]
        for x, (n, s) in g.items():
            p = sig(sum(a * c for a, c in zip(w, x)))
            v = n * p * (1 - p)
            nz = [i for i in range(k) if x[i]]
            for i in nz:
                b[i] += x[i] * (s - n * p)
                for j in nz:
                    A[i][j] += v * x[i] * x[j]
        d = lahenda(A, b)
        w = [a + c for a, c in zip(w, d)]
        if max(map(abs, d)) < 1e-7:
            break
    return w


def ennusta(w, x):
    return sig(sum(a * b for a, b in zip(w, x)))


# ---------- 2023. aasta andmed ----------
def aasta(t):
    a = [int(s) for s in "".join(c if c.isdigit() else " " for c in str(t or "")).split() if len(s) == 4]
    return max(a) if a else None


def oppeandmed():
    kood = loe(KAUST, "kodeering2023.json")
    valja = []
    for r in loe(APP, "assets", "data", "lubadused.json"):
        if r["staatus"] in ("KONTROLLIMATU", "ENNE VALIMISI TÄIDETUD"):
            continue
        a = aasta(r.get("tahtaeg"))
        x = tunnused(kood[r["id"]], ROLL_2023.get(r["erakond"], 0.0), a is not None and a > 2027)
        valja.append((r["erakond"], x, int(r["staatus"] == "TÄIDETUD"), int(r["staatus"] in ("TÄIDETUD", "OSALISELT TÄIDETUD"))))
    return valja


def jarelkontroll(read, siht):
    """Brieri skoor ristkontrollis (10 osa) ja erakonna väljajätmisel, võrreldes sama keskmise määra ennustusega."""
    rng = random.Random(2027)
    idx = list(range(len(read)))
    rng.shuffle(idx)
    def skoor(osad):
        m = b = 0.0
        paarid = []
        for osa in osad:
            s = set(osa)
            opp = [(read[i][1], read[i][siht]) for i in idx if i not in s]
            w, kesk = opi(opp), sum(y for _, y in opp) / len(opp)
            for i in osa:
                p, y = ennusta(w, read[i][1]), read[i][siht]
                m += (p - y) ** 2
                b += (kesk - y) ** 2
                paarid.append((p, y))
        n = len(paarid)
        return m / n, b / n, paarid
    m10, b10, paarid = skoor([idx[k::10] for k in range(10)])
    mE, bE, _ = skoor([[i for i in idx if read[i][0] == e] for e in sorted({r[0] for r in read})])
    paarid.sort()
    ruhm = []
    for k in range(5):
        o = paarid[k * len(paarid) // 5:(k + 1) * len(paarid) // 5]
        ruhm.append({"n": len(o), "ennustus": round(100 * sum(p for p, _ in o) / len(o)), "tegelik": round(100 * sum(y for _, y in o) / len(o))})
    pos = [p for p, y in paarid if y]
    neg = [p for p, y in paarid if not y]
    auc = sum((a > b) + 0.5 * (a == b) for a in pos for b in neg) / (len(pos) * len(neg))
    return {"n": len(read), "brier": round(m10, 4), "brier_keskmine": round(b10, 4), "brier_erakond_valjas": round(mE, 4),
            "brier_erakond_valjas_keskmine": round(bE, 4), "auc": round(auc, 3), "ruhmad": ruhm}


# ---------- valitsuste kaalud ----------
def kohad(haaled):
    """101 kohta üle riigi, muudetud d'Hondti jagajad 1, 2^0,9, 3^0,9 jne, künnis 5%."""
    q = [(v / n ** 0.9, e) for e, v in haaled.items() if v >= 5 for n in range(1, 102)]
    return collections.Counter(e for _, e in sorted(q, reverse=True)[:101])


def valitsused(koal, valistuse_kaal=VALISTUSE_KAAL, simu=SIMU):
    rng = random.Random(7032027)
    kesk = {e: sum(k[e] for k in koal["kysitlused"]) / len(koal["kysitlused"]) for e in KOODID}
    keelud = {frozenset((v["kes"], v["keda"])) for v in koal["valistused"]}
    kaal, kaal61, kohti, sees = (collections.Counter() for _ in range(4))
    for _ in range(simu):
        h = {e: max(0.0, rng.gauss(p, VEA_SD * math.sqrt(p * (100 - p) / 1875))) for e, p in kesk.items()}
        k = kohad(h)
        for e in k:
            kohti[e] += k[e]
            sees[e] += 1
        v = {}
        for n in range(1, len(k) + 1):
            for c in itertools.combinations(sorted(k), n):
                s = sum(k[e] for e in c)
                if s >= 51 and s - min(k[e] for e in c) < 51:  # iga liige on vajalik
                    v[c] = valistuse_kaal ** sum(frozenset(p) in keelud for p in itertools.combinations(c, 2))
        t = sum(v.values())
        for c, x in v.items():
            kaal[c] += x / t / simu
            if sum(k[e] for e in c) >= POHISEADUSE_HAALED:
                kaal61[c] += x / t / simu
    return kesk, {e: kohti[e] / simu for e in KOODID}, {e: sees[e] / simu for e in KOODID}, dict(kaal), dict(kaal61)


# ---------- 2027. aasta lubadused ----------
VALJAD = ["id", "erakond", "tyyp", "valdkond", "kokkuvote", "kokkuvote_en", "viide", "allika_url", "allika_kuupaev",
          "lisaallikad", "sihtvaartus", "tahtaeg", "varem", "markus"]


def loe_lubadused():
    read = []
    for k in KOODID:
        read += [dict(r, kood=k) for r in loe(KAUST, k + ".json")]
    assert len({r["id"] for r in read}) == len(read), "korduv id"
    return read


def valitsuse_osa(r, teemad, kaal):
    """Tõenäosus, et lubadust toetav erakond on valitsuses ja ükski partner ei ole lubanud vastupidist."""
    t = teemad.get(r["id"])
    pooldajad, vastased = {r["kood"]}, set()
    if t:
        for i, u in teemad.items():
            if u["teema"] == t["teema"]:
                (pooldajad if u["suund"] == t["suund"] else vastased).add(i[:-6])
    vastased -= pooldajad
    p = sum(x for c, x in kaal.items() if pooldajad & set(c) and not vastased & set(c))
    return p, sorted(pooldajad - {r["kood"]}), sorted(vastased)


def varasem_x(r, st):
    if r["kood"] not in VALITSUSES_2023:
        return None
    x = [VAREM_X.get(st[v["id2023"]], 0.0) for v in r.get("varem") or [] if v.get("id2023") in st and v.get("seos") == "SAMA"]
    return sum(x) / len(x) if x else None


def toenaosused(r, kood, w, pv, x, m=VAREM_M):
    a = aasta(r.get("tahtaeg"))
    hiline = a is not None and a > LOPP
    v = {}
    for k in (2, 3):
        pg, po = (ennusta(w[k], tunnused(kood, roll, hiline)) for roll in (1.0, 0.0))
        if x is not None:
            pg = (m * pg + (x if k == 2 else min(1.0, 2 * x))) / (m + 1)
        v[k] = (pv * pg + (1 - pv) * po, pg, po)
    return v, hiline


def arvuta(oppe, w, koal, kesk, kohti, kynnis, kaal, kaal61, voim, kontroll):
    read = loe_lubadused()
    kood, teemad, erakonnad = loe(KAUST, "kodeering2027.json"), loe(KAUST, "teemad2027.json"), loe(KAUST, "erakonnad.json")
    st = {r["id"]: r["staatus"] for r in loe(APP, "assets", "data", "lubadused.json")}
    rng = random.Random(2031)
    kaalud = {vk: valitsused(koal, vk, 4000)[3:] for vk in (0.0, 0.5)}
    kaalud[VALISTUSE_KAAL] = (kaal, kaal61)
    proovid = []
    for _ in range(BOOT):
        v = [oppe[rng.randrange(len(oppe))] for _ in oppe]
        proovid.append(({2: opi([(r[1], r[2]) for r in v]), 3: opi([(r[1], r[3]) for r in v])}, rng.choice(list(kaalud)), rng.choice((2, 4, 8))))
    pc = lambda p: max(1, min(99, round(100 * p)))
    valja, tundlik = [], collections.defaultdict(list)
    for r in read:
        c = kood[r["id"]]
        ps = c.get("pohiseadus", 0)
        pv, samad, vastu = valitsuse_osa(r, teemad, kaalud[VALISTUSE_KAAL][ps])
        x = varasem_x(r, st)
        t, hiline = toenaosused(r, c, w, pv, x)
        pvk = {vk: valitsuse_osa(r, teemad, k[ps])[0] for vk, k in kaalud.items()}
        b = sorted(toenaosused(r, c, bw, pvk[vk], x, m)[0][2][0] for bw, vk, m in proovid)
        for vk in kaalud:
            tundlik[r["kood"], vk].append(toenaosused(r, c, w, pvk[vk], x)[0][2][0])
        o = {k: r.get(k) for k in VALJAD if r.get(k) not in (None, "", [])}
        o["varem"] = [dict(v, **({"staatus": st[v["id2023"]]} if v.get("id2023") in st else {})) for v in r.get("varem") or []]
        o.update(p=pc(t[2][0]), p2=pc(t[3][0]), pg=pc(t[2][1]), po=pc(t[2][2]), pg2=pc(t[3][1]), po2=pc(t[3][2]), pv=pc(pv),
                 vahemik=[pc(b[BOOT // 10]), pc(b[-BOOT // 10])], tunnused=c)
        if samad: o["samad"] = samad
        if vastu: o["vastu"] = vastu
        if ps: o["pohiseadus"] = 1
        if hiline: o["hiline"] = 1
        if x is not None: o["varasem"] = x
        valja.append(o)
    for e in erakonnad:
        k = e["kood"]
        if k in KOODID:
            e.update(toetus=round(kesk[k], 1), kohad=round(kohti[k]), kynnis=pc(kynnis[k]), voim=pc(voim[k]),
                     tundlikkus={str(vk): round(100 * sum(tundlik[k, vk]) / len(tundlik[k, vk])) for vk in sorted(kaalud)})
    meta = {"seis": SEIS, "erakonnad": erakonnad, "kontroll": kontroll, "kysitlused": koal["kysitlused"],
            "kysitlused_allikas": koal["kysitlused_allikas"], "valistused": koal["valistused"],
            "valitsused": [{"liikmed": list(c), "kaal": round(100 * x, 1)} for c, x in sorted(kaal.items(), key=lambda t: -t[1]) if x >= 0.01],
            "parameetrid": {"vea_sd": VEA_SD, "valistuse_kaal": VALISTUSE_KAAL, "m": VAREM_M, "simu": SIMU}}
    fail = os.path.join(APP, "assets", "data", "lubadused2027.json")
    with open(fail, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"meta": meta, "read": valja}, f, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(valja)} lubadust -> {fail} ({os.path.getsize(fail) // 1024} KB)")


def main():
    read = oppeandmed()
    kontroll = {"taidetud": jarelkontroll(read, 2), "osaliselt": jarelkontroll(read, 3)}
    w = {2: opi([(r[1], r[2]) for r in read]), 3: opi([(r[1], r[3]) for r in read])}
    koal = loe(KAUST, "koalitsioon.json")
    kesk, kohti, kynnis, kaal, kaal61 = valitsused(koal)
    voim = {e: sum(x for c, x in kaal.items() if e in c) for e in KOODID}
    if "--kontroll" in sys.argv:
        print(json.dumps(kontroll, ensure_ascii=False, indent=1))
        nimed = ["vaba", "valitsuses"] + LIIGID + ["kulu", "konkreetne", "valissoltuvus", "hiline"]
        for k in (2, 3):
            print({n: round(a, 2) for n, a in zip(nimed, w[k])})
        print("2023 kohad", kohad({"REF": 31.24, "EKRE": 16.05, "KESK": 15.28, "E200": 13.33, "SDE": 9.27, "ISA": 8.21}))
        print("keskmine", {e: round(v, 1) for e, v in kesk.items()}, "kohad", {e: round(v, 1) for e, v in kohti.items()})
        print("valitsuses", {e: round(v, 2) for e, v in voim.items()})
        for c, x in sorted(kaal.items(), key=lambda t: -t[1])[:10]:
            print("  ", "+".join(c), round(x, 3))
        for vk in (0.0, 0.5, 1.0):
            k2 = valitsused(koal, vk, 3000)[3]
            print("välistuse kaal", vk, {e: round(sum(x for c, x in k2.items() if e in c), 2) for e in KOODID})
        return
    return arvuta(read, w, koal, kesk, kohti, kynnis, kaal, kaal61, voim, kontroll)


if __name__ == "__main__":
    main()
