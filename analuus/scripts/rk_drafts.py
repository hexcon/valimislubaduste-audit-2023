#!/usr/bin/env python3
"""Laeb Riigikogu API-st kõik XV koosseisu eelnõud koos algatajate, sisukokkuvõtte ja lugemistega."""
import datetime as dt
import json, os, time, urllib.request, concurrent.futures as cf

BASE = os.path.join(os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "rk")
CACHE = os.path.join(BASE, "cache"); os.makedirs(CACHE, exist_ok=True)
API = "https://api.riigikogu.ee/api"


def get(url, path=None):
    if path and os.path.exists(path): return json.load(open(path, encoding="utf-8"))
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"Accept": "application/json"}), timeout=90) as r:
                d = json.loads(r.read().decode("utf-8"))
            if path: json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False)
            return d
        except Exception as e:
            err = e; time.sleep(3 * (i + 1))
    raise err


lst, page = [], 0
while True:
    d = get(f"{API}/volumes/drafts?membership=15&page={page}&size=100&lang=et", os.path.join(CACHE, f"drafts_p{page}_{dt.date.today()}.json"))
    lst += d.get("_embedded", {}).get("content", [])
    if page + 1 >= d["page"]["totalPages"]: break
    page += 1
print("eelnõusid nimekirjas", len(lst), flush=True)
with cf.ThreadPoolExecutor(3) as ex:
    det = list(ex.map(lambda x: get(f"{API}/volumes/drafts/{x['uuid']}?lang=et", os.path.join(CACHE, f"draft_{x['uuid']}.json")), lst))
json.dump(det, open(os.path.join(BASE, "eelnoud_raw.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("detaile", len(det))
