# Faktikontroll 4, rühm B: 8. vooru muudatused (REF, E200, ISA, SDE)

Kontrolli kuupäev on 14.12.2026. Kontrollija ei koostanud ühtegi kontrollitavat kirjet.

**Ulatus:** 30 kirjet: `patch/Zzz_r8_REF.json` (12), `Zzz_r8_E200.json` (4), `Zzz_r8_ISA.json` (9) ja `Zzz_r8_SDE.json` (5). Kõigi 30 patši tekst vastab `out/lubadused.json`-ile.

**Väljund:** `patch/Zzzz_fk4_B.json`, 7 patši. JSON on valideeritud, väljad kuuluvad ALLOWED-hulka ja iga muudetud `pohjendus` lõpeb märkusega „[Faktikontroll 4, 14.12.2026: …]“. Fail järjestub pärast `Zzz_r8_*` faile. `apply_patches.py`-d ma ei käivitanud.

**Kontrolli meetod:**
- **Hääletused:** avasin API-st kõik 34 patšides viidatud hääletust (`/api/votings/{uuid}`) ja arvutasin fraktsioonide jaotuse ise üksikhäältest. Kõik viidatud arvud klappisid.
- **Eelnõud ja ministeeriumid:** kontrollisin eelnõude algatajaid (`rk_eelnoud.json`) ja ministeeriumi toimikukoode API EIS-teadetest: KAM-25-1346, KLIM-23-0942, KLIM-24-0805, JDM-25-0243 ja SIM-24-0222. Ministrite erakonna ja ametiaja kontrollisin `koalitsioonid.json`-ist.
- **Eelarve muudatusettepanekud:** API-st laadisin muudatusettepanekute loetelud:
  - 306 SE (usaldusküsimusega seotud eelnõu loetelu);
  - 389, 513, 737 ja 1037 SE teise lugemise loetelud (ME21).
  
  Ettepanekute järjekorranumbri, sisu, esitaja ja katteallika kontrollisin loetelu järjekorra põhjal.
- **Eelnõude tekstid:** 957 OE, 928 SE algtekst, 351 SE ja 789 SE seletuskiri.
- **Stenogrammid (10 istungit):** 7.05.2024, 16.04.2024, 29.07.2024, 27.09.2023, 12.11.2025, 28.01.2026, 17.06.2026, 28.10.2026, 11.11.2026 ja 9.12.2026.
- **Veeb:** WebSearch 0 päringut 5 lubatust. WebFetchiga avasin 5 lehte: stat.ee ja ERR 1609233081, 1609566424, 1609993405 ning 1610152021.

## Reeglite rakendamise otsused

1. **Koondeelnõu reegel, REF-026 ja REF-098.**
   - REF-026: võla- ja puudujäägilubaduse puhul on eelarvehääletus lubadusepõhine, mitte koondeelnõu. Sama käsitlus on REF-024 ja E200-050 puhul (faktikontroll 2). 304 SE on usaldusküsimusega seotud, kuid see on ühe teemaga eelnõu (eelarvereeglid) ja Reformierakonna ministri ministeeriumi eelnõu.
   - REF-098: hinnang ei toetu eelarvehääletusele. Kui tegevustoetuse külmutamise (valitsuse otsus) tõendina kõrvale jätta, annab siduva jõuta avalduse 894 AE poolthääl, milles puudub 1,5% siht, ikkagi OSALISELT KOOSKÕLAS. Sama hinnang on KESK-053 puhul. Hinnang on kinnitatud.
