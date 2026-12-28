# Eesti erakondade 2023. aasta Riigikogu valimislubaduste audit

**Ava leht: https://hexcon.github.io/valimislubaduste-audit-2023/**

*English version: https://hexcon.github.io/valimislubaduste-audit-2023/en/*

Kas erakonnad tegid seda, mida nad 2023. aasta Riigikogu valimistel lubasid? See leht näitab, mida lubati, mis sellest sai ja kust see info pärit on.

> Audit on koostatud tehisintellekti uurimisagentide abil ja seda on kontrollitud pistelise faktikontrolliga.
> See ei ole ametlik hinnang ega valimissoovitus. Leht ei ütle, kelle poolt hääletada.

Seis 15.12.2026. Vaadeldav periood: 5. märts 2023 kuni 15. detsember 2026. 2027. aasta lubaduste seis on 28.12.2026. Mis ja millal muutus, näed lehe lõpus olevast muudatuste logist.

## Mis siin on

- **914 lubadust** kuuelt Riigikokku pääsenud erakonnalt: Reformierakond, EKRE, Keskerakond, Eesti 200, Isamaa ja SDE.
  Neist 876 on erakondade ametlikest valimisprogrammidest ja 38 erakonnajuhtide valimiseelsetest sõnavõttudest (need on eraldi ega mõjuta protsente).
- **Iga lubaduse juures on kirjas, mis sellest sai:** täidetud, osaliselt täidetud, töös, täitmata, tehti hoopis vastupidist või aega on veel. Hinnangu juures on põhjendus ja allikate lingid.
- **Eraldi on hinnatud, kas erakond ise tegutses oma lubaduse järgi.** Opositsioonierakond ei saa lubadust üksi ellu viia, aga ta saab algatada eelnõu ja hääletada. Nii on opositsioon ja valitsus hinnatud õiglasemalt.
- **Leht „Lubadused 2027”** näitab, mida kuus erakonda lubavad 7. märtsi 2027 valimisteks ja kus nad on sama varem lubanud.
  Iga lubadus sai arvutusliku tõenäosuse, et see saab tehtud enne 2031. aasta märtsi. Protsent on hinnang, mitte ennustus ühe lubaduse kohta.

## Kuidas see koostati

1. Tehisintellekti uurimisagendid töötasid läbi erakondade 2023. aasta valimisprogrammid ja eraldasid neist konkreetsed lubadused.
2. Iga lubaduse kohta otsiti allikaid: Riigi Teataja, Riigikogu, ministeeriumid, Statistikaamet ja ERR.
3. Riigikogu avaandmetest laaditi alla kõik selle koosseisu hääletused (598 lõpphääletust ja 1369 muud hääletust, nt eelnõude tagasilükkamised ja eelarve muudatusettepanekud) ja eelnõud (1123). Nii on näha, kuidas iga fraktsioon tegelikult hääletas ja milliseid eelnõusid algatas, ka neid, mis tagasi lükati.
4. Sama teemaga lubadusi hinnati kõigi erakondade puhul samade reeglite järgi.
5. Eraldi agendid kontrollisid kõik vastuolujuhtumid ja juhuvalimi kaks korda üle ning hiljem lisatud 199 lubadust kõik ükshaaval.
6. Iga erakonna programmist on andmestikus hinnanguliselt vähemalt 60% konkreetsetest lubadustest (EKRE lühemast programmist peaaegu kõik).

2027. aasta lubaduste kogumise reeglid ja tõenäosuse valem on failis [`analuus/BRIEF_2027.md`](analuus/BRIEF_2027.md).

Kogu metoodika on kirjas täielikus raportis ja kaustas [`analuus/`](analuus/).

## Kuidas lehte kasutada

Lehe ülaosas on nupp **„Kuidas lehte kasutada?”**. See avab lühikese, umbes kaheminutilise õpetuse, mis näitab samm-sammult, mida iga osa tähendab. Esimesel külastusel pakutakse seda ka ise. Kui mõni sõna on segane, vajuta **„Sõnastik”**.

Kõige lihtsam on alustada nii:

