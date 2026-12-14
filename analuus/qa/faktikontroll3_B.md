# Sõltumatu faktikontroll 3, rühm B: 6. vooru kirjed (Keskerakond, Isamaa)

Kontrolli kuupäev on 14.12.2026. Kontrollija ei koostanud ühtegi kontrollitavat kirjet.

**Mida kontrolliti:**
- Keskerakonna 6. vooru kirjed KESK-101 kuni KESK-155 (55 kirjet, `patch/Z_katvus_KESK.json`).
- Isamaa 6. vooru kirjed ISA-132 kuni ISA-140 (9 kirjet, `patch/Z_katvus_ISA.json`).
- Lisaküsimus KESK-095 (peegelsaidi viited).
- Kokku 65 kirjet. Väärtused võeti failist `out/lubadused.json`. KESK-149 puhul kontrolliti toimetaja muudetud väärtust (`patch/Zz_toimetaja2.json`).

**Väljund:**
- `patch/Zy_faktikontroll3_B.json`: 13 patši. JSON on valideeritud. Kõik väljad kuuluvad `apply_patches.py` ALLOWED-hulka ja kõik staatuse, rolli ja järjepidevuse väärtused on lubatud nimekirjast.
- Fail järjestub pärast `Z_katvus_*` ja enne `Zz_toimetaja2.json` faili. KESK-149 kirjet see ei puuduta.

**Meetod:**
- **Programmitekst.** Keskerakonna PDF (keskerakond.ee/files/valimisplatvorm3.pdf) loeti WebFetchiga viie sihitud päringuga, iga kirje punkt eraldi. Isamaa PDF loeti ühe päringuga üheksa punkti kohta.
- **Hääletused ja eelnõud.**
  - Kõik viidatud hääletused (27) ja eelnõulehed (41) võrreldi failidega `data/rk_loppaaletused.json` ja `data/rk_eelnoud.json`. Kõik kuupäevad, häälte arvud ja fraktsioonide seisukohad klappisid.
  - Kolme lisahääletuse fraktsioonide jaotuse arvutasin ise Riigikogu API üksikhäältest: 562 OE, 722 OE ja 1028 SE tagasilükkamine.
- **Seadusetekstid ja seletuskirjad (Riigikogu API ja Riigi Teataja):**
  - 426 SE vastuvõetud tekst;
  - 690 SE ja 1116 SE seletuskirjad;
  - keskkonnatasude seaduse kehtiv terviktekst (RT I, 12.05.2026, 13);
  - RT I, 04.07.2017, 7.
- **Veebiallikad.** WebFetchiga avasin 27 viidatud või leitud URL-i. WebSearchi päringuid tegin 9 lubatud 25-st.
- **Ühtluskontroll.** Võrdlesin kirjeid teiste erakondade kirjetega, mis viitavad samale eelnõule või hääletusele (skript) või käsitlevad sama teemat (märksõnaotsing).

## (a) Tulemus kirjete kaupa

Tähised:
- **kinnitatud:** tõendid toetavad hinnangut.
- **parandatud:** patš on failis Zy.
- **lahtine:** tulemust ei saanud kontrollida, kirje jääb KONTROLLIMATU.

