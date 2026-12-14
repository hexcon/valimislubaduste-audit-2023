# Sõltumatu faktikontroll 3, rühm A: Reformierakond ja EKRE (6. vooru kirjed)

Kontrolli kuupäev on 14.12.2026. Kontrollija ei koostanud ühtegi kontrollitavat kirjet.

**Mida kontrolliti:**
- Reformierakonna 6. vooru kirjed REF-081…REF-139 (59 kirjet, `patch/Z_katvus_REF.json`).
- EKRE 6. vooru kirjed EKRE-117…EKRE-130 (14 kirjet, `patch/Z_katvus_EKRE.json`).
- Lisaülesanded REF-058 ja REF-051.

**Väljund:**
- `patch/Zy_faktikontroll3_A.json`: 14 patši, JSON on valideeritud. Väljad kuuluvad `apply_patches.py` ALLOWED-hulka ning staatuse, järjepidevuse ja rolli väärtused on lubatud nimekirjast.
- Patšide järjekord: fail järjestub pärast `Z_katvus_*.json` faile, nii et uued kirjed on patšimise ajaks juba lisatud, ja enne faili `Zz_toimetaja2.json`. Selle failiga ega rühmade B ja C failidega ID-de kattuvust ei ole.
- `apply_patches.py` ja edasisi skripte ma ei käivitanud.

**Kasutatud tööriistad ja meetod:**
- **Eelnõud ja hääletused.** Kõik viidatud eelnõud ja hääletused kontrollisin programmiga `rk_eelnoud.json`-i ja `rk_loppaaletused.json`-i vastu: number, staadium, kuupäevad, häälte arv ja fraktsiooni jaotus.
- **Riigikogu API (u 25 päringut):**
  - eelnõukirjed ja EIS-i toimikute tähised, millest selgub eelnõu ette valmistanud ministeerium;
  - 293 SE hääletus;
  - 889 SE vastuvõetud tekst;
  - 17 SE ja 662 SE sissejuhatused.
- **Riigi Teataja:** LEADER-määrus RT I, 16.01.2026, 3.
- **WebFetch:** avasin kõik 56 ERR-i viidet ja kõik muud viidatud lehed. Kaks jäid avamata: Tervisekassa leht, mille avamiseks luba ei saadud, ja TAI andmetabel.
- **Programmide tekstid:**
  - Reformierakonna programmi PDF lugesin 7 sihitud päringuga (lk 6–75).
  - EKRE programmi ekre.ee lehte ei saanud avada (kliendiviga; Wayback on blokeeritud). EKRE kirjeid võrdlesin kontrollnimekirjaga `data/_EKRE_programm_punktid.md`.
- **WebSearch:** 16 päringut 25 lubatust.

Rakendasin faktikontroll 2 reegleid. Valitsuse eelnõu loeb erakonna enda algatuseks (PEAMINE ALGATAJA) ainult siis, kui eelnõu ette valmistanud ministeeriumi juhtis algatamise ajal selle erakonna minister. Ministeeriumi tuvastasin EIS-i toimiku tähisest (MKM, KLIM, SOM, HTM, REM, JDM, SIM, RK) ja ministri `koalitsioonid.json`-ist.

## (a) Tulemus kirjete kaupa

Programmi teksti vastavus: kõigi 59 REF-kirje sõnastus vastab programmile, välja arvatud REF-088 ja REF-117 (parandatud) ning lisaülesanne REF-058. Kõik 14 EKRE kirjet vastavad kontrollnimekirjale. Väljamõeldud eelnõunumbreid, kuupäevi, summasid ega tsitaate ei leidnud. Kõik viidatud hääletuste arvud ja fraktsioonide jaotused klappisid API-ga.

### Reformierakond

