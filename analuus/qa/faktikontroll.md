# Sõltumatu faktikontroll – erakondade 2023. a valimislubaduste audit

Kontrolli kuupäev: 12.12.2026. Kontrollija ei koostanud ühtegi kontrollitavat kirjet.
Sisend: `qa/valim.json` (62 kirjet: juhuvalim 7 kirjet erakonna kohta ning kõik 23 kirjet, mille staatus on VASTUPIDISELT TEGUTSETUD või järjepidevus VASTUOLUS), `out/lubadused.json` (715 kirjet) ja viiteandmed `data/`.
Väljund: `patch/Z_faktikontroll.json` (19 patši, JSON valideeritud).
Veebikasutus: 4 WebSearch-päringut (lubatud 25); WebFetch'iga avati u 90 URL-i. Iga valimikirje kohta avati vähemalt üks selle viidatud URL (või sama fakti kandev viidatud URL teises valimikirjes).

## Ühtne reegel vastuolujuhtumitele

Kõigile erakondadele rakendati sama reeglit:

1. **VASTUPIDISELT TEGUTSETUD** ainult siis, kui erakonna enda dokumenteeritud tegevus viis tulemuse lubatule vastupidises suunas. Tegevus võib olla lubaduse sisu otse puudutav hääletus (ka opositsioonis), erakonna ministri otsus või erakonna allkirjastatud koalitsioonilepe, mis seda sätet sisaldab.
2. Kui erakond hääletas lubadust täitva eelnõu maha, tegi sellele vastu või loobus sihist ametlikult, on järjepidevus **VASTUOLUS**. Staatus antakse tulemuse järgi: TÄITMATA, kui siht on maha jäetud või tähtaeg möödas, muidu TÄHTAEG POLE SAABUNUD või tegelik tulemus.
3. Kui erakonna tegevuseks on ainult tegevusetus või koondeelnõu (riigieelarve) poolthääl ilma lubadusespetsiifilise tõendita, on järjepidevus **TÕENDAMATA**, mitte VASTUOLUS.

## (a) Tulemus kirjete kaupa

