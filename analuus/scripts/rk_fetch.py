#!/usr/bin/env python3
"""Laeb Riigikogu API-st XV koosseisu lõpphääletused koos liikmete otsustega (vahemälu kaustas rk/cache)."""
import json, os, sys, time, datetime as dt, urllib.request, concurrent.futures as cf

BASE = os.path.join(os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "rk"); CACHE = f"{BASE}/cache"; os.makedirs(CACHE, exist_ok=True)
API = "https://api.riigikogu.ee/api"


def get(url, path=None, tries=4):
    if path and os.path.exists(path):
        return json.load(open(path, encoding="utf-8"))
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"Accept": "application/json"}), timeout=60) as r:
                d = json.loads(r.read().decode("utf-8"))
            if path: json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False)
            return d
        except Exception as e:
            err = e; time.sleep(2 * (i + 1))
    raise err


# 1) hääletuste nimekiri kuude kaupa
start, end = dt.date(2023, 4, 10), dt.date(2026, 12, 12)
sessions = []
d = start
while d <= end:
    e = min((d.replace(day=28) + dt.timedelta(days=4)).replace(day=1) - dt.timedelta(days=1), end)
    sessions += get(f"{API}/votings?startDate={d}&endDate={e}&lang=et", f"{CACHE}/list_{d}.json")
    d = e + dt.timedelta(days=1)
votes = [v | {"sittingTitle": s["title"], "membership": s.get("membership")} for s in sessions for v in s.get("votings", [])
         if v.get("type", {}).get("code") != "KOHALOLEKU_KONTROLL"]
final = [v for v in votes if "lõpphääletus" in (v.get("description") or "").lower()]
print("istungeid", len(sessions), "hääletusi", len(votes), "lõpphääletusi", len(final), flush=True)

# 2) lõpphääletuste detailid
def det(v):
    return get(f"{API}/votings/{v['uuid']}?lang=et", f"{CACHE}/v_{v['uuid']}.json")
out = []
with cf.ThreadPoolExecutor(4) as ex:
    for i, d_ in enumerate(ex.map(det, final), 1):
        out.append(d_)
        if i % 100 == 0: print(" detaile", i, flush=True)
json.dump(out, open(f"{BASE}/loppaaletused_raw.json", "w", encoding="utf-8"), ensure_ascii=False)
print("valmis", len(out))