| ID | Tulemus | Märkus |
|---|---|---|
| KESK-101 | parandatud (tekst) | Programmi lk 3 punkt seob õpetaja alammääraga ka treenerite palgad; kokkuvõttest puudusid treenerid. Lisatud tõend ERR 18.12.2024: treeneri tasu on 1400 €, seost ei ole. TÄHTAEG POLE SAABUNUD on sidus SDE-040-ga. |
| KESK-102 | kinnitatud | Stat.ee numbrid vastavad: ettevõtlussektor 0,99 / 1,06 / 1,18 / 1,17% SKP-st, kogu T&A 2,08%. Täitmine 17,8% on õigesti arvutatud. Sidus REF-088-ga. |
| KESK-103 | parandatud (tekst), lahtine | Programm (lk 4, korratud lk 32) lubab liikumist igale põhikooli õpilasele, mitte ainult algklassidele. Kokkuvõte ja viide parandatud. KONTROLLIMATU jääb. |
| KESK-104 | kinnitatud | ELLUVIIMISEL on sidus EKRE-063-ga. REF-009 erineb sõnaselge tähtaja (2025) tõttu. |
| KESK-105 | kinnitatud | Sidus ISA-046-ga. Kaitseministeeriumi PDF-i ma ise ei avanud: WebFetchi loataotlusele ei vastatud. |
| KESK-106 | parandatud (tekst), lahtine | Programm (lk 6) lubab tegevustoetuse suurendamist ja võrdset kohtlemist Kaitseväega varustuse ja väljaõppe osas, mitte rahastuse võrdsustamist. KONTROLLIMATU jääb, sidus ISA-048-ga. |
| KESK-107 | kinnitatud | Kindlat osakaalu kaitse- või teaduskuludest ei ole. Kaitseministeeriumi PDF-i ma ise ei avanud. |
| KESK-108 | lahtine | KONTROLLIMATU jääb, sidus EKRE-072-ga. |
| KESK-109 | kinnitatud | ERR 8.07.2026: Kolgi ja Irbe madaliku kaitseala on algatatud, eeskirja eelnõu on olemas. |
| KESK-110 | kinnitatud | ERR 13.11.2025: EL-i pliipiirang on ettepaneku staadiumis. Märgalade keeld kehtib 15.02.2023, st enne valimisi. |
| KESK-111 | **parandatud (hinnang)** | TÄHTAEG POLE SAABUNUD → ELLUVIIMISEL. Ühtlustatud ISA-107-ga: sama tulemus, uus arengukava on koostamisel (ERR 21.08.2025). |
| KESK-112 | kinnitatud | Planeerimisetapp. Allikaid uuesti ei avanud. |
| KESK-113 | kinnitatud | ERR 18.11.2026: hange on välja kuulutatud, ehitus algab järgmisel aastal. |
| KESK-114 | kinnitatud | 338 SE kokkuvõte vastab: loometöötasu koos sotsiaalmaksu kaitsetega. Ka 966 OE hääletus vastab. Vt ühtluse märkus SDE-052 kohta. |
| KESK-115 | **parandatud (hinnang)** | TÄIDETUD → OSALISELT TÄIDETUD. Vastuvõetud 426 SE § 16 järgi on elutähtsa teenuse osutajad vaid kolme toidutööstusvaldkonna (teravili, liha, piim) suurimad ettevõtjad, põllumajandustootjad mitte. Ühtlustatud E200-169-ga. |
| KESK-116 | kinnitatud | Programm sõnastab punkti planeerimisreeglina, kokkuvõte on piisavalt täpne. |
| KESK-117 | kinnitatud | ERR 2.04.2026: Omniva müüakse avalikul enampakkumisel, mitte rahvaaktsiatena. |
| KESK-118 | kinnitatud | ERR 23.10.2026: 12 kohalikku peatust, valmivad 2032. |
| KESK-119 | kinnitatud | Sidus KESK-072-ga. Programm: „soodustame tasuta liinide korraldamist üle maakondlike piiride“. |
| KESK-120 | kinnitatud | ERR 30.09.2026: 160 mln eurot nelja aasta jooksul, toetusmäär 30–50% → 20%. |
| KESK-121 | kinnitatud | Usaldusväärsus madal on põhjendatud. |
| KESK-122 | kinnitatud | Hääletused 526, 756 ja 987 SE vastavad. ISA-091 erineb põhjendatult, sest sisaldab lipuprogrammi. |
| KESK-123 | kinnitatud | ERR 26.03.2026: riik loobus uue jäämurdja hankimisest. TÄHTAEG POLE SAABUNUD on reeglitega kooskõlas, sest Keskerakond ise lubadusest ei loobunud. Vt toimetajale jäetud otsus 2. |
| KESK-124 | kinnitatud | RT I, 04.07.2017, 7 (robotliikur) avatud. ENNE VALIMISI TÄIDETUD on põhjendatud. |
| KESK-125 | kinnitatud | 428 SE vastab. Sidus E200-062-ga. Programmis on „e-kviitung“ ehk e-tšekk. |
| KESK-126 | **parandatud (KONTROLLIMATU lahendatud)** | Vt (b). |
| KESK-127 | kinnitatud | 408 OE: 13/0, Keskerakond 6 poolt. Programm lk 20 vastab. |
| KESK-128 | kinnitatud | 932 SE vastab. Programmi tingimus (elas Eestis enne 20.08.1991) vastab. |
| KESK-129 | lahtine | KONTROLLIMATU jääb. 740 SE hääletus vastab (Keskerakond ei osalenud). |
| KESK-130 | kinnitatud | agri.ee leping 6.01.2026: Regionaal- ja Põllumajandusministeerium ning Eesti Post, 1 511 300 eurot. |
| KESK-131 | lahtine | Korrakaitseseaduse eelnõudes ei ole KOV-i volitusi laiendavat eelnõu: 774 SE ja 902 SE on muu sisuga, 1111 SE on menetluses. KONTROLLIMATU jääb. |
| KESK-132 | kinnitatud | 931 SE hääletus vastab (71/6, Keskerakond 4 poolt). ELLUVIIMISEL on piiripealne, sest arvu kasvu ja rahastust ei mõõdetud. |
| KESK-133 | kinnitatud | 662 SE (EE-ALARM) vastab. Fraktsioon ei hääletanud ühtselt. |
| KESK-134 | kinnitatud | ERR: 8111 hooldajat, keskmiselt 61,47 eurot. Sidus SDE-072-ga. |
| KESK-135 | kinnitatud | 421 SE vastab. |
| KESK-136 | kinnitatud | 561 SE: 16 → 18 aastat, täitmine 40%. |
| KESK-137 | parandatud (tekst) | Programm (lk 30) räägib erivajadusega inimestest, mitte puudega inimestest. Hinnang jääb. |
| KESK-138 | lahtine | Sportlaspalga loomist ei leitud: 518 SE ja 824 SE on muu sisuga. KONTROLLIMATU jääb. |
| KESK-139 | kinnitatud | ERR 3.04.2024 vastab. |
| KESK-140 | kinnitatud | ERR 9.09.2025: 17,1 mln eurot, tellija Tallinn, valmib 12.2027. |
| KESK-141 | lahtine | Riigi panust spordipealinna programmi ei leitud. Leitud dokumendid on ainult peegelsaidil. |
| KESK-142 | kinnitatud | ERR 2.12.2024 vastab. Patsiendikindlustuse seadust XV Riigikogu eelnõude hulgas ei ole, seega võeti see vastu varasemas koosseisus. |
| KESK-143 | kinnitatud | 749 SE vastab. |
| KESK-144 | parandatud (tekst, usaldusväärsus) | Programm (lk 34) lubab tegevuskava „2020–2030“ **rakenduskava** ja elluviimise alustamist. Vahehindamine kinnitab rakenduskava olemasolu ja tegevusi alates 2021. Rakenduskava koostamise kuupäeva ei leidnud, seega usaldusväärsus kõrge → keskmine. |
| KESK-145 | lahtine | KONTROLLIMATU jääb, sidus ISA-099-ga. |
| KESK-146 | kinnitatud | Sidus E200-016-ga. |
| KESK-147 | **parandatud (KONTROLLIMATU lahendatud)** | Vt (b). |
| KESK-148 | parandatud (tekst) | Programm: puhkepäevaks muudetakse „eelnev või järgnev“ tööpäev. Sidus SDE-005-ga: SDE algatas 636 SE, Keskerakonna hääletust selle kohta ei ole. |
| KESK-149 | kinnitatud (toimetaja väärtus) | 1003 SE: Keskerakond 4 vastu, 2 ei hääletanud. OSALISELT KOOSKÕLAS ja VASTANE on sidus ISA-085-ga (sama seadus, sama hinnang). |
| KESK-150 | **parandatud (KONTROLLIMATU lahendatud)** | Vt (b). |
| KESK-151 | kinnitatud | 905 SE vastab. |
| KESK-152 | lahtine | KONTROLLIMATU jääb. Sundüürnike hüvitamise eelnõud XV Riigikogus ei ole. |
| KESK-153 | kinnitatud | ERR 19.02.2026 vastab. 305 SE oli seotud usaldusküsimusega, TÕENDAMATA on õige. |
| KESK-154 | kinnitatud | 696 SE vastab. |
| KESK-155 | **parandatud (KONTROLLIMATU lahendatud)** | Vt (b). |
| ISA-132 | kinnitatud | 465 SE (mikrokvalifikatsioon, 5–30 EAP) vastab. Isamaa 5 poolt. |
| ISA-133 | kinnitatud | 274 OE: Isamaa 6 ei hääletanud, 2 puudus. |
| ISA-134 | kinnitatud | Kriis.ee: määrus nr 247, erandid. 562 OE ja 722 OE hääletused arvutasin API-st, Isamaa oli mõlemas 5 poolt. 1012 OE: 6 poolt. Märkus: erandid on laiemad kui ainult humanitaarsed (pereliikmed, töö, õpe). |
| ISA-135 | **parandatud (fakt)** | Algväärtus 8 → 5 mln eurot. 690 SE seletuskirja järgi tõsteti künnis 5 mln-lt 8 mln-le alles 2024. a ja 12 mln-ni 5.06.2026, mis on uue EL-i määruse järgi suurim künnis. TÄIDETUD jääb. |
| ISA-136 | kinnitatud | 464 SE: Isamaa 5 poolt. 1075 SE on menetluses. |
| ISA-137 | kinnitatud | Stat.ee 26.05.2026: mehed 54,9 (2021), 57,9 (2022), 55,2 (2025). Täitmine 7,5% on õige. |
| ISA-138 | kinnitatud | ERR 17.11.2026: ühe hindamise plaan puudutab tööealisi. Laste valdkondadeülest hindamist ei ole. |
| ISA-139 | kinnitatud | 990 SE: Isamaa 3 poolt, 4 ei hääletanud, seega ei osalenud. |
| ISA-140 | kinnitatud | ERR 21.08.2025: uue kava siht on 2035. |
| KESK-095 | lahtine (URL) | Vt (c). |