2. **Massiliste muudatusettepanekute reegel, ISA-039 ja ISA-054.** 306 SE loetelus on u 700 EKRE liikmete ettepanekut. Neis on palju peaaegu identseid variante elanikkonnakaitse ja piirihalduse kohta (nt +26, +27, +28, +29, +30 mln eurot). Isamaa esitas aga ühe tervikliku alternatiiveelarve: u 10 ettepanekut koos katteallikatega, sh +20 mln eurot elanikkonnakaitsele ja +20 mln eurot piirihaldusele (idapiir). Ettepanekute üle ei hääletatud, sest eelnõu oli seotud usaldusküsimusega. **Otsus:** Isamaa ettepanekud ei ole takistamise eesmärgil esitatud massettepanekud, seega jääb kehtima reegel „sätte kohta esitatud fraktsiooni ettepanek loeb“ ja KOOSKÕLAS PEAMINE ALGATAJA on õige. Massiliste ettepanekute reeglit on EKRE-069 puhul rakendatud õigesti (OSALISELT KOOSKÕLAS).
3. **E200 vastuhääled opositsiooni eelarveettepanekutele.** Hinnang sõltub kahest asjast: kas ettepanek oleks lubadust otse täitnud ja kas erakonnal on muid tegusid. Sama põhimõte kehtib 2. faktikontrollis kinnitatud E200-078 (VASTUOLUS) ja SDE-022 (OSALISELT KOOSKÕLAS) puhul.
   - **Osaliselt täitvad ettepanekud** annavad OSALISELT KOOSKÕLAS:
     - E200-166: 1 mln eurot puuduvatele bussiliinidele, lubadus on neli väljumist päevas igast asulast;
     - E200-098: +40 mln eurot, lubadus on kümnekordne maht;
     - E200-113: siduva jõuta otsuse eelnõu järgmise perioodi kohta.
   - **Otse täitvad ettepanekud:** E200-109. Ettepanekud oleksid rahastanud just lubatud raudtee ehituse jätkamist. Tagasilükkamise põhjus oli raha ja katteallika puudumine. See on koalitsioonikompromiss, mitte lubadusega mitteseotud põhjus. Eesti 200 lubadusega samasuunalist tegu ei leitud, seega VASTUOLUS.
   - **Võrdlus Reformierakonna ja SDE-ga:** mõlemad hääletasid samade ettepanekute vastu, kuid nende vastavad kirjed (REF-119, REF-138, SDE-013) on OSALISELT KOOSKÕLAS. Erinevuse põhjus on mõlemal erakonnal dokumenteeritud vastassuunaline tegu:
     - Reformierakond: taristuministri renoveerimiskava ja toetuse jätkamine;
     - SDE: 2026. a ettepaneku nr 35 poolthääl ja taristuministri avalik toetus raudteele.
   - **Järeldus:** E200 hääli on hinnatud sama reegli järgi nagu Reformierakonna ja SDE omi.
4. **SDE-117 (KOOSKÕLAS, roll VASTANE).** BRIEF3 reegli järgi annab vastuseis eelnõule, mis on lubadusega vastuolus, tulemuse KOOSKÕLAS ja rolli VASTANE.
   - 785 SE tagasilükkamise hääletusel oli SDE poolt (6 poolt, 2 ei hääletanud, 1 puudus) ja teise lugemise katkestamise hääletusel samuti poolt (6 poolt).
   - Stenogrammi (28.01.2026) järgi oli põhjus lubaduse sisu: T. Kiik kritiseeris 80% palgakriteeriumi ja ametiühingute kaasamata jätmist. L. Läänemets ütles fraktsiooni nimel, et SDE toetab suuremat lisandväärtust loova tööjõu sissetoomist.
   - Lõpphääletusel SDE ei osalenud. Seda ei käsitleta toetusena.
   - Hinnang on sidus teiste erakondade kirjetega ISA-087, KESK-046 ja EKRE-044 (kõik KOOSKÕLAS ja VASTANE sama eelnõu vastuseisu põhjal). Hinnang on kinnitatud.

## (a) Kirjete kaupa

