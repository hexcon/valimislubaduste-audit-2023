# Analüüs: skriptid, andmed ja metoodika

See kaust sisaldab kõike, mida on vaja auditi tulemuste kordamiseks ja uuendamiseks.

| Kaust või fail | Sisu |
|---|---|
| `BRIEF.md`, `BRIEF2.md`, `BRIEF3.md` | Uurimisagentide juhendid: metoodika, staatused, andmeskeem (1. voor erakonniti, 2. voor teemade kaupa, 3. voor Riigikogu hääletused). |
| `HANDOFF.md` | Töö seis, tehtud sammud, lahtised küsimused ja piirangud. |
| `data/v1/` | Esimese vooru lähteandmed erakondade kaupa (muutmata). |
| `data/*.json` | Parandatud andmed ja viiteandmed: koalitsioonid, hääletused, majandusnäitajad, maksuparameetrid, Riigikogu lõpphääletused. |
| `patch/` | Teise vooru, faktikontrolli ja hääletusvooru parandused. Rakendatakse tähestiku järjekorras, viimasena faktikontroll (`Z_`). |
| `qa/` | Faktikontrolli aruanne ja kontrollitud valim. |
| `scripts/` | Andmetöötlus ja väljundite koostamine. |

## Kordamine

Vaja on Python 3.11+, paketid `openpyxl`, `reportlab`, `matplotlib`, `pillow` ning PDF-i jaoks DejaVu fondid
(`/usr/share/fonts/truetype/dejavu/`, Linuxis pakett `fonts-dejavu`).

Käivita kaustast `analuus/`:

```
python3 scripts/apply_patches.py   # data/v1 + patch/ -> data/*.json
python3 scripts/compute.py         # koond, tundlikkus, CSV
python3 scripts/leibkonnad.py      # näidisleibkondade mõju
python3 scripts/top20.py           # vastuolude järjestus
python3 scripts/narratiiv.py       # kokkuvõtte tekstid
python3 scripts/metoodika.py
python3 scripts/build_xlsx.py
python3 scripts/build_pdf.py
python3 scripts/build_html.py      # out/Erakondade_valimislubaduste_dashboard.html
```

Väljundid tekivad kausta `out/`. Avalik leht on repo juurkaustas `index.html`: selle uuendamiseks kopeeri
`out/Erakondade_valimislubaduste_dashboard.html` nimega `index.html` repo juurkausta.

Riigikogu hääletuste uuendamiseks käivita `scripts/rk_fetch.py` ja `scripts/rk_build.py`. Need laadivad andmed
avaandmete API-st (`api.riigikogu.ee`) ja kirjutavad `data/rk_loppaaletused.json`. Vahemälu (`rk/`) ei ole repos.

Teise kausta kasutamiseks sea keskkonnamuutuja `AUDIT_BASE`. Vaikimisi on selleks see kaust.

Kordatavust on kontrollitud: kogu ahel annab ainult selle kausta failidest samad tulemused nagu avaldatud versioon.

## Märkused

- Esimese vooru lubadused eraldasid tehisintellekti uurimisagendid programmidest ja avalikest allikatest. Nende väljund on `data/v1/`.
- Erakondade programmide originaaltekste siin ei ole. Iga lubaduse juures on viide programmi asukohale ja URL.
- Vastuolude järjestuse punktid (`scripts/top20.py`) ja kokkuvõtte tekstid (`scripts/narratiiv.py`) on koostaja kaalutlus. Reeglid on kirjas metoodikas.