Programmiteksti kontrolli tulemus: kõigi 64 kirje lubadus leiti programmist. Viies kirjes oli kokkuvõte ebatäpne: KESK-101, -103, -106, -137 ja -144. Lisaks oli KESK-148 sõnastus kitsam kui programmis ning KESK-115 kokkuvõtet täpsustati. Väljamõeldud eelnõunumbreid, kuupäevi, arve ega URL-e ei leitud.

## (b) Lahendatud KONTROLLIMATU-kirjed

Algselt oli 13 KONTROLLIMATU-kirjet: KESK-103, -106, -108, -126, -129, -131, -138, -141, -145, -147, -150, -152 ja -155. Neist lahendasin 4, lahtiseks jäi 9.

- **KESK-126** (keskkonnatasud KOV-idele, põlevkivitasu Ida-Virumaale).
  - Muudatus: → TÄHTAEG POLE SAABUNUD, roll TOETAJA, järjepidevus KOOSKÕLAS.
  - Tõend 1: kehtiva keskkonnatasude seaduse (RT I, 12.05.2026, 13) § 55¹ järgi saab kaevandamisala KOV endiselt 0,275 € tonni kohta. KOV-i osa ei ole pärast valimisi suurendatud; § 55¹ ainus hilisem muudatus puudutab riigieelarvesse kantavaid tasusid.
  - Tõend 2: Keskerakond hääletas 25.11.2026 SDE eelnõu 1028 SE tagasilükkamise vastu (5 vastu, 2 ei hääletanud; API üksikhääled).
  - Hinnang on E200-115 peegelpilt: E200 hääletas sama hääletusel tagasilükkamise poolt ja sai OSALISELT KOOSKÕLAS.