| ID | Tulemus | Märkus |
|---|---|---|
| REF-081 | kinnitatud | 963 SE (17.06.2026, I lugemine). Algatajate seas on Reformierakonna fraktsiooni liige. Programmi lk 7 sõnastus vastab. |
| REF-082 | kinnitatud | 668 SE: 64:14, Reformierakond 35 poolt, RT 30.06.2026. Märkus rolli kohta tabeli all. |
| REF-083 | kinnitatud | ERR 18.07.2026 (Briti üksus u 300 inimese võrra suurem) ja 5.07.2026 (USA-st alla 100) vastavad. |
| REF-084 | **parandatud** | KONTROLLIMATU → TÄIDETUD. 359 SE (Kliimaministeerium, minister Michal) sätestas taastuvenergia projektide ülekaaluka avaliku huvi, RT 10.10.2024. Roll → PEAMINE ALGATAJA, järjepidevus → KOOSKÕLAS. |
| REF-085 | kinnitatud, märkusega | ERR 20.02.2025 ja 12.08.2025 vastavad. OSALISELT KOOSKÕLAS on piiripealne, vt ühtluskontroll. |
| REF-086 | lahtine | Vesiniku teekaart valmis Keskkonnaministeeriumis juba 2023. a veebruaris (ERR 27.02.2023). Valitsuse kinnitust ei leidnud, KONTROLLIMATU jääb. |
| REF-087 | **parandatud** | Roll TOETAJA → PEAMINE ALGATAJA. 906 SE toimik on MKM/26-0394; ministeeriumi juhtis Keldo (Reformierakond). |
| REF-088 | **parandatud** | Kokkuvõte: programm lubab ettevõtjaid 2% tasemele *innustada*, mitte tagada kulude tõusu. Hinnang jäi samaks. |
| REF-089 | **parandatud** | Roll TOETAJA → PEAMINE ALGATAJA. 602 UA toimik on MKM/24-0575 (minister Keldo). Hääletusandmed klapivad. |
| REF-090 | kinnitatud | ERR 30.01.2023: 10 rongi, 90,7 mln eurot, moderniseerimisfond. ERR 3.11.2026: Tallinna–Tartu liinil sõidavad rongid alates 1.02. |
| REF-091 | kinnitatud | ERR 28.10.2022 ja 30.11.2022: kai ja torustik valmisid enne valimisi. |
| REF-092 | kinnitatud | 1110 SE (JDM-i eelnõu, I lugemine). |
| REF-093 | kinnitatud | ERR 11.04.2026 (CRIST, 50 mln, akud ja diisel, valmib 2028) ja 9.04.2024 vastavad. |
| REF-094 | kinnitatud | Transpordiameti teehoiukava 2026–2029 (1028 mln eurot), ERR 13.10.2025 ja 10.05.2023. Märkus: roll TOETAJA ei tugine hääletusele. |
| REF-095 | lahtine | 260 SE andmed on õiged. Laiemat muudatust ei leidnud, KONTROLLIMATU jääb. |
| REF-096 | kinnitatud | 767 SE: 77:0. HTM-i eelnõu (Eesti 200), seega TOETAJA on õige. |
| REF-097 | kinnitatud | ERR 12.03.2026. Programmi lk 31 tekst („ei takistaks lõpetamist“) vastab. |
| REF-098 | lahtine | ERR 21.11.2025 vastab. Osakaalu SKP-st ei leidnud. |
| REF-099 | lahtine | 830 SE andmed on õiged (71:5). |
| REF-100 | lahtine | Allikat ei leitud. |
| REF-101 | lahtine | Allikat ei leitud. |
| REF-102 | kinnitatud | 338 SE: 54:1, RT 5.04.2024. Programmi sõnastus vastab. |
| REF-103 | **parandatud** | Roll ROLLI EI SAA TÕENDADA → PEAMINE ALGATAJA. Järjepidevuse hinnang tugineb Reformierakonna ministri juhitud Kultuuriministeeriumi kärpele, sama käsitlus mis REF-051 puhul. ERR 18.12.2024 vastab. |
| REF-104 | **parandatud** | Roll KAASALGATAJA → PEAMINE ALGATAJA, sest raha eraldas Reformierakonna minister Purga ise. ERR 24.04.2026 vastab. |
| REF-105 | lahtine | Allikat ei leitud. |
| REF-106 | lahtine | 950 SE andmed on õiged. Ameti rolli muutust ei tuvastatud. |
| REF-107 | kinnitatud | 458 SE: 63:0, RT 19.11.2024. |
| REF-108 | kinnitatud | 922 SE toimik on SOM-25-1140, ministeeriumi juhtis Joller (Reformierakond). PEAMINE ALGATAJA on õige. |
| REF-109 | **parandatud** | Leidsin 293 SE vastuvõtmise hääletuse 22.11.2023 (API, 58:31:12, Reformierakond 36 poolt). Roll → TOETAJA, järjepidevus → KOOSKÕLAS. |
| REF-110 | kinnitatud | 1036 SE toimik on SOM-26-0718, eelnõu on III lugemisel. |
| REF-111 | lahtine | ERR 6.02.2024 ja 17.08.2026 vastavad. Koolitustellimuse arve ei leidnud. |
| REF-112 | lahtine | Portaali olemasolu ei õnnestunud kinnitada. |
| REF-113 | lahtine | Allikat ei leitud. |
| REF-114 | **parandatud** | KONTROLLIMATU → ELLUVIIMISEL. Allikas: vähitõrje tegevuskava vahehindamise lõpparuanne (sm.ee, 2026). |
| REF-115 | **parandatud** | Roll TOETAJA → PEAMINE ALGATAJA. 779 SE toimik on MKM/25-1046 (minister Keldo). |
| REF-116 | kinnitatud | 657 SE toimik on KLIM-24-1102 (minister Sutt), hääletus 53:27. PEAMINE ALGATAJA on õige. |
| REF-117 | **parandatud** | Kokkuvõte: programmi lk 54 järgi omavalitsused *saavad* kavasid koostada, kohustust ei ole. Staatus TÄHTAEG POLE SAABUNUD → KONTROLLIMATU („Kontrollimata:“). |
| REF-118 | lahtine | Euroopa Komisjoni andmed aastate 2020–2022 kohta vastavad. Hilisemaid Eesti andmeid ei leidnud. |
| REF-119 | kinnitatud | ERR 29.05.2026 ja 30.09.2026 vastavad. |
| REF-120 | lahtine | Inventuuri lõpetamist ei leidnud. |
| REF-121 | lahtine | Turbapoliitika dokumenti ei leidnud. |
| REF-122 | lahtine | Väljaostu mahtu ja tingimusi ei leidnud. |
| REF-123 | lahtine | Rohelise eelarvestamise põhimõtteid ei leidnud. |
| REF-124 | kinnitatud | Joonised vastavad (1,25 mln eurot, 4,90 € ja 2,20 €). Allika kohta vt (d). |
| REF-125 | kinnitatud | 748 SE (REM-i eelnõu, minister Eesti 200-st), TOETAJA on õige. |
| REF-126 | lahtine | Kümne miljoni euro eraldist ei leidnud. |
| REF-127 | **parandatud** | Toendusmaterjali viga: ERR 2.07.2026 järgi käib 2029–2030 kiiruse tõstmise, mitte ohutussüsteemide vahetuse kohta. Roll KAASALGATAJA → PEAMINE ALGATAJA, sest liinid jättis kavast välja ministri juhitud Kliimaministeerium. |
| REF-128 | kinnitatud | ERR 7.02.2024 ja 937 SE (69:0) vastavad. |
| REF-129 | **parandatud** | Lisasin varjendikohustuse kehtestanud 662 SE (hääletus 66:0, Reformierakond 34 poolt). Roll → PEAMINE ALGATAJA, sest 743 SE on KLIM/25-0100 eelnõu. |
| REF-130 | kinnitatud | ERR 9.04.2024 ja 11.04.2026 vastavad. |
| REF-131 | kinnitatud | ERR 2.04.2024 ja 13.11.2025 vastavad. |
| REF-132 | kinnitatud | ERR 5.12.2023 vastab. Laiendamise kohta allikas midagi ei ütle (usaldusväärsus madal, on õigesti märgitud). |
| REF-133 | kinnitatud | ERR 10.05.2023 ja 13.10.2025 vastavad. Märkus: roll TOETAJA ei tugine hääletusele. |
| REF-134 | kinnitatud | 741 SE (REM), 57:1. |
| REF-135 | kinnitatud | 391 SE: 70:0, RT 28.05.2024. |
| REF-136 | kinnitatud | 668 SE vastab. Vt märkus REF-082 kohta. |
| REF-137 | kinnitatud, märkusega | Riigikogu ülevaade 346 SE kohta käsitleb XII koosseisu (jõustumine 2013–2014) ega puuduta hindamisperioodi. Kokkuvõte („laiendatakse“) on programmi sõnastusest („arendame edasi“) veidi tugevam, kuid mitte eksitav. |
| REF-138 | kinnitatud | ERR 30.09.2026 ja 29.05.2026 vastavad. |
| REF-139 | **parandatud** | KONTROLLIMATU → ELLUVIIMISEL. Allikas: LEADER-i rakendusmäärus nr 29 (RT I, 16.01.2026, 3) ja PRIA seletuskiri. |