| ID | Tulemus | Märkus |
|---|---|---|
| REF-009 | Probleem lahtine | Allikas kinnitab: esimene IRIS-T tuliüksus jõudis kohale 22.06.2026 ja kaks järgmist tulevad 2027. a. Tähtaeg (2025) on möödas ja võime pole töövalmis. Seega võib OSALISELT TÄIDETUD asemel olla õigem TÄITMATA. Tegu on hinnangu, mitte faktiveaga, seepärast patši ei tehtud. |
| REF-014 | OK | Andres Sutt teatas 19.06.2025 sihist loobumisest; prognoos 75–80%. Sihist loobumine annab TÄITMATA + VASTUOLUS. VASTUPIDISELT ei ole põhjendatud, sest tulemust vastassuunas viivat otsust pole. |
| REF-023 | OK | 856 SE: algatatud 19.03.2026, vastu võetud 17.06.2026, RT 11.07.2026. Hääletuse URL ei avanenud, häälte jaotus võeti `haaletused.json`-ist (REF 36 poolt). Regulaator on TTJA. Jõustumist 1.01.2027 eelnõu leht ei näita. |
| REF-024 | **Parandatud** | tegelik_vaartus −4,0 oli 2027. a eelarvekava. Asendati 2025. a tegeliku väärtusega −1,2 (Statistikaamet) ja täitmisprotsent on −20. Staatus jääb: programmi lk 26 seob sihi sõnaselgelt „tavapärasest tugevama majanduskasvuga“. |
| REF-025 | OK | 147 SE hääletus (REF 36, E200 14, SDE 9) ja 364 SE (12.06.2024, 57:28) on kinnitatud. |
| REF-027 | OK | |
| REF-050 | OK, väike märkus | 675 SE tagasilükkamise poolt hääletas Riigikogu API järgi 27 REF-i liiget, ERR kirjutas 23. Kirje viitab korrektselt ERR-ile. Staatus TÄITMATA + VASTUOLUS vastab reeglile 2. Lubadus on programmi lk 68. |
| REF-051 | **Parandatud** | Toetuse kärpe kinnitas REF-i kultuuriministri käskkiri (2025: 13 227 992 €). Reegli 1 järgi (sama mis E200-018) muudeti TÄITMATA → VASTUPIDISELT TEGUTSETUD ja roll → PEAMINE ALGATAJA. |
| REF-053 | OK | 416 SE: REF 28, E200 11 ja SDE 5 poolt. Valitsus otsustas 7.03.2024. |
| REF-056 | **Parandatud** | SKA kinnitab: 200 € makstakse kord aastas. Ainus tõend erakonna tegevuse kohta oli tegevusetus ja koondeelarve hääletus, seega VASTUOLUS → TÕENDAMATA ja roll → PASSIIVNE OSALEJA. |
| REF-058 | OK | |
| REF-062 | OK, väike märkus | Kliimaminister on kinnitatud. ERR 20.04.2023 järgi läks riigihalduse koordineerimine rahandusministrile; kirje mainib regionaalministrit. |
| REF-K03 | OK | |
| EKRE-024 | OK | |
| EKRE-037 | OK | 740 SE: EKRE ega KESK ei hääletanud. |
| EKRE-081 | OK | |
| EKRE-083 | OK | 662 SE: EKRE 3 poolt. |
| EKRE-091 | OK | 668 SE: EKRE 3 vastu. Kirje käsitleb mahukat seadust õigesti koondeelnõuna (TÕENDAMATA). |
| EKRE-092 | OK | |
| EKRE-112 | OK | |
| KESK-023 | OK | 876 SE lükati tagasi 22.09.2026. |
| KESK-045 | OK, märkus | Seletuskiri kinnitab, et baasmäära makstakse ka vabatahtlikult lahkunule. Summat 410 € ei kinnitatud (2024. a näide: 374,48 € 31 päeva kohta). |
| KESK-057 | **Parandatud** | tegelik 3,38 oli NATO 2025. a hinnang, mis avaldati enne aasta lõppu. Uuendatud NATO aruande järgi on 2023: 2,98 ja 2024: 3,31, nii et tegelik → 3,31. Staatus ei muutu. |
| KESK-065 | OK | 536 SE: KESK 7 vastu. Staatus TÄITMATA on põhjendatud, sest säilitamislubadus katkes perioodi ainsatel KOV-valimistel. |
| KESK-069 | OK, jäetud lahtiseks | 414 SE: KESK hääletas vastu (ERR 14.10.2026). Eelnõul on kaks sätet (valimisiga 16 ja kandideerimisiga 18) ning KESK-i põhjendust ei leitud. Kitsa eelnõu vastuhäält käsitleti erakonna enda tegevusena (VASTUOLUS jäi), kuid soovitan usaldusväärsuseks märkida „keskmine“. |
| KESK-088 | OK | |
| KESK-100 | OK | |
| E200-007 | OK | 419 SE: 54/25/1. |
| E200-018 | OK | Kärbe tehti E200 ministri K. Kallase juhtimisel. |
| E200-030 | OK | Keskus avati 10.10.2025, maksumus 16 mln €. |
| E200-036 | OK | Koalitsioonilepe ja hääletused on kinnitatud. |
| E200-042 | OK | Hääletus tõstis just selle teenuse käibemaksumäära (147, 512 ja 645 SE). |
| E200-050 | **Parandatud** | tegelik −4,0 (kava) → −1,2 (2025, tegelik). VASTUPIDISELT jääb, sest tegu on tingimusteta lubadusega ja erakond hääletas puudujäägiga eelarvete poolt. |
| E200-052 | Probleem lahtine | TÄIDETUD tugineb ainult 15.03.2023 kõneluste teatele. Hilisemat kinnitust ei leitud (1 otsing). |
| E200-062 | OK | |
| E200-073 | OK | |
| E200-078 | **Parandatud** | 17 SE ei puudutanud esimese ja teise lapse toetust, seega VASTUOLUS → TÕENDAMATA ja vastuolu_liik → null. |
| E200-080 | OK | 17 SE tühistas indekseerimise (ERR) ja E200 andis 13 poolthäält. Reegel 1. |
| E200-108 | OK, märkus | 2025. a vahesiht (135 km/h) on möödas. |
| E200-121 | OK | |
| ISA-006 | OK | 294 SE on üheotstarbeline eelnõu ja ISA andis 8 vastuhäält. Staatus TÄIDETUD (tulemus) koos järjepidevusega VASTUOLUS (erakonna hääl) on meetodi järgi sidus. |
| ISA-045 | OK | Ühinemine 23.03(.2026) – aasta on tuletatud. |
| ISA-054 | OK | |
| ISA-065 | OK | |
| ISA-076 | OK | |
| ISA-081 | OK | |
| ISA-122 | OK | |
| ISA-K06 | OK | |
| SDE-003 | OK | |
| SDE-007 | OK | |
| SDE-012 | **Parandatud** | Ainus SDE enda tegevus oli 2024. a eelarve poolthääl. Kruusateid koalitsioonileppes ei ole ja ERR omistab kärpe valitsusele üldiselt. Muudatused: VASTUPIDISELT → TÄITMATA, VASTUOLUS → TÕENDAMATA; tegelik 115 (kava) → null. |
| SDE-015 | OK | 147 SE (9 poolt) ja 512 SE (6 poolt). |
| SDE-023 | OK | Reegel 1, sama hinnang mis E200-080. |
| SDE-029 | OK | 2023. a koalitsioonileppe maksupoliitika p 14 (SDE allkiri) kinnitab. |
| SDE-036 | OK | 653 SE: SDE 2 poolt. |
| SDE-043 | OK | 2023. a lepe (kõrghariduse p 3–4) ja 2024. a lepe lubasid õppetasu. 849 SE poolt hääletas opositsioonis 5 SDE liiget (3 ei hääletanud, 1 puudus). Tõendid on lubadusespetsiifilised. |
| SDE-051 | OK | 147 SE tõstis ajakirjanduse käibemaksu 5% → 9% (ERR). |
| SDE-074 | OK | |
| SDE-093 | OK | |
| SDE-100 | OK | |
| SDE-111 | OK | 727 SE: SDE 7 poolt. |
| SDE-112 | OK | 536 SE: SDE 9 poolt. Juhatuse otsus oli 25.03.2025, hääletus opositsioonis. |