- **KESK-147** (harvikhaiguste arengukava).
  - Muudatus: → TÄHTAEG POLE SAABUNUD.
  - Tõend: Sotsiaalministeeriumi programm „Inimkeskne tervishoid 2026–2029“ käsitleb harvikhaigusi ainult rahastuse kaudu (toetusprogramm 3,83 mln € 2026). Arengukava see ei nimeta.
- **KESK-150** (saatkondade võrk).
  - Muudatus: → OSALISELT TÄIDETUD, roll OTSUSTUSPROTSESSIST KÕRVAL.
  - Laienemine: ERR 13.11.2025, 28.04.2026 ja 3.08.2026 järgi avati 2026. a viis uut saatkonda (Jerevan, Chișinău, Bakuu, Brasília, Nairobi).
  - Vastassuunaline samm: 2024. a suletud peakonsulaadid New Yorgis ja San Franciscos (ERR 26.09.2023).
- **KESK-155** (riiklik vabatahtlike register).
  - Muudatus: → TÄHTAEG POLE SAABUNUD.
  - Tõend: 1116 SE seletuskirja järgi eelnõuga uusi andmekogusid ei looda. Registrit loovat eelnõu XV Riigikogus ei ole.

## (c) Lisaküsimus KESK-095

**Lahtine.** Kultuuriministeeriumi dokumendiregistrist esmaallikat ei leidnud.
- Ministeeriumi registrit (adr.kul.ee) WebFetch ei avanud: robots.txt ei vastanud.
- Neli WebSearchi päringut andsid samad EOK tegevustoetuse lepingud ainult adr-docs.karlerss.com peegelsaidil.
- ERR 22.06.2026 ja Rahandusministeeriumi tulemusvaldkonna „Kultuur ja sport“ koond ei esita Team Estonia summasid aastate kaupa.