**Märkus REF-082 ja REF-136 kohta:** 668 SE toimik RK/21-0915 on Riigikantselei oma, mida juhib peaminister (Reformierakond). Reegli mõtte järgi võiks rolli lugeda PEAMINE ALGATAJA-ks. Riigikantselei ei ole aga ministeerium, seega pole viga kindel ja ma rolli ei muutnud. See on tõlgendusküsimus toimetajale.

### EKRE

| ID | Tulemus | Märkus |
|---|---|---|
| EKRE-117 | kinnitatud | 787 SE (KLIM; EKRE 4 vastu, 6 ei hääletanud), 568 SE (EKRE fraktsioon, tagasi lükatud) ja ERR 2.02.2026 (69,6 mln eurot) vastavad. |
| EKRE-118 | kinnitatud | ERR 12.02.2024, 27.09.2023 ja 4.04.2026 vastavad. |
| EKRE-119 | kinnitatud | ERR 5.08.2020 ning 650 OE ja 806 OE vastavad. |
| EKRE-120 | kinnitatud | ERR 12.12.2025 ja 12.01.2026 vastavad. Sõiduaeg on artiklites 3 h 41 min kuni 3 h 47 min, mis ei vaja parandust. |
| EKRE-121 | kinnitatud, üks allikas avamata | ERR 23.03.2025 kinnitab tõusu 40 eurolt 60 eurole. Tervisekassa lehte ei saanud avada (luba ei saadud), seega jäi kasutamata hüvitise mitteülekandumine minu poolt kontrollimata. |
| EKRE-122 | lahtine | ERR 8.06.2023 (3282) ja 26.05.2026 (−259) vastavad. TAI tabel ei avanenud, KONTROLLIMATU jääb. 459 SE vastab. |
| EKRE-123 | kinnitatud | 889 SE vastuvõetud teksti § 27 järgi kehtestab valitsus terviseseisundit kinnitava tõendi nõuded riigipiiril (tõendil on läbipõdemine, test, immuniseerimine või vastunäidustus). 76 SE vastab. |
| EKRE-124 | kinnitatud | ERR 19.05.2025 ja 5.08.2026 ühendstaapi ei maini. 275 OE vastab. |
| EKRE-125 | lahtine | Põhimäärus (kaitseväe juhataja 25.01.2024, muudetud 27.11.2024) ei maini elektroonilist võitlust, mis vastab kirjele. |
| EKRE-126 | lahtine | 668 SE ja 789 SE andmed on õiged. |
| EKRE-127 | kinnitatud | Kaitseministeeriumi 2026. a ülevaade: FPV-droonid ja ründedroonid on olemas, mehitamata maismaasõidukeid ei mainita. |
| EKRE-128 | lahtine | Kaitseministeeriumi ülevaade vastab. Eesmärgid on salastatud. |
| EKRE-129 | kinnitatud | ERR 30.06.2026 ja mil.lv vastavad. Staabi asukohta kumbki ei nimeta. |
| EKRE-130 | kinnitatud | ERR 14.01.2025, SHAPE 14.01.2025 ja Kaitseministeeriumi ülevaade vastavad. |