1. Vali ülevalt erakond või teema, mis sind huvitab, näiteks pensionid või maksud.
2. Keri alla lubaduste tabelini ja klõpsa mõnel real. Avaneb selgitus koos allikate linkidega.
3. Kui tahad mõnda lubadust jagada, on detailvaates nupp **„Kopeeri link”**. Lingiga avaneb täpselt sama vaade, näiteks
   [kõik Isamaa pensionilubadused](https://hexcon.github.io/valimislubaduste-audit-2023/#erakond=Isamaa&valdkond=Pensionid).

Kes tahab süveneda, leiab lehe lõpust ja allolevast tabelist täieliku raporti, Exceli tabeli ja Riigikogu andmed.

## Mida silmas pidada

- **Erakondi ei saa protsentide järgi lihtsalt pingeritta panna.** Valitsuses olnud erakonnal oli võimalus oma lubadusi täita, opositsioonil mitte. Ka see, kui suure osa iga erakonna programmist jõudsime läbi vaadata, on erinev.
- **Kõiki lubadusi ei õnnestunud kontrollida.** 91 programmilubadust on kontrollimatud: 38 puhul ei leitud piisavalt infot ja 53 on liiga üldised, et neid mõõta. „Kontrollimatu” ei tähenda „täitmata”.
- **Paljude lubaduste aeg pole veel täis.** Kui lubadusel tähtaega polnud, loetakse tähtajaks Riigikogu koosseisu volituste lõppu märtsis 2027.
- **2027. aasta nimekirjad ei ole võrdselt valmis.** Osa erakondi ei olnud 28.12.2026 seisuga täisprogrammi avaldanud. Seepärast ei näita lubaduste arv, kes lubab rohkem.
- **Tehisintellekt võib eksida.** Kõik allikad on lingitud, et saaksid ise üle kontrollida.

## Leidsid vea?

Kui leiad vea või tead allikat, mis hinnangut muudab, ava siin repositooriumis [uus teema (issue)](https://github.com/hexcon/valimislubaduste-audit-2023/issues). Lisa lubaduse tunnus (näiteks `REF-031`), mis on valesti ja allika link.

## Failid

| Fail | Mis see on |
|---|---|
| [Täielik raport (PDF)](failid/Erakondade_valimislubaduste_audit.pdf) | Kõige parem lugemiseks: kokkuvõte, metoodika, iga erakonna lubadused, vastuolud, hääletused ja allikad (~170 lk). |
| [Exceli tabel](failid/Erakondade_valimislubaduste_audit.xlsx) | Kõik lubadused filtrite ja valemitega, koondtulemused, hääletused, eelnõud ja majandusnäitajad. |
| [Riigikogu lõpphääletused (CSV)](failid/Riigikogu_loppaaletused.csv) | Selle koosseisu 598 lõpphääletust fraktsioonide kaupa (allikas: Riigikogu avaandmed). |
| [Riigikogu muud hääletused (CSV)](failid/Riigikogu_muud_haaletused.csv) | 1369 muud täiskogu hääletust: eelnõude tagasilükkamised, muudatusettepanekud ja katkestamised fraktsioonide kaupa. |
| [Riigikogu eelnõud (CSV)](failid/Riigikogu_eelnoud.csv) | Selle koosseisu 1123 eelnõu: kes algatas, mis sai ja lühikokkuvõte (allikas: Riigikogu avaandmed). |
| [Lubadused (CSV)](failid/Erakondade_valimislubaduste_audit.csv) | Kõik 914 lubadust tabelina. Avaneb Excelis. |
| [Masinloetavad andmed (JSON)](failid/Erakondade_valimislubaduste_audit.json) | Programmeerijatele ja andmeanalüütikutele: lubadused, koondtulemused, metoodika ja leibkondade arvutus. |
| [Võrguühenduseta versioon](failid/valimislubadused_offline.html) | Sama leht ühe failina. Töötab ka ilma internetita: lae alla ja ava brauseris. |
| [Faktikontrolli aruanne](failid/Faktikontrolli_aruanne.md) | Kolme sõltumatu kontrolli tulemused. Teises vaadati üle kõik vastuolujuhtumid ja 40 juhuslikku lubadust (parandati 13 kirjet 70-st), kolmandas kõik 199 hiljem lisatud lubadust (parandati 29), neljas kuni kuues kontroll vaatasid üle erakondade tegevuse uued tõendid ja hiljem leitud tulemused (parandati 22 kirjet 66-st, 5 kirjet 40-st ja 4 kirjet 37-st). |

---

## Tehniline osa

### Rakendus

Leht on staatiline veebirakendus ilma serveripoolse osata. GitHub Pages serveerib seda otse repo juurkaustast.

```
index.html               lehe märgendus (skripte ja stiile sees ei ole)
assets/css/app.css       stiilid, hele ja tume režiim
assets/js/main.js        käivitus: laeb andmed, seob juhtelemendid ja vaated
assets/js/config.js      erakonnad, staatused, valdkonnarühmad, värvid
assets/js/state.js       filtrite olek aadressiribal (jagatavad lingid)
assets/js/stats.js       koondnäitajad (sama metoodika nagu raportis)
assets/js/data.js        andmete laadimine
assets/js/views/         graafikud, tabelid, võrdlus, lubaduste nimekiri ja detailvaade, 2027. aasta leht
assets/js/tour.js        samm-sammuline õpetus
assets/js/csv.js         CSV eksport
assets/js/theme.js       hele ja tume režiim
assets/data/             lubadused (2023 ja 2027), erakondade metaandmed, failide nimekiri (JSON)
tools/build-offline.mjs  koostab võrguühenduseta ühe faili versiooni
tests/e2e.py             otsast lõpuni testid päris brauseris
```

Filtrid ja avatud lubadus salvestuvad aadressi `#`-osasse, näiteks `#erakond=Isamaa&valdkond=Pensionid` või
[`#id=KESK-055`](https://hexcon.github.io/valimislubaduste-audit-2023/#id=KESK-055).

### Kohalik käivitamine

ES-moodulid ei tööta `file://` aadressilt, seega käivita kohalik server:

```
python3 -m http.server 8000      # ava http://localhost:8000
```

Ilma serverita saab kasutada võrguühenduseta versiooni `failid/valimislubadused_offline.html`.

### Andmete uuendamine, ehitus ja testid

```
cd analuus && python3 scripts/export_app_data.py && cd ..   # analuus/out -> assets/data
python3 analuus/scripts/lubadused2027.py                    # 2027. aasta lubadused ja tõenäosused
npm install                                                 # esbuild (ainult võrguühenduseta versiooni jaoks)
npm run build:offline                                       # failid/valimislubadused_offline.html
pip install playwright && python3 -m playwright install chromium
npm test                                                    # tests/e2e.py, 35 kontrolli
```

### Analüüsi kordamine

Skriptid, lähteandmed, uurimisagentide juhendid ja töö seis on kaustas [`analuus/`](analuus/). Sealne README selgitab, kuidas kõik tulemused uuesti koostada.