Viited jäid muutmata ja hinnang samuti (OSALISELT TÄIDETUD, usaldusväärsus madal). Soovitus: küsida lepingud otse ministeeriumilt või asendada viide registri lingiga, kui register on kättesaadav.

## (d) Allikate kvaliteet

| Domeen või URL | Kus | Hinnang |
|---|---|---|
| adr-docs.karlerss.com | KESK-095 (3 viidet) | Kolmanda osapoole peegelsait. Ei asendatud, vt (c). |
| sonajategu.ee | kõik 55 KESK-i kirjet ja KESK-095 | Lubaduste koondaja, kasutusel programmi asukoha viitena. Programmi PDF on igal 6. vooru kirjel juba `allika_url`-is, seega ükski hinnang sellele ei tugine. KESK-095 `allika_url` on ainult sonajategu; soovitus: asendada programmi PDF-iga. |
| api.riigikogu.ee/api/volumes/drafts?membership=15 | KESK-116, KESK-152 | Üldine päringu-URL, mitte konkreetne tõend. See tõestab ainult puudumist, sobib, kuid on nõrk viide. |
| reform.ee (koalitsiooniprogramm) | KESK-150 | Valitsusliidu programm erakonna saidil. Sobib valitsuse kavatsuste kohta, soovitavalt valitsus.ee versioon. Kirjes on nüüd lisaks ERR. |
| kaitseministeerium.ee PDF | KESK-105, KESK-107 | Esmaallikas, kuid mina seda ei avanud (WebFetchi loataotlus aegus). Samad faktid on ISA-046 kirjes. |

