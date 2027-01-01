# Analüüs: skriptid, andmed ja metoodika

See kaust sisaldab kõike, mida on vaja auditi tulemuste kordamiseks ja uuendamiseks.

| Kaust või fail | Sisu |
|---|---|
| `BRIEF.md` … `BRIEF11.md` | Uurimisagentide juhendid: metoodika, staatused, andmeskeem (1. voor erakonniti, 2. voor teemade kaupa, 3. voor Riigikogu hääletused, 4. voor eelnõude register, 5. voor teine faktikontroll, 6. voor katvuse laiendamine, 7. voor uute kirjete kontroll, 8. voor erakonna tegevus muudest hääletustest, 8V selle kontroll, 9. voor kontrollimata tulemused ja eelnõude muudatusettepanekud, 9V selle kontroll, 10. voor viimane kontrollimata tulemuste otsing, 10V selle kontroll). |
| `BRIEF_2027.md` | 2027. aasta lubadused: mis loeb lubaduseks, andmeskeem, pimekodeerimine, tõenäosuse valem ja uuendamine. |
| `HANDOFF.md` | Töö seis, tehtud sammud, lahtised küsimused ja piirangud. |
| `data/v1/` | Esimese vooru lähteandmed erakondade kaupa (muutmata). |
| `data/*.json` | Parandatud andmed ja viiteandmed: koalitsioonid, hääletused, majandusnäitajad, maksuparameetrid, Riigikogu lõpphääletused ja eelnõude register. |
| `data/2027/` | 2027. aasta lubadused erakondade kaupa, välja jäetud kirjed, kodeering, ühised teemad, küsitlused ja välistused. |
| `patch/` | Parandused tähestiku järjekorras: A–E teine voor, U faktikontroll, V hääletused, W neljas voor (eelnõud), X toimetaja, Y teine faktikontroll, Z_katvus uued kirjed (6. voor), Zy kolmas faktikontroll (7. voor), Zz toimetaja, Zzz 8. voor, Zzzz neljas faktikontroll, Zzzzz toimetaja, Zzzzzz 9. voor, Zzzzzzz viies faktikontroll, Zzzzzzzz toimetaja, Zzzzzzzzz 10. voor, Zzzzzzzzzz kuues faktikontroll, Zzzzzzzzzzz ja Zzzzzzzzzzzz toimetaja, Zzzzzzzzzzzzz kuine uuendus 01.01.2027 (`BRIEF_2027-01.md`), Zzzzzzzzzzzzzz selle kontroll (`BRIEF_2027-01V.md`). |
| `qa/` | Faktikontrolli aruanne ja kontrollitud valim. |
| `scripts/` | Andmetöötlus ja väljundite koostamine. |

## Kõik korraga

`bash analuus/scripts/run_all.sh` (repo juurest) ehitab kõik uuesti: Riigikogu andmed, parandused, arvutused, väljundfailid ja veebirakenduse andmed. `SKIP_FETCH=1` jätab Riigikogu API päringud vahele.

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
python3 scripts/build_json.py
python3 scripts/export_app_data.py # veebirakenduse andmed -> ../assets/data/
python3 scripts/lubadused2027.py   # 2027. aasta lubadused ja tõenäosused -> ../assets/data/
```

Väljundid tekivad kausta `out/`. Veebirakendus asub repo juurkaustas ja loeb andmeid kaustast `assets/data/`.
Võrguühenduseta versiooni koostamine ja testid on kirjeldatud repo juurkausta README-s.

Riigikogu andmete uuendamiseks käivita `scripts/rk_fetch.py`, `scripts/rk_build.py`, `scripts/rk_drafts.py` ja
`scripts/rk_drafts_build.py`, seejärel `scripts/rk_all_votes.py` (muud hääletused). Need laadivad andmed avaandmete API-st (`api.riigikogu.ee`) ja kirjutavad
`data/rk_loppaaletused.json`, `data/rk_eelnoud.json` ning `data/rk_muud_haaletused.json`. Vahemälu (`rk/`) ei ole repos.

Teise kausta kasutamiseks sea keskkonnamuutuja `AUDIT_BASE`. Vaikimisi on selleks see kaust.

Kordatavust on kontrollitud: kogu ahel annab ainult selle kausta failidest samad tulemused nagu avaldatud versioon.

## Märkused

- Esimese vooru lubadused eraldasid tehisintellekti uurimisagendid programmidest ja avalikest allikatest. Nende väljund on `data/v1/`.
- Erakondade programmide originaaltekste siin ei ole. Iga lubaduse juures on viide programmi asukohale ja URL.
- Vastuolude järjestuse punktid (`scripts/top20.py`) ja kokkuvõtte tekstid (`scripts/narratiiv.py`) on koostaja kaalutlus. Reeglid on kirjas metoodikas.