| ID | Tulemus | Põhjendus |
|---|---|---|
| REF-020 | kinnitatud | ERR 25.01.2024: Võrklaev pakkus osalist börsileviimist; ERR 3.01.2025: Ligi ütles, et tükeldamine ei ole päevakorras, ja ta eirab leppe seda punkti. Lepe nägi eraldamise ette. Tõend on kahesuunaline. |
| REF-026 | parandatud (tekst) | 304 SE (usaldusküsimus, REF 36 poolt), 737 SE ja 1037 SE (36 poolt) vastavad API-le. Hinnang jääb. Põhjenduses olnud võlaprotsendid 19,1/24,0 ühtlustati viidatud stat.ee allikaga: 19,2/24,1. |
| REF-036 | kinnitatud | 655 SE (JDM-25-0243, Eesti 200 ministeerium): REF 35 poolt. TOETAJA on õige. Eelnõu katab vaid osa lubadusest, kuid vastassuunalist tegu ei ole. |
| REF-065 | kinnitatud | Sutt (REF) juhtis Kliimaministeeriumi 25.03.2025–15.09.2026. Arengukava ajahorisont on 2035 ja see ei sea raiemahtu, mis on osaline vastuolu. |
| REF-083 | parandatud (tekst) | 789 SE: KAM-25-1346, kaitseminister Pevkur (REF), REF 33 poolt. Seletuskiri nimetab liitlaste vastuvõtmist. Eemaldati lause „erakonna eraldi panust ei hinnatud“, mis oli 8. vooru lisandusega vastuolus. |
| REF-091 | kinnitatud | 351 SE: KLIM-23-0942, minister Michal (REF). Seletuskirja järgi kaetakse LNG haalamiskai halduskulud gaasi varumaksest. REF 34 poolt. |
| REF-093 | kinnitatud, märkus | ERR 11.04.2026: Leis kaitses CRIST-i laeva valikuid (jääklass, hind). Laev on akutoitel ja diisel on varuks. Märkus: artikkel ei ütle, kas laev asendab vana laeva või on viies laev (vt REF-130). |
| REF-098 | kinnitatud | 894 AE: REF 30 poolt, 4 ei hääletanud, 2 puudus. Avaldus ei sisalda 1,5% sihti. Sidus KESK-053-ga, koondeelnõu reeglit ei rikuta (vt ülal). |
| REF-117 | kinnitatud | 928 SE (KLIM-24-0805, Sutt) algtekst kohustab omavalitsust koostama energia- ja kliimakava. Tagasilükkamise hääletusel oli REF 33 vastu. 3. faktikontrolli märkus on säilinud. |
| REF-118 | **parandatud (hinnang)** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. 430 SE toetab lubadust, kuid erakonna ministri 1108 SE seab tähtajaks 2030 (lubatud oli kolm aastat) ja toidutööstusele 10% sihi. Erakonna enda algatus on lubadusest nõrgem, käsitlus on sama mis REF-065 puhul. |
| REF-119 | kinnitatud | ERR 29.05 ja 30.09.2026 (Leis): renoveerimiskava koostati, kuid rahastus ja toetusmäär on väiksemad. |
| REF-138 | parandatud (tekst) | Hinnang on kinnitatud (ERR 30.09.2026 kontrollitud). Eemaldati lause „erakonna ministri rolli otsuses ei tuvastatud“, mis oli lisandusega vastuolus. |
| E200-109 | **parandatud (hinnang ja fakt)** | OSALISELT KOOSKÕLAS → VASTUOLUS (vt otsus 3). Ettepanekud nr 4 (EKRE fraktsioon, 115 mln eurot), nr 23 (KESK fraktsioon, 34 mln eurot), nr 24 (J. Karilaid, 40 mln eurot) ja nr 35 (J. Karilaid, 15 mln eurot) ning nende hääletused vastavad loetelule ja API-le. Fakt parandati: ettepanekute nr 4 ja 24 katteallikas ei olnud valitsuse reserv. |
| E200-113 | parandatud (fakt) | 957 OE tekst sisaldab sihti: vähemalt 75% ühtekuuluvusinvesteeringutest suunatakse Tallinna ja Tartu linnapiirkondadest välja. Väide „konkreetset jaotusmäära ei olnud“ oli vale. OSALISELT KOOSKÕLAS jääb (siduva jõuta, järgmine periood, Võrklaeva põhjendused stenogrammis). |
| E200-166 | kinnitatud | 737 SE ettepanek nr 24 (SDE liikmed, 1 mln eurot, katteallikas valitsuse reserv): E200 13 vastu. Põhjendusena räägiti reservi seitsmekordsest ületaotlemisest (stenogramm 12.11.2025). Vastuolu on osaline. |
| E200-098 | kinnitatud | 1037 SE ettepanek nr 30 (KESK fraktsioon, 40 mln eurot, katteallikaks vastu võtmata astmeline tulumaks): E200 12 vastu. Vastuolu on osaline. |
| ISA-021 | kinnitatud | 740 SE: 4 poolt, 3 ei hääletanud, 1 puudus. 17.06.2026 ütles T. Lukas: „Isamaa fraktsioon toetab selle seaduseelnõu vastuvõtmist“. |
| ISA-046 | kinnitatud | 789 SE: Isamaa 6 poolt, 2 puudus; usaldusküsimusega seotud ei olnud. Sidus REF-083-ga. |
| ISA-072 | kinnitatud | Stenogramm 16.04.2024: Maastik rääkis fraktsiooni nimel, et Isamaa ettepanek oli universaalteenust mitte lõpetada, ja tegi ettepaneku lõpetamist mitte toetada. |
| ISA-122 | parandatud (tekst) | Hinnang on kinnitatud. 29.07.2024: katkestamise hääletusel Isamaa 6 poolt; Seeder põhjendas vastuseisu ümberjagamisega omavalitsuste vahel ja toetas riigi tuludest tulubaasi suurendamist. Eemaldati väide, et Isamaa seisukohta ei tuvastatud. |
| ISA-039 | kinnitatud | 306 SE Isamaa ettepanek +20 mln eurot elanikkonnakaitsele (varjumine, evakuatsioon, kriisivarud) on loetelust kontrollitud. Ettepanekud ei olnud massettepanekud (vt otsus 2). |
| ISA-054 | kinnitatud | 306 SE Isamaa ettepanek +20 mln eurot piirihaldusele (idapiir, PPA lisataotlus) on loetelust kontrollitud. |
| ISA-012 | kinnitatud | 1022 SE: 2 vastu, 5 ei hääletanud, 1 puudus. Danilson-Järg käsitles ainult vanemahüvitise sätet. TÕENDAMATA jääb. |
| ISA-052 | kinnitatud | 932 SE: 4 vastu, 4 puudus. Seeder (28.10.2026) nimetas eraldi eelnõu 1059 SE (topeltkodakondsus) kahetsusväärseks. TÕENDAMATA jääb, sest hääletust ei ole. |
| ISA-033 | kinnitatud | 966 OE: Isamaa 4 poolt, 3 ei hääletanud, 1 puudus, seega jagunenud. TÕENDAMATA jääb. |
| SDE-117 | kinnitatud | Vt otsus 4. |
| SDE-066 | kinnitatud | 142 SE tagasilükkamine 27.09.2023: SDE 8 poolt. Eelnõu oleks andnud +50 eurot aastas, mis ei ulatu 1200 euroni, seega vastuolu on osaline. |
| SDE-067 | kinnitatud | Sama hääletus. Vastuolu puudutab ajastust, sest 400 eurot saavutati 1.04.2026. |
| SDE-104 | kinnitatud | 548 SE: SIM-24-0222, algatatud 2.12.2024, minister Läänemets (SDE) kuni 11.03.2025. Lõpphääletusel 9 ei hääletanud. |
| SDE-119 | kinnitatud | 511 SE: tagasilükkamise vastu ja lõpphääletusel poolt. 525 SE (Isamaa): tagasilükkamise poolt (5 poolt). Tõend on kahesuunaline. |