## (b) Avatud URL-id ja nende tugi

Tähistus: T = toetab, O = toetab osaliselt, E = ei toeta, – = ei avanenud.

- api.riigikogu.ee/votings 7c20ce65 (849 SE) – T
- api.riigikogu.ee/votings 4741917b (147 SE) – T
- api.riigikogu.ee/votings e9ee9927 (675 SE) – T (REF 27, mitte 23)
- api.riigikogu.ee/votings 9df25af5 (416 SE) – T
- api.riigikogu.ee/votings aef6cb95 (740 SE) – T
- api.riigikogu.ee/votings b6978f8c (662 SE) – T
- api.riigikogu.ee/votings 549c7f02 (668 SE) – T
- api.riigikogu.ee/votings 15d5b5fc (294 SE) – T
- api.riigikogu.ee/votings 8fded026 (653 SE) – T
- api.riigikogu.ee/votings 970ab5f6 (512 SE) – T
- api.riigikogu.ee/votings 9da6f9ae (536 SE) – T
- api.riigikogu.ee/votings 7ee5aa19 (727 SE) – T
- api.riigikogu.ee/votings f7275b23 (856 SE) – –
- api.riigikogu.ee/drafts e45468b4 (849 SE) – T
- api.riigikogu.ee/drafts 1ab00cd6 (876 SE) – T
- api.riigikogu.ee/drafts 08e7338e (536 SE) – T
- api.riigikogu.ee/drafts e1ecaab5 (294 SE) – T
- api.riigikogu.ee/drafts 0a147092 (856 SE) – T (jõustumiskuupäeva ei näita)
- api.riigikogu.ee/files addc5fd8 (849 SE tekst) – O
- api.riigikogu.ee/files e85d31c2 (TKS seletuskiri) – O (410 € kinnitamata)
- riigikogu.ee istungi ülevaade „increased excise duties…“ – T
- riigiteataja.ee akt 111072026058 – T
- valitsus.ee koalitsioonilepe – T (SDE-029, SDE-043, SDE-074); kruusateid ei maini
- stat.ee valitsussektori puudujääk (25.03.2026) – T
- emta.ee maksumuudatused-2026 – T
- emta.ee 2025-aasta-maksumuudatused – T
- emta.ee kütuse aktsiisimäärad – T
- sotsiaalkindlustusamet.ee üksi elava pensionäri toetus – T
- kaitseministeerium.ee 2026 ülevaade (PDF) – T
- kaitseministeerium.ee/kaitse-eelarve – E (aegunud, 2021)
- NATO def-exp-2025 – T, kuid 2025 on hinnang
- NATO sgar25 – T (2023: 2,98, 2024: 3,31, 2025h: 3,42)
- news.err.ee 1610071723 – O (2025: 3,42, esialgne)
- ukdefencejournal.org.uk – O
- reform.ee programmiraamat (2 osa) – T (lk 26, 40, 42, 68)
- adr-docs: EOK 2025 leping – T
- adr-docs: 2026. a erakondade toetus – T
- pmlp.gov.lv – T
- english.nv.ua – T (aasta tuletatud)
- pwc.com/ee – T