Muud viited on esmaallikad või tunnustatud meedia: Riigikogu, Riigi Teataja, stat.ee, agri.ee, sm.ee, tervisekassa.ee, riigikontroll.ee, keskkonnaamet.ee, kriis.ee ja ERR. Sotsiaalmeediat ega anonüümseid lehti ei leidnud.

## (e) Paranduste osakaal ja üldhinnang

| | Kirjeid | Osakaal 65-st |
|---|---|---|
| Kontrollitud | 65 | |
| Tõendatud viga parandatud | 9 (KESK-101, -103, -106, -111, -115, -137, -144, -148, ISA-135) | 13,8% |
| – neist hinnang muutus | 2 (KESK-111, KESK-115) | 3,1% |
| – neist fakti või väärtuse viga | 1 (ISA-135) | |
| – neist tekst või usaldusväärsus | 6 | |
| KONTROLLIMATU lahendatud | 4 | |
| Patše kokku | 13 | |
| Lahtiseks jäänud | 7 KONTROLLIMATU + KESK-095 URL | |

**Üldhinnang:**
- **Faktiline alus on 6. vooru kirjetes tugev.** Kõik 27 viidatud hääletust ja kõik eelnõuviited vastasid Riigikogu andmetele. Kontrollitud seadusetekstid ja seletuskirjad toetasid kirjeid. Ainus faktiviga oli ISA-135 algväärtus.
- **Nõrgim koht on kokkuvõtete täpsus.** Mitmes kirjes oli lubaduse ulatus programmi sõnastusest kitsam või erinev: algklassid vs kogu põhikool, puue vs erivajadus, tegevuskava vs rakenduskava, puudusid treenerid. Hinnangut see ei muutnud.
- **Ühtlus teiste erakondadega vajas kahel juhul parandust.** KESK-115 oli rangemalt täidetuks loetud kui E200-169 ja KESK-111 erines ISA-107-st.
- **Vastuoluhinnanguid 6. vooru kirjetes ei ole.** KESK-149 osaline vastuolu on sidus ISA-085-ga.
- **Avaldamiseks sobivus:** kirjed sobivad avaldamiseks pärast Zy-patši rakendamist.

## Toimetajale jäetud otsused (ei ole vead)

1. **KESK-114 ja SDE-052.** Mõlemad käsitlevad vabakutseliste loovisikute sotsiaalseid tagatisi ja viitavad 966 OE-le. KESK-114 arvestab ka 338 SE-d (loometöötasu sotsiaalmaksu kaitsetega) ja on OSALISELT TÄIDETUD. SDE-052 jätab 338 SE arvestamata ja on TÄHTAEG POLE SAABUNUD.
   - Erinevus on sõnastusega põhjendatav: KESK lubas tagatisi „tugevdada“, SDE lubas luua tervikliku süsteemi koos vanemahüvitisega.
   - SDE kontrollija võiks siiski 338 SE kirjesse lisada.
2. **KESK-123.** Valitsus loobus uue jäämurdja hankimisest (ERR 26.03.2026). Lubadus ei ole vaikimisi tähtajaks (märts 2027) saavutatav. BRIEF.md järgi on TÄITMATA lubatud, kui „lubadusest on ametlikult loobutud“. Jätsin TÄHTAEG POLE SAABUNUD, sest loobuja ei olnud erakond ise.
3. **KESK-144.** Kui rakenduskava koostati pärast 5.03.2023, on õige staatus TÄIDETUD, mitte ENNE VALIMISI TÄIDETUD.
4. **ISA-134.** Venemaa kodanike sisenemispiirangul on laiemad erandid kui ainult humanitaarsed. Rangema lugemise korral võiks kaaluda staatust OSALISELT TÄIDETUD.
5. **KESK-149.** Toimetaja põhjendus viitab metoodilise eeskujuna kirjele E200-136, mis käsitleb mandaate. Sisuline võrdluskirje on ISA-085 (sama seadus 1003 SE, sama hinnang). Põhjendusse võiks lisada viite ISA-085-le.