### Ühtluskontroll teiste kirjetega (ülesanne 2)

| Otsus | Erakonnad ja hinnangud |
|---|---|
| 359 SE (ülekaalukas avalik huvi) | REF-084 nüüd TÄIDETUD. Seotud lubadused ISA-078 ja SDE-139 on samuti TÄIDETUD, seega sidus. |
| 906 SE | REF-087 nüüd PEAMINE ALGATAJA. **Märkus:** vana kirje REF-015 (sama seadus) on KAASALGATAJA; soovitan toimetajal ühtlustada (ei kuulu minu 6. vooru valimisse). E200-094 ja E200-162 on TOETAJA, mis on õige. |
| 668 SE | REF-082, REF-129 ja REF-136 on TOETAJA, E200-032, E200-129 ja E200-169 TOETAJA, ISA-055 VASTANE ning EKRE-126 KONTROLLIMATU (EKRE ei osalenud). Sidus. |
| 662 SE | REF-129 sai hääletuse. **Märkus:** E200-031 ja SDE-099 on mõlemad sama eelnõu kohta PEAMINE ALGATAJA. Toimik SIM-24-1098 avati SDE ministri ajal, eelnõu algatati 2.06.2025 Eesti 200 ministri ajal. Soovitan toimetajal hinnata. |
| 767 SE | REF-096 on TOETAJA ning E200-123 ja E200-124 PEAMINE ALGATAJA (HTM). Sidus. |
| 602 UA | REF-089 on PEAMINE ALGATAJA ja ISA-086 TÄIDETUD (teine lubadus, Isamaa ei osalenud). Sidus. |
| Rohuküla raudtee | EKRE-118, KESK-075, SDE-013, E200-109 ja ISA-082 on kõik TÄHTAEG POLE SAABUNUD. Sidus. |
| Taastuvenergia tasu | EKRE-117 ja SDE-080 on mõlemad TÄHTAEG POLE SAABUNUD. Sidus. |
| Tartu–Riia rong | EKRE-120 ja SDE-130 on mõlemad OSALISELT TÄIDETUD. Sidus. |
| Hambaravihüvitis | EKRE-121, EKRE-031, KESK-031, KESK-032 ja SDE-059 on kõik TÄHTAEG POLE SAABUNUD. Sidus. |
| 963 SE | REF-081 on KAASALGATAJA (algatajate seas on Reformierakonna fraktsiooni liige), EKRE-059 ei omista eelnõu EKRE-le. Sidus. |
| Meretuul | REF-085 (TÄITMATA, OSALISELT KOOSKÕLAS) ja REF-014 (TÄITMATA, VASTUOLUS). Mõlemas loobusid Reformierakonna ministrid ametlikult. Erinevus on põhjendatav, mistõttu ma hinnangut ei muutnud: REF-085 lubadus oli tingimuslik (tarbija maksab ainult erakordselt madala hinna korral) ja ERR 20.02.2025 järgi põhines loobumine riigiabiloa aegumisel ning ministeeriumi arvutustel kasu kohta. |