ERR (www.err.ee):

- T: 1610061151, 1609725780, 1609453196, 1609007294, 1608790261, 1609551454, 1609822812, 1610166196, 1609644758, 1608698239, 1609463320, 1609826559, 1608941402 (eluasemelaenu ei maini), 1608915887, 1609012283, 1609206253, 1610068099, 1609452752, 1610105245, 1610052274, 1609710447, 1610184352, 1609349919, 1608832609, 1608993449, 1610029888, 1609012118, 1609873761, 1609369226, 1609274577, 1609011950, 1610219836, 1609643882, 1609881787, 1609401385, 1608818239, 1608950416, 1609404454, 1609629425
- O: 1609012499, 1610106109, 1609181959, 1609996534, 1608973508 (kärbe omistatud valitsusele, mitte SDE-le), 1609940042 (460 km periood ebaselge), 1610065870, 1609484098 (KESK-i seisukohta pole), 1608953854 (riigihaldus → rahandusminister)
- 1609858347 – kinnitab, et 1200 oli 2026. a kava

Ühtegi viidatud URL-i, mis oleks väljamõeldud või sisuga vastuolus, ei leitud. Lahknevused puudutasid üksikasju, mitte allika olemasolu.

## (c) Erakondadevahelised ebakõlad ja nende lahendus