## (b) Erakondadevahelised lahknevused

Ükski 8. vooru kirje ei ole sama otsuse põhjal teistest lahknev pärast E200-109 ja REF-118 parandust. Allpool on lahknevused või lüngad kirjetes, mida 8. voor ei muutnud. Neid ma ei parandanud, sest brief lubab parandada ainult 8. vooru kirjeid. Toimetajal tuleks need üle vaadata.

| Kirje | Lahknevus | Soovitus |
|---|---|---|
| ISA-082 (TÕENDAMATA) | Isamaa hääletas Rohuküla raudtee ettepanekute poolt: 513 SE nr 23 ja 24 (8 poolt), 1037 SE nr 35 (7 poolt); 389 SE nr 4 puhul oli jagunenud. KESK-075 on samade ettepanekute põhjal KOOSKÕLAS. | KOOSKÕLAS, roll TOETAJA. |
| SDE-013 (OSALISELT, PASSIIVNE OSALEJA) | Kirjes puuduvad SDE vastuhääled 2024. a ettepanekutele nr 4, 23 ja 24 ning poolthääl 2026. a ettepanekule nr 35. Hinnang on E200-109 parandusega sidus. | Lisada hääletused tõenditesse. Roll on PASSIIVNE OSALEJA, kuigi E200-l on samade häälte põhjal roll VASTANE; roll tuleks ühtlustada. |
| SDE-014 (TÕENDAMATA) | SDE liikmed esitasid 737 SE ettepaneku nr 24 (bussiliinid maakonna- ja tõmbekeskuste vahel) ja fraktsioon hääletas poolt (6 poolt). | OSALISELT KOOSKÕLAS või KOOSKÕLAS, roll KAASALGATAJA. |
| SDE-031 (TÕENDAMATA) | SDE hääletas 1037 SE ettepaneku nr 30 (renoveerimine +40 mln eurot) poolt (9 poolt). | TOETAJA; ettepanek on lubadusest väiksem samm. |
| SDE-K05 (kampaania, TÕENDAMATA) | Sama sisu nagu SDE-066 ja SDE-067, mis on 142 SE põhjal OSALISELT KOOSKÕLAS, roll VASTANE. | Ühtlustada. |
| REF-054 (OSALISELT) | Reformierakond hääletas samuti 142 SE tagasilükkamise poolt (27 poolt); see kirjes puudub. Hinnang on sidus. | Lisada tõend. |
| REF-130 (TÕENDAMATA) | REF-093 parvlaevahange võib olla just viienda parvlaeva hange. | Kontrollida. |
| E200-126 (TÕENDAMATA) | E200 hääletas 789 SE poolt (13 poolt). REF-083 ja ISA-046 on selle põhjal KOOSKÕLAS, kuid alalise brigaadi lubadusega on seos kaudsem. | Kaaluda. |