## (b) Lahendatud KONTROLLIMATU kirjed

| ID | Uus hinnang | Esmaallikas |
|---|---|---|
| REF-084 | TÄIDETUD, PEAMINE ALGATAJA, KOOSKÕLAS | 359 SE (Riigikogu ja API), lõpphääletus 25.09.2024, RT 10.10.2024 |
| REF-114 | ELLUVIIMISEL | Eesti vähitõrje tegevuskava 2021–2030 vahehindamise lõpparuanne (Causalis ja Praxis, sm.ee, 2026) |
| REF-139 | ELLUVIIMISEL | Regionaalministri määrus nr 29, 30.05.2023 (RT I, 16.01.2026, 3) ja Regionaal- ja Põllumajandusministeeriumi seletuskiri (pria.ee). Summat 59 mln eurot ja Kodukandi toetust ei kontrollinud. |

Uus KONTROLLIMATU kirje: REF-117, sest senine hinnang tugines lubaduse valele lugemisele.

Pärast parandusi on „Kontrollimata:“ kirjeid:
- REF-is 18: algsest 20-st lahendati 3 ja lisandus REF-117;
- EKRE-l 4: EKRE-122, EKRE-125, EKRE-126 ja EKRE-128.

Kõigi ülejäänud kirjete kohta proovisin leida esmaallika; tulemus on märgitud tabelis (a).