| Teema | Kirjed | Leid | Lahendus |
|---|---|---|---|
| Eelarve tasakaal | REF-024 (TÄITMATA) / E200-050 (VASTUPIDISELT) | REF-i lubadus on programmis tingimuslik (lk 26), E200 oma tingimusteta. | Erinevus on põhjendatud. Mõlemas kirjes parandati tegelik väärtus. |
| Kaitsekulud 3% | REF-001, EKRE-070, KESK-057, E200-026, ISA-K01 (TÄIDETUD), SDE-096 (3,5% siht, OSALISELT) | Staatused on ühtlased, kuid tegelik väärtus 3,38 oli prognoos. | 8 kirjes asendati väärtus 2024. a NATO näitajaga 3,31. 2023. a uuendatud väärtus 2,98 ei muuda staatust. |
| Lastetoetuste indekseerimine | E200-080, SDE-023 (VASTUPIDISELT) / KESK-025 (TÄHTAEG POLE SAABUNUD) | Baastulemus on sama (indekseerimist pole). VASTUPIDISELT on erakonnapõhine ülekirjutus 17 SE hääletuse alusel. | Kooskõlas. |
| 1./2. lapse toetus | E200-078 (150 €, tähtaeg 2024), SDE-022 (tähtajata), KESK-023 („kohe“), ISA-004 | Staatuste erinevus tuleneb tähtaegadest. | Kooskõlas. E200-078 järjepidevus parandati. |
| Keskmise pensioni maksuvabastus | REF-053 (VASTUPIDISELT) / KESK-018 (TÄITMATA) | Baas on TÄITMATA, REF-ile lisandub vastuolu 416 SE ja valitsuse otsuse tõttu. | Kooskõlas. |
| Kruusateed | SDE-012 (VASTUPIDISELT) / KESK-074 (TÄITMATA) | SDE kohta puudus lubadusespetsiifiline tõend. | SDE-012 → TÄITMATA. |
| Toetuse kärbe ministri otsusega | E200-018 (VASTUPIDISELT) / REF-051 (TÄITMATA) | Sama olukord, erinev hinnang. | REF-051 → VASTUPIDISELT. |
| 100% taastuvelekter 2030 | REF-014 (TÄITMATA) / KESK-081, SDE-078 (TÄHTAEG POLE SAABUNUD) | Loobus REF-i minister, KESK ja SDE ei loobunud. BRIEF2 järgi on „erakond ise loobus“ erakonnapõhine erand. | Põhjendatud, jäetud. |
| Tasuta lasteaiakoht / kohatasu | REF-050 (TÄITMATA) / SDE-035, KESK-026, EKRE-052 (TÄHTAEG POLE SAABUNUD) | Sama erand: REF loobus ja hääletas vastu. | Põhjendatud. |
| Töötuskindlustus vabatahtlikult lahkunule | KESK-045 (TÄIDETUD) / SDE-007 (OSALISELT) | KESK lubas sõnaselgelt „osalist hüvitist“, SDE täishüvitist. | Põhjendatud sõnastuse erinevusega. |
| Kõrghariduse tasu | REF-049, KESK-055 (OSALISELT) / SDE-043 (VASTUPIDISELT) | Baastulemus on osaline, SDE-le lisandub lepe ja hääletus. | Kooskõlas. |
| Käibemaks | Toidu, ravimite ja raamatute KM (EKRE, KESK, SDE-061) TÄHTAEG; E200-042, SDE-015, SDE-051 VASTUPIDISELT | Vastuolu on märgitud ainult neile, kes hääletasid sama kauba/teenuse määra tõstmise poolt. | Kooskõlas. |
| Tulumaks, maksuküür | REF-027, REF-028, E200-037, SDE-017 (TÄIDETUD) | | Kooskõlas. |
| Automaks | – | Andmestikus ei ole eraldi automaksu lubadust (ainult EKRE-K06 KONTROLLIMATU ja üldised maksulubadused). | – |
| Õpetajate palk | REF-044, ISA-016, SDE-033, KESK-047 (TÄHTAEG POLE SAABUNUD), E200-001 (TÄITMATA, tähtaeg 2024) | | Kooskõlas (tähtaegade erinevus). |
| Tuumaenergia, Rail Baltica, abieluvõrdsus | REF-022/023, EKRE-100, KESK-087, E200-093, ISA-075; REF-038 / EKRE-098; E200-073, SDE-109 (TÄIDETUD) | | Kooskõlas. |
| Kolmandate riikide kodanike hääleõigus | REF-074, ISA-042 (TÄIDETUD); KESK-065 (TÄITMATA); SDE-112 (VASTUPIDISELT) | | Kooskõlas. |