Kontrollitud ja sidusad:
- 785 SE: SDE-117, ISA-087, KESK-046, EKRE-044.
- 894 AE: REF-098, KESK-053. ISA-024 jääb TÕENDAMATA, sest Isamaa ei osalenud hääletusel.
- 789 SE: REF-083, ISA-046. KESK-105 jääb TÕENDAMATA, sest KESK ei osalenud hääletusel (3 poolt, 4 puudus).
- Võla- ja eelarvelubadused: REF-024, REF-026, E200-050.
- Renoveerimine: REF-119, REF-138 ja E200-098 on kõik OSALISELT.
- 655 SE: REF-036. ISA-084 jääb TÕENDAMATA, sest Isamaa ei osalenud hääletusel.

## (c) Paranduste osakaal ja usaldusväärsus

| | Kirjeid | Osakaal |
|---|---|---|
| Kontrollitud | 30 | 100% |
| Parandatud kokku | 7 | 23% |
| sh hinnang muutus (E200-109, REF-118) | 2 | 7% |
| sh fakt parandatud, hinnang jäi (E200-113) | 1 | 3% |
| sh ainult tekst (REF-026, REF-083, REF-138, ISA-122) | 4 | 13% |
| Kinnitatud | 23 | 77% |

**Usaldusväärsus**

- **Faktiline alus on tugev.**
  - Kõigi 34 viidatud hääletuse fraktsioonide jaotus vastas API üksikhäältele.
  - Kõik eelarve muudatusettepanekute numbrid, sisu ja esitajad vastasid loeteludele.
  - Kõik ministeeriumide omistused vastasid EIS-toimikukoodidele ja ministrite ametiaegadele.
  - Stenogrammide tsitaadid leidsid kinnitust.
  - Väljamõeldud URL-e ega arve ei leitud.
  - Faktivigu oli kaks: E200-113 (957 OE sisaldas arvulist sihti) ja E200-109 (katteallikas ei olnud kõigil ettepanekutel reserv).
- **Hinnangute nõrk koht on piiripealsed juhtumid.**
  - E200-109 puhul rakendati „põhjendusega hääletus annab OSALISELT“ reeglit sõnasõnaliselt. Varasem pretsedent (E200-078) aga eristab lubadusega mitteseotud põhjust koalitsiooni rahastusotsusest.
  - REF-118 hindas erakonna enda nõrgemat algatust rangemalt kui REF-065.
- **Rakendamata jäetud ja tekstivead.**
  - Koondeelnõu ja massiliste ettepanekute reegleid on 8. voorus rakendatud õigesti. Usaldusküsimuse märge on olemas.
  - Lisatud tekstiga vastuolus olevad vanad laused tuleks edaspidi lisamisel eemaldada.
- **Kokkuvõttes** sobivad 8. vooru rühma B kirjed pärast `Zzzz_fk4_B` patši rakendamist avaldamiseks. Toimetaja otsus: kui E200-109 puhul eelistatakse briefi sõnastust 2. faktikontrolli pretsedendile, tuleb see patš tagasi võtta. Sel juhul tuleks ühtlasi üle vaadata ka E200-078.
