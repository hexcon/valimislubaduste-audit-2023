#!/usr/bin/env python3
"""Koostab koondfaili out/Erakondade_valimislubaduste_audit.json teiste väljundite põhjal."""
import json, os
BASE = os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); O = f"{BASE}/out"
L = lambda n: json.load(open(f"{O}/{n}", encoding="utf-8"))
old = L("Erakondade_valimislubaduste_audit.json") if os.path.exists(f"{O}/Erakondade_valimislubaduste_audit.json") else {}
k = L("koond.json"); t = L("top20.json"); lub = L("lubadused.json")
out = {"koostatud": "2026-12-12", "periood": old.get("periood", ["2023-03-05", "2026-12-12"]),
       "metoodika": L("metoodika.json"), "koond": k["koond"], "tundlikkus": k["tundlikkus"],
       "vastuolude_jarjestus": t if isinstance(t, list) else t.get("top20", t),
       "leibkonnad": L("leibkonnad.json"), "lubadused": lub if isinstance(lub, list) else lub.get("lubadused", lub)}
json.dump(out, open(f"{O}/Erakondade_valimislubaduste_audit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("lubadusi", len(out["lubadused"]), "vastuolude järjestus", len(out["vastuolude_jarjestus"]))