## (c) Lisaülesanded

**REF-058: parandatud.** Programmi lk 43–44 (alaosa „Lastesõbralik elukeskkond“) ei luba muuta lasterikka pere toetuse määra. Programm:
- lubab toetada peresid vajaduspõhiselt ja väärtustada iga last sõltumata laste arvust;
- peab põhjendamatuks maksta lasterikka pere toetust saavate perede lastele suuremaid summasid. Lasterikka pere toetust nimetab programm ise heldeks.

Kirje kokkuvõte „toetuse suurust muudetakse, sest määr ei olnud põhjendatud“ moonutas seda.

Parandused:
- kokkuvõte ja originaalsõnastuse viide;
- staatus TÄIDETUD → OSALISELT TÄIDETUD. 17 SE vähendas lasterikka pere toetust, kuid kolmanda ja järgmise lapse kõrgem lapsetoetus (100 eurot, esimese ja teise lapse oma 80 eurot) jäi alles (ERR 28.12.2023; 17 SE sissejuhatus API-s);
- lasterikka pere toetuse arvud (650 → 450) eemaldasin mõõdikuväljadelt ja jätsin toendusmaterjali.

Roll PEAMINE ALGATAJA (toimik SOM-23-0398, minister Riisalo) ja järjepidevus KOOSKÕLAS jäid samaks.

**REF-051: asendusallikat ei leidnud. Viide jäi muutmata ja patši ei ole.**

Mida leidsin:
- Peegelsaidi dokumendilehe „Originaal“-link viitab ametlikule registrile `adr.rik.ee/kum/dokument/<id>` (Kultuuriministeeriumi avalik dokumendiregister).
- Registri otsing ei tööta WebFetchiga, sest vorm vajab POST-päringut, ja otsingumootorid ei indekseeri EOK lepingute originaalkirjeid.
- Kolm WebSearch-päringut andsid tulemuseks ainult peegelsaidi.
- 2024. a lepingu peegelkoopia sisu: Kultuuriministeerium ja EOK; allkirjastajad kantsler Alliksaar ja EOK peasekretär Sukles; summa 13 567 519 eurot ning viide käskkirjale nr 267 (22.12.2023). Registrinumber ja kuupäev on koopias täitmata mallimärgised. Summa ühtib kirjega.
- Ka ERR 22.06.2026 artikkel EOK toetuste vaidlusest aastate kogusummasid ei anna.

Soovitus: otsida `adr.rik.ee/kum` registrist pealkirjade „Tegevustoetus 2024_Eesti Olümpiakomitee“ ja „Tegevustoetus 2025- Eesti Olümpiakomitee“ järgi või küsida dokumendid ministeeriumilt. Seni jääb VASTUPIDISELT TEGUTSETUD hinnang tuginema peegelsaidile ja ERR-ile.

## (d) Allikate kvaliteet

