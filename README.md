# Eesti erakondade 2023. aasta Riigikogu valimislubaduste audit

Interaktiivne töölaud: https://hexcon.github.io/valimislubaduste-audit-2023/

Seis 12.12.2026. Analüüsiperiood 05.03.2023–12.12.2026. Audit hõlmab kuut Riigikokku pääsenud erakonda:
Reformierakond, EKRE, Keskerakond, Eesti 200, Isamaa ja SDE.

- 715 kirjet: 677 ametliku programmi lubadust ja 38 kampaanialubadust.
- Iga kirje juures on staatus, erakonna järjepidevus ja roll, põhjendus ning allikate lingid.
- Erakondade järjepidevus põhineb võimaluse korral Riigikogu avaandmete API 598 lõpphääletusel (XV koosseis).
- Töölaud töötab ühe HTML-failina ilma serverita: filtrid, otsing, erakondade võrdlus, detailvaade ja CSV eksport.
- Lehel on samm-sammuline õpetus (nupp „Kuidas lehte kasutada?”) ja lihtsas keeles sõnastik.

## Failid

| Fail | Mis see on |
|---|---|
| [Täielik raport (PDF)](failid/Erakondade_valimislubaduste_audit.pdf) | Kokkuvõte, metoodika, iga erakonna lubadused, vastuolud, hääletused ja allikad (~120 lk). |
| [Exceli tabel](failid/Erakondade_valimislubaduste_audit.xlsx) | Kõik lubadused filtrite ja valemitega, koondtulemused, hääletused, majandusnäitajad. |
| [Riigikogu lõpphääletused (CSV)](failid/Riigikogu_loppaaletused.csv) | XV koosseisu 598 lõpphääletust fraktsioonide kaupa (allikas: api.riigikogu.ee). |
| [Lubadused (CSV)](failid/Erakondade_valimislubaduste_audit.csv) | Kõik 715 kirjet tabelina (semikoolon eraldajaks, UTF-8). |
| [Masinloetavad andmed (JSON)](failid/Erakondade_valimislubaduste_audit.json) | Lubadused, koondtulemused, tundlikkusanalüüs, metoodika ja leibkondade arvutus. |
| [Faktikontrolli aruanne](failid/Faktikontrolli_aruanne.md) | Sõltumatu pistelise kontrolli tulemused (62 kirjet). Koostatud enne hääletusandmete vooru. |

## Analüüsi kordamine

Skriptid, lähteandmed, metoodika juhendid ja töö seis on kaustas [`analuus/`](analuus/). Sealne README selgitab, kuidas kõik tulemused uuesti koostada.

## Piirangud

- Protsendid ei ole erakondade vahel otse võrreldavad: programmide katvus on osaline ja erinev.
- 204 programmilubadust jäi kontrollimatuks. Kontrollimatu ei tähenda täitmata.
- Audit on koostatud tehisintellekti uurimisagentide abil ja seda on kontrollitud pistelise faktikontrolliga.
  See ei ole ametlik hinnang ega valimissoovitus.
