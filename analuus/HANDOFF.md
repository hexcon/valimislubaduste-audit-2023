# HANDOFF: Eesti erakondade 2023. a valimislubaduste audit

Seis: 12.12.2026 õhtu (Europe/Tallinn). Audit on valmis. Teekonnad on suhtelised kausta `analuus/` suhtes; väljundid tekivad kausta `out/`.

## Tehtud

1. Metoodika ja andmeskeem: `BRIEF.md` (1. voor), `BRIEF2.md` (2. voor, teemaklastrid).
2. Esimene voor, kuus erakonnaagenti: `data/REF.json`, `EKRE.json`, `KESK.json`, `E200.json`, `ISA.json`, `SDE.json`.
   Kokku 715 kirjet (677 programmi, 38 kampaania). Muutmata koopia tekib `data/v1/` esimesel `apply_patches.py` käivitusel.
3. Viiteandmed: `data/koalitsioonid.json`, `data/haaletused.json` (45 kirjet), `data/majandus.json` (41 näitajat),
   `data/maksuparameetrid.json` (2023–2027).
4. Algtekstid, loetud brauseriga: EKRE programm ja riigikaitseprogramm (ümbersõnastatud punktid `data/_EKRE_programm_punktid.md`),
   Eesti 200 programm (algtekst ei ole repos).
5. Skriptid (`scripts/`): `compute.py` (koond, tundlikkus, heatmap, CSV), `leibkonnad.py`, `worklists.py`,
   `apply_patches.py`, `metoodika.py`, `build_xlsx.py`, `build_pdf.py`, `export_app_data.py` (veebirakenduse andmed). Rakenduse testid: repo `tests/e2e.py`.
6. Proovifailid `out/` kaustas: XLSX (recalc 0 viga), PDF (~85 lk), HTML (brauseris testitud, konsoolivigu pole).

## Valmis

- Teine voor: 6 klastrit, `patch/A_…E_*.json`, kokku 549 parandust. Faktikontroll: `patch/Z_faktikontroll.json` (19 parandust), aruanne `qa/faktikontroll.md`.
- Väljundid `out/`: XLSX (17 lehte), PDF (120 lk), HTML, JSON, CSV, Riigikogu_loppaaletused.csv, Faktikontrolli_aruanne.md. Kõik on ka repos kaustas `failid/`.

## Kolmas voor: Riigikogu hääletused (12.12.2026 õhtu)

- Töökeskkonnale lubati ligipääs api.riigikogu.ee ja www.riigiteataja.ee domeenidele.
- `scripts/rk_fetch.py` laeb XV koosseisu lõpphääletused (vahemälu `rk/cache/`, ei ole repos), `scripts/rk_build.py` koostab
  `data/rk_loppaaletused.json` ja `out/Riigikogu_loppaaletused.csv` (598 hääletust).
- `BRIEF3.md` järgi kõrvutasid kolm agenti lubadused hääletustega: `patch/V_*.json` (149 parandust).
- Avalik leht: https://hexcon.github.io/valimislubaduste-audit-2023/ (repo hexcon/valimislubaduste-audit-2023).

## Uuendamine tulevikus

1. Lisa parandused uue failina `patch/` kausta (sama vorming, vt BRIEF2.md).
2. Käivita järjekorras: rk_fetch.py ja rk_build.py (kui vaja uusi hääletusi), apply_patches.py, compute.py, leibkonnad.py, top20.py, narratiiv.py, metoodika.py, build_xlsx.py (+ recalc), build_pdf.py, export_app_data.py; repo juurkaustas `npm run build:offline` ja `npm test`.
3. Veebirakendus (repo juurkaust: index.html, assets/) loeb andmeid kaustast assets/data/. Tee push; GitHub Pages avaldab muudatuse.
4. Kontrolli: narratiiv.py prindib tundmatud ID-d; top20.py prindib hinnanguta vastuolud (lisa neile punktid SC sõnastikku).

## Lahtised küsimused faktikontrollist

REF-009, E200-052, KESK-069, REF-050 (häälte arvu konflikt ERR vs API), REF-062, KESK-045. EKRE ja Eesti 200 programmi algtekst on loetud,
kuid lubaduste nimekirja ei ole algteksti vastu uuesti läbi töötatud (allikas Sõna ja Tegu register).

## Algsed järgmised sammud (tehtud)

1. Rakenda parandused, arvuta koond uuesti.
2. Koosta `out/top20.json` (vastuolude järjestus 0–3 skaalal viies kriteeriumis) ja `out/narratiiv.json`
   (juhtkonna kokkuvõte, erakondade saavutused, ebaõnnestumised, positsiooni mõju, tundlikkuse kommentaar).
3. Ehita failid: `metoodika.py`, `build_xlsx.py` + recalc, `build_pdf.py`, `build_html.py`, `compute.py` CSV.
4. Sõltumatu faktikontrolli agent: pistelised URL-id, kuupäevad, eelnõude numbrid, hindamise ühtlus erakondade vahel.
5. Kontrolli renderdust (PDF lehed pildina, HTML ekraanipilt), saada failid.

## Teadaolevad piirangud

- Wayback Machine on blokeeritud: programmide hilisemat muutmist ei saa kontrollida.
- Riigi Teataja ja api.riigikogu.ee on alates 12.12.2026 õhtust shellist kättesaadavad (domeenid lubatud). Hääletusandmed sisaldavad ainult lõpphääletusi.
- KESK ja osaliselt E200, EKRE lubadused eraldati esimeses voorus Sõna ja Tegu registri kaudu.
- Esimeses voorus sai ühine veebiotsingu limiit täis. Pärast kolme vooru on kontrollimata umbes 150 ja ebamääraseid 54 programmilubadust.
- Faktikontrolli aruanne (`qa/faktikontroll.md`) on koostatud enne hääletusandmete vooru.
