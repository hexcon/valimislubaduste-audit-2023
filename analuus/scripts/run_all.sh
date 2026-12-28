#!/usr/bin/env bash
# Kogu analüüsi uuesti ehitamine: Riigikogu andmed, parandused, arvutused, väljundfailid ja veebirakenduse andmed.
# Kasutus (repo juurest):  bash analuus/scripts/run_all.sh
#   SKIP_FETCH=1  jätab Riigikogu API päringud vahele (kasutab olemasolevaid data/rk_*.json faile)
#   RECALC=/tee/recalc.py  arvutab Exceli valemid LibreOffice'iga ümber (soovitatav)
set -euo pipefail
SCRIPTS="$(cd "$(dirname "$0")" && pwd)"
export AUDIT_BASE="${AUDIT_BASE:-$(dirname "$SCRIPTS")}"
APP="$(dirname "$AUDIT_BASE")"
cd "$AUDIT_BASE"
mkdir -p out rk/cache
py() { echo "== $1"; python3 "$SCRIPTS/$1"; }

if [ "${SKIP_FETCH:-0}" != "1" ]; then
  py rk_fetch.py; py rk_build.py; py rk_drafts.py; py rk_drafts_build.py; py rk_all_votes.py
fi
for s in apply_patches.py compute.py leibkonnad.py top20.py narratiiv.py metoodika.py build_xlsx.py; do py "$s"; done
if [ -n "${RECALC:-}" ]; then python3 "$RECALC" out/Erakondade_valimislubaduste_audit.xlsx 180; fi
py build_pdf.py
py build_json.py

# väljundid allalaadimiste kausta
for f in Erakondade_valimislubaduste_audit.pdf Erakondade_valimislubaduste_audit.xlsx Erakondade_valimislubaduste_audit.csv \
         Erakondade_valimislubaduste_audit.json Riigikogu_loppaaletused.csv Riigikogu_muud_haaletused.csv Riigikogu_eelnoud.csv; do
  [ -f "out/$f" ] && cp "out/$f" "$APP/failid/$f"
done
# faktikontrolli aruanne: uusim kontroll enne, rühmad A, B, C järjest
python3 - "$APP/failid/Faktikontrolli_aruanne.md" <<'PYEOF'
import glob, re, sys
fs = glob.glob("qa/faktikontroll*.md")
def key(f):
    m = re.match(r"qa/faktikontroll(\d*)_?([A-Z]?)\.md", f)
    return (-(int(m.group(1)) if m.group(1) else 1), m.group(2)) if m else (0, f)
open(sys.argv[1], "w", encoding="utf-8").write("\n\n---\n\n".join(open(f, encoding="utf-8").read() for f in sorted(fs, key=key)))
PYEOF

# 2027. aasta lubadused ja tõenäosused (vajab assets/data/lubadused.json faili)
AUDIT_APP_DIR="$APP" python3 "$SCRIPTS/export_app_data.py"
AUDIT_APP_DIR="$APP" python3 "$SCRIPTS/lubadused2027.py"

# veebirakenduse andmed ja võrguühenduseta fail (kaks korda, et failisuurused oleksid õiged)
for i in 1 2; do
  AUDIT_APP_DIR="$APP" python3 "$SCRIPTS/export_app_data.py"
  (cd "$APP" && npm run --silent build:offline)
done
echo "valmis"