| Allikas | Kirje | Hinnang |
|---|---|---|
| adr-docs.karlerss.com | REF-051 | Kolmanda osapoole peegelsait. Asendada ei õnnestunud (vt c). |
| pikk.ee (Põllumajandus-Kaubanduskoja server) | REF-124 | Ettekande autor on ministeeriumi ametnik (agri.ee aadress), seega sisu on esmane, kuid majutaja ei ole. Soovitus: asendada agri.ee või PRIA allikaga. |
| riigikogu.ee/en sitting review (346 SE) | REF-137 | Esmane, kuid käsitleb XII koosseisu (2013) muudatust. Asjakohasus on väike. |
| statistika.tai.ee RK01 | EKRE-122 | Esmane, kuid link avab tabeli valikulehe, mitte väärtuse. |
| tervisekassa.ee | EKRE-121 | Esmane. Mina ei saanud seda avada (luba ei antud). |
| reform.ee programmi PDF | 10 kirjet | Ainuke viide kümnes KONTROLLIMATU kirjes. Lubatud, sest tulemusallikat ei leitud. |

Muud allikad on esmased või usaldusväärsed:
- ERR (56 viidet; kõik avasin ja need toetavad väiteid);
- Riigikogu ja selle API, Riigi Teataja;
- valitsus.ee, Transpordiamet, kaitseministeerium.ee ja mil.ee;
- mil.lv, shape.nato.int ning Euroopa Komisjoni ja Euroopa vesinikuvaatluskeskuse lehed.

## (e) Paranduste osakaal ja usaldusväärsus

Kontrollisin 73 kirjet 6. voorust ja 2 lisaülesannet, kokku 75.

**Parandused 6. vooru kirjetes:** 13 kirjet 73-st (17,8%).
- Reformierakond: 13/59 (22%).
- EKRE: 0/14.

Lisaülesannetest parandasin REF-058; REF-051 jäi lahtiseks. Patše on kokku 14.

**Paranduste liigid:**
- **Sisulised hinnangu muutused, 4 kirjet:**
  - REF-084, REF-114 ja REF-139: KONTROLLIMATU lahendatud;
  - REF-117: kokkuvõte ja staatus.
- **Lubaduse sõnastus, 1 kirje:** REF-088 (kokkuvõte).
- **Faktiviga toendusmaterjalis, 1 kirje:** REF-127 (väärale lõigule omistatud aastad).
- **Rolli või järjepidevuse parandused, 8 kirjet:** REF-087, REF-089, REF-103, REF-104, REF-109, REF-115, REF-127 ja REF-129.
  - Peamine põhjus oli, et Reformierakonna ministrite juhitud MKM-i ja KLIM-i eelnõusid ei loetud erakonna algatuseks, kuigi 6. vooru koostaja oli reegli REF-108, REF-110 ja REF-116 puhul õigesti rakendanud.
  - REF-109 puhul jäi koondandmestikust välja hääletus, mille API kirjeldus on „Hääletus“, mitte „Lõpphääletus“.

**Kokkuvõte tulemuste kaupa (73 kirjet):**
- Kinnitatud: 39 (REF 29, EKRE 10).
- Parandatud: 13 (REF 13).
- Lahtine: 21 (REF 17, EKRE 4).

Lahtised kirjed on KONTROLLIMATU kirjed, mille esmaallikat ka mina ei leidnud. Lisaks on REF-117 nüüd parandatud kujul KONTROLLIMATU.

**Üldhinnang:**
- 6. vooru andmed on faktide tasandil usaldusväärsed: ühtegi väljamõeldud URL-i, eelnõunumbrit, kuupäeva ega summat ei leidnud ja kõik hääletusandmed klappisid API-ga.
- Nõrgemad kohad:
  - rolli määramine (kaheksa kirjet, valdavalt Reformierakonna enda kasuks, kuid alahinnatud suunas);
  - üksikud kokkuvõtted, mis lubaduse sõnastust tugevdasid (REF-088, REF-117 ja varasem REF-058).
- KONTROLLIMATU kirjete hulk (REF-is 18) jääb suureks. See on aus märgistus, mitte viga.
- Vastupidiselt tegutsemise või vastuolu hinnangut 6. vooru kirjetes ei ole. Ühtegi uut ma ei lisanud.
