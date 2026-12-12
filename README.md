# Eesti erakondade 2023. aasta Riigikogu valimislubaduste audit

Interaktiivne töölaud: https://hexcon.github.io/valimislubaduste-audit-2023/

Seis 12.12.2026. Analüüsiperiood 05.03.2023–12.12.2026. Audit hõlmab kuut Riigikokku pääsenud erakonda:
Reformierakond, EKRE, Keskerakond, Eesti 200, Isamaa ja SDE.

- 715 kirjet: 677 ametliku programmi lubadust ja 38 kampaanialubadust.
- Iga kirje juures on staatus, erakonna järjepidevus ja roll, põhjendus ning allikate lingid.
- Erakondade järjepidevus põhineb võimaluse korral Riigikogu avaandmete API 598 lõpphääletusel (XV koosseis).
- Töölaud: filtrid, otsing, erakondade võrdlus, detailvaade, CSV eksport ja jagatavad lingid. Olemas ka võrguühenduseta ühe faili versioon.
- Lehel on samm-sammuline õpetus (nupp „Kuidas lehte kasutada?”) ja lihtsas keeles sõnastik.

## Rakendus

Töölaud on staatiline veebirakendus ilma serveripoolse osata. GitHub Pages serveerib seda otse repo juurkaustast.

```
index.html               lehe märgendus (skripte ja stiile sees ei ole)
assets/css/app.css       stiilid, hele ja tume režiim
assets/js/main.js        käivitus: laeb andmed, seob juhtelemendid ja vaated
assets/js/config.js      erakonnad, staatused, valdkonnarühmad, värvid
assets/js/state.js       filtrite olek aadressiribal (jagatavad lingid)
assets/js/stats.js       koondnäitajad (sama metoodika nagu raportis)
assets/js/data.js        andmete laadimine
assets/js/views/         graafikud, tabelid, võrdlus, lubaduste nimekiri ja detailvaade
assets/js/tour.js        samm-sammuline õpetus
assets/js/csv.js         CSV eksport
assets/js/theme.js       hele ja tume režiim
assets/data/             lubadused, erakondade metaandmed, failide nimekiri (JSON)
tools/build-offline.mjs  koostab võrguühenduseta ühe faili versiooni
tests/e2e.py             otsast lõpuni testid päris brauseris
```

Jagatavad lingid: filtrid ja avatud lubadus salvestuvad aadressi `#`-osasse, näiteks
[`#erakond=Isamaa&valdkond=Pensionid`](https://hexcon.github.io/valimislubaduste-audit-2023/#erakond=Isamaa&valdkond=Pensionid)
või [`#id=KESK-055`](https://hexcon.github.io/valimislubaduste-audit-2023/#id=KESK-055).

### Kohalik käivitamine

ES-moodulid ei tööta `file://` aadressilt, seega käivita kohalik server:

```
python3 -m http.server 8000      # ava http://localhost:8000
```

Ilma serverita saab kasutada võrguühenduseta versiooni `failid/valimislubadused_offline.html`.

### Andmete uuendamine, ehitus ja testid

```
cd analuus && python3 scripts/export_app_data.py && cd ..   # analuus/out -> assets/data
npm install                                                 # esbuild (ainult võrguühenduseta versiooni jaoks)
npm run build:offline                                       # failid/valimislubadused_offline.html
pip install playwright && python3 -m playwright install chromium
npm test                                                    # tests/e2e.py, 17 kontrolli
```

## Failid

| Fail | Mis see on |
|---|---|
| [Täielik raport (PDF)](failid/Erakondade_valimislubaduste_audit.pdf) | Kokkuvõte, metoodika, iga erakonna lubadused, vastuolud, hääletused ja allikad (~135 lk). |
| [Exceli tabel](failid/Erakondade_valimislubaduste_audit.xlsx) | Kõik lubadused filtrite ja valemitega, koondtulemused, hääletused, majandusnäitajad. |
| [Riigikogu lõpphääletused (CSV)](failid/Riigikogu_loppaaletused.csv) | XV koosseisu 598 lõpphääletust fraktsioonide kaupa (allikas: api.riigikogu.ee). |
| [Riigikogu eelnõud (CSV)](failid/Riigikogu_eelnoud.csv) | XV koosseisu 1123 eelnõu: algatajad, algatajate fraktsioonid, seis ja kokkuvõte (allikas: api.riigikogu.ee). |
| [Lubadused (CSV)](failid/Erakondade_valimislubaduste_audit.csv) | Kõik 715 kirjet tabelina (semikoolon eraldajaks, UTF-8). |
| [Masinloetavad andmed (JSON)](failid/Erakondade_valimislubaduste_audit.json) | Lubadused, koondtulemused, tundlikkusanalüüs, metoodika ja leibkondade arvutus. |
| [Võrguühenduseta versioon](failid/valimislubadused_offline.html) | Sama töölaud ühe HTML-failina, töötab ka ilma internetita. |
| [Faktikontrolli aruanne](failid/Faktikontrolli_aruanne.md) | Sõltumatu pistelise kontrolli tulemused (62 kirjet). Koostatud enne hääletusandmete ja eelnõude vooru. |

## Analüüsi kordamine

Skriptid, lähteandmed, metoodika juhendid ja töö seis on kaustas [`analuus/`](analuus/). Sealne README selgitab, kuidas kõik tulemused uuesti koostada.

## Piirangud

- Protsendid ei ole erakondade vahel otse võrreldavad: programmide katvus on osaline ja erinev.
- 133 programmilubadust on kontrollimatud (80 kontrollimata, 53 mõõtmiseks liiga ebamäärased). Kontrollimatu ei tähenda täitmata.
- Audit on koostatud tehisintellekti uurimisagentide abil ja seda on kontrollitud pistelise faktikontrolliga.
  See ei ole ametlik hinnang ega valimissoovitus.