**Ülesanne 4 (opositsioon):** EKRE-l, Keskerakonnal ja Isamaal ei ole ühtegi VASTUPIDISELT TEGUTSETUD kirjet. SDE-l on pärast 11.03.2025 kaks sellist kirjet: SDE-112 (oma hääletus 26.03.2025) ja SDE-043 (2023. ja 2024. a lepe ning oma hääletus 17.06.2026). Mõlemad tuginevad erakonna enda tegevusele. SDE-012 VASTUPIDISELT hinnang ei tuginenud SDE enda lubadusespetsiifilisele tegevusele ja on parandatud.

**Ülesanne 5 (prognoos tegeliku väärtusena)** parandati 15 kirjes:

- REF-024 ja E200-050: 2027. a eelarvekava;
- kaheksa kaitsekulude kirjet: NATO 2025. a hinnang. EKRE-070 mõõtühik ütles isegi „2025 tegelik“;
- EKRE-061: 2026. a kutse kava;
- KESK-053: 2027. a eelarve hinnang;
- REF-034 ja KESK-054: 2027. a eelarve 0,97%;
- E200-068: kavandatud 2025. a summa, asendati 2026. a käskkirja tegeliku summaga;
- SDE-012: teehoiukava.

Piiripealseks, kuid parandamata jäi KESK-047/E200-001/E200-K03: õpetajate 2026. a „arvestuslik keskmine palk“ on ametlik jooksva aasta parameeter, mitte tuleviku prognoos.

**Ülesanne 6 (valitsuste ajajoon):** ERR-i järgi kinnitatud.

- Kallase III valitsus nimetati ja andis vande 17.04.2023.
- Michali valitsus andis vande 23.07.2024.
- SDE neli ministrit vabastati 11.03.2025.

`koalitsioonid.json` vastab neile kuupäevadele. Lisatähelepanek: SDE V. Svet oli taristuminister 23.07.2024–11.03.2025. See puudutab SDE-012 hilisemaid aastaid, kuid tema otsust kruusateede kohta ei tuvastatud.

## (d) Üldhinnang usaldusväärsusele

- **Valimi 62 kirjest vajas parandust 7 (11,3%).**
  - Vastuolujuhtumitest (23) parandati 6 (26%): REF-024, REF-051, REF-056, E200-050, E200-078, SDE-012.
  - Juhuvalimi ülejäänud 39 kirjest parandati 1 (2,6%): KESK-057, ainult tegeliku väärtuse osas.
- **Valimiväliselt** parandati kogu andmestiku kontrollis veel 12 kirjet. Need puudutasid prognoosi kasutamist tegeliku väärtusena; staatus ei muutunud ühelgi.
- **Staatus muutus kolmes kirjes:** SDE-012, REF-051 ja ühtlustuse tõttu E200-078 järjepidevus. REF-056 järjepidevus muutus samuti.
- **Faktiväited** (hääletuste jaotused, kuupäevad, eelnõude numbrid ja summad) pidasid allikatega võrdlemisel väga hästi. Üle 40 hääletus- ja eelnõukirje vastas Riigikogu API-le. Ainus arvuline lahknevus oli REF-050: ERR-i 23 vs API 27.
- **Nõrgim koht** oli vastuolureegli ebaühtlane rakendamine. Koondeelarve hääletust või tegevusetust oli loetud vastuoluks ning ministri kärpeotsust hinnati eri erakondadel erinevalt. Teine nõrk koht oli prognooside ja eelarvekavade kasutamine tegeliku väärtusena.
- **Kokkuvõte:** pärast patšide rakendamist on andmestiku faktiline alus hea. Vastuoluhinnangud on nüüd ühtse reegli järgi sidusad. Lahtiseks jäid REF-009, E200-052, KESK-069 (usaldusväärsus) ning väikesed tekstitäpsused REF-050, REF-062 ja KESK-045 juures.
