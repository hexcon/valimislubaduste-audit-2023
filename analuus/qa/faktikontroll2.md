# Sõltumatu faktikontroll 2: kontroll enne avaldamist

Kontrolli kuupäev on 12.12.2026. Kontrollija ei koostanud ühtegi kontrollitavat kirjet.

**Mida kontrolliti:**
- `out/lubadused.json` (715 kirjet). See vastab kõigile parandusfailidele A–X; kontrollisin, et lahknevusi pole.
- Parandusfailid `patch/V_*.json` ja `patch/W_*.json` (309 kirjet) ning `X_toimetaja.json`.

**Väljund:**
- `patch/Y_faktikontroll2.json`: 37 patši, JSON on valideeritud, staatuse ja järjepidevuse väärtused on lubatud nimekirjast. Fail järjestub pärast X-faili. Patšid jõuavad koondfailidesse alles pärast `apply_patches.py` ja edasiste skriptide käivitamist. Mina neid skripte ei käivitanud.

**Kasutatud tööriistad:**
- WebSearch: 6 päringut 20 lubatust.
- WebFetch: 17 avatud URL-i.
- Riigikogu API (curl):
  - 41 nimelist hääletust, mille fraktsioonide jaotuse arvutasin ise üksikhäältest;
  - u 30 eelnõukirjet;
  - 7 täiskogu stenogrammi;
  - vastuvõetud seaduste tekstid: 148 SE, 509 SE, 510 SE ja 519 SE;
  - kultuurikomisjoni protokollid nr 160 ja 173.

## Ühtne reegel

Kõigile erakondadele rakendasin samu reegleid.

1. **VASTUPIDISELT TEGUTSETUD ja VASTUOLUS** eeldavad erakonna enda dokumenteeritud tegu, mis on lubadusega otseselt vastuolus. Selline tegu on näiteks:
   - lubadust puudutava sätte poolt- või vastuhääl;
   - erakonna ministri otsus;
   - koalitsioonilepe, millele erakond on alla kirjutanud.
2. **Osaline või kaudne vastuolu annab tulemuse OSALISELT KOOSKÕLAS.** Selliseid juhtumeid on kolme liiki:
   - otsus puudutab ainult väikest osa lubatust;
   - eelnõu oleks lubadust täitnud vaid osaliselt;
   - erakond hääletas koondeelnõu vastu ja tõendatavalt teiste sätete pärast.
3. **Koondeelnõu reegel kehtib mõlemas suunas.** Koondeelnõu või eelarve poolthäälest ei saa järeldada iga sätte toetamist. Samamoodi ei saa vastuhäälest järeldada iga sätte vastasust.
4. **Sama otsus, sama hinnang.** Sama otsust sama sisuga lubaduse puhul hinnatakse kõigil erakondadel ühtemoodi. Erinevuse võib põhjustada ainult erakonna muu dokumenteeritud tegu.

## (a) Kõik 27 vastuolukirjet

Kirjed, mille staatus oli VASTUPIDISELT TEGUTSETUD või järjepidevus VASTUOLUS. Iga hääletuse fraktsioonide jaotuse arvutasin uuesti API üksikhäältest. Kõik viidatud hääletuste arvud klappisid, välja arvatud REF-050 juures ERR-ilt võetud arv.

| ID | Tulemus | Põhjendus |
|---|---|---|
| REF-014 | kinnitatud | ERR 19.06.2025: Reformierakonna kliimaminister Sutt teatas 100% sihist loobumisest (prognoos 75–80%). Tegu on erakonna enda ametliku loobumisega. |
| REF-024 | kinnitatud | Eelarvete hääletused 306, 513, 737 ja 1037 SE vastavad API-le. Lubadus oli tingimuslik, seega TÄITMATA, mitte VASTUPIDISELT. Erakond on sihi ise edasi lükanud. |
| REF-025 | kinnitatud | 147 SE (käibemaks, ühe eesmärgiga eelnõu) – REF 36 poolt. 364 SE ja 645 SE vastavad. Maksutõus oli nende eelnõude põhisisu, seega koondeelnõu reegel ei kehti. |
| REF-029 | **parandatud** | VASTUPIDISELT → TÄHTAEG POLE SAABUNUD ja VASTUOLUS → OSALISELT KOOSKÕLAS. Vt selgitus tabeli all. |
| REF-031 | kinnitatud | 509 SE vastuvõetud tekst: vastu võetud 4.12.2024, § 3 järgi jõustus 1.01.2025. Seadus lükkas ühtse maksuvaba tulu aasta võrra edasi. REF 28 poolt. Otsene rikkumine, Reformierakonna ministri eelnõu. |
| REF-050 | **parandatud** (tekst ja roll) | API: Reformierakond 27 tagasilükkamise poolt (5 ei hääletanud, 5 puudus); ERR-i 23 oli viga. Roll → VASTANE. TÄITMATA ja VASTUOLUS jäävad (Pillak: otsustab omavalitsus). |
| REF-051 | kinnitatud, allika märkus | Summad on erakonna ministri käskkirjades. Allikas on aga kolmanda osapoole peegelsait (vt d). |
| REF-053 | kinnitatud | 416 SE ainult selle meetmega (47:22; REF 28 poolt). Valitsuse otsus 7.03.2024. |
| REF-K03 | kinnitatud | Samad maksuhääletused nagu REF-025. |
| KESK-055 | **parandatud** | VASTUPIDISELT → OSALISELT TÄIDETUD ja VASTUOLUS → OSALISELT KOOSKÕLAS. Vt selgitus tabeli all. |
| KESK-056 | **parandatud** | VASTUOLUS → OSALISELT KOOSKÕLAS. Vt selgitus tabeli all. |
| KESK-069 | kinnitatud, tõend lisatud | 414 SE (14.10.2026) kolmandal lugemisel vaidles L. Laats fraktsiooni nimel vastu ka just 18-aastaste kandideerimisele (vastuolu õppimiskohustusega 18. eluaastani). Seega oli vastuhääl suunatud lubaduse sisule. |
| KESK-081 | kinnitatud | Viis taastuvenergia kiirendamise seadust; KESK hääletas kõigi vastu (API). 25.09.2024 stenogrammi järgi on fraktsioon meretuuleparkide kiirendamise vastu. Ühtlustatud SDE-078-ga (SDE hääletas samade eelnõude poolt: KOOSKÕLAS). |
| E200-018 | kinnitatud | ERR 18.09.2024: kärbet veab Eesti 200 haridusminister K. Kallas (u 10% ehk 1 mln €). |
| E200-036 | kinnitatud | 147, 148, 364, 512 ja 645 SE vastavad API-le. Käibemaksutõusu põhjendati otse eelarve tasakaaluga. |
| E200-042 | kinnitatud | 147 SE tõstis just selle teenuse standardmäära; E200 14 poolt. Ühtlustatud SDE-015-ga. |
| E200-050 | kinnitatud | Neli eelarvet, E200 kõigi poolt. Tasakaalulubaduse puhul on eelarvehääletus lubadusepõhine, mitte koondeelnõu. |
| E200-078 | kinnitatud | 206 SE oleks tõstnud iga lapse toetuse 150 eurole; E200 8 tagasilükkamise poolt. Stenogrammi järgi lükati see tagasi katteallikate puudumise tõttu, mis on koalitsioonikompromiss, mitte lubadusega mitteseotud põhjus. Sama hääletuse põhjal parandati SDE-022 (vt allpool). |
| E200-080 | kinnitatud | 17 SE: E200 13 poolt, 1 ei hääletanud. Tühistas seaduses juba ette nähtud indekseerimise. |
| E200-115 | **parandatud** | VASTUOLUS → OSALISELT KOOSKÕLAS. Vt selgitus tabeli all. |
| SDE-015 | kinnitatud | 147 SE: SDE 9 poolt. Ühtlustatud E200-042-ga. |
| SDE-023 | kinnitatud | 17 SE: SDE 8 poolt. Sama hinnang nagu E200-080. |
| SDE-029 | kinnitatud | 148 SE: SDE 9 poolt. Mahaarvamine kaotati täielikult ja see sisaldus SDE allkirjastatud leppes, seega on vastuolu otsene. |
| SDE-043 | kinnitatud, tekst parandatud | Toendusmaterjali esimeses lauses parandati doktoriõppe tasu sihtrühm: kolmandate riikide kodanikud, mitte EL-i, EMP ega Šveitsi kodanikud. Erinevus KESK-055-st: lubadus „tasuta kõigil õppeastmetel“ ja SDE allkiri 2024. a leppel, mis nägi ette tasu küsimise teatud juhtudel eestikeelsetel õppekavadel (ERR 19.07.2024). |
| SDE-051 | kinnitatud | 147 SE: SDE 9 poolt (ajakirjanduse käibemaks 5% → 9%). |
| SDE-064 | **parandatud** | VASTUOLUS → OSALISELT KOOSKÕLAS. Vt selgitus tabeli all. |
| SDE-112 | kinnitatud | 536 SE: SDE 9 poolt. ERR 25.03.2025: SDE juhatus toetas Vene ja Valgevene kodanikelt hääleõiguse äravõtmist. |

**Parandatud hinnangute selgitused:**

- **REF-029** (VASTUPIDISELT → TÄHTAEG POLE SAABUNUD; VASTUOLUS → OSALISELT KOOSKÕLAS). Kontrollisin 148 SE teksti. See tunnistas kehtetuks § 23 lg 2–5, sh abikaasa kasutamata maksuvaba tulu ülekande. Samas säilitas see abikaasade mahaarvamiste jagamise (§ 28² lg 1¹, § 44 lg 2¹) ega puudutanud ühisdeklaratsiooni. Vastuolu on kaudne ja tuleb koondeelnõust, mis oli seotud usaldusküsimusega.
- **KESK-055** (VASTUPIDISELT → OSALISELT TÄIDETUD; VASTUOLUS → OSALISELT KOOSKÕLAS). 849 SE lubab tasu ainult üheaastasel magistriõppel, ülejäänud eestikeelne õpe jääb tasuta. Eelnõu poolt hääletasid ka REF ja E200, kellel on sama sisuga lubadused. Nende erakondade ministeerium eelnõu algatas, kuid nende kirjed REF-049 ja E200-020 on OSALISELT KOOSKÕLAS. Opositsioonierakonna üksik poolthääl ei saa olla rangemalt hinnatud kui algatajate tegu.
- **KESK-056** (VASTUOLUS → OSALISELT KOOSKÕLAS). 288 SE arutelul (7.02.2024) ütles Belobrovtsev fraktsiooni nimel, et lapsega seotud laenukustutus on õige lähenemine. Eelnõu jäi toetuseta, sest see oli toores ja piiras laenusaajaid kodakondsuse alusel. Põhjus oli seega lubadusega mitteseotud.
- **E200-115** (VASTUOLUS → OSALISELT KOOSKÕLAS). 1028 SE oleks suunanud Ida-Virumaale vaid täiendavad 25% tasust, mitte „suurema osa“, ja seda keskkonnaprogrammi kaudu. Kirje enda põhjendus nimetab eelnõu osaliseks.
- **SDE-064** (VASTUOLUS → OSALISELT KOOSKÕLAS). Hinnang tugines siduva jõuta ettepaneku 53 OE vastuhäälele. Samas tõi SDE 2024. a juulis koalitsioonikõnelustele ettepaneku anda haiglale riigilt 300 mln eurot (ERR 12.07.2024; URL oli kirjes juba olemas, kuid seda ei olnud arvestatud). Tegevus oli kahesuunaline.

Kokkuvõte:
- 27 vastuolukirjest 20 kinnitati.
- 7 parandati: 5 hinnangut (REF-029, KESK-055, KESK-056, E200-115, SDE-064) ning 2 kirjes teksti või rolli viga, hinnang jäi samaks (REF-050, SDE-043).
- Lahtiseks ei jäänud ükski.

Pärast parandusi on VASTUPIDISELT TEGUTSETUD kirjeid 18 asemel 16: REF 5, E200 5, SDE 6, KESK 0. VASTUOLUS-kirjeid on 27 asemel 22.

**Ühtluskontroll teiste erakondadega:**

| Otsus | Erakonnad ja hinnangud |
|---|---|
| 849 SE | KESK-055 ühtlustatud REF-049 ja E200-020-ga. |
| 206/388 SE | **SDE-022 parandatud.** SDE hääletas valitsuses kaks korda eelnõude tagasilükkamise poolt, mis oleksid andnud täpselt lubatud 150 eurot. Need hääletused puudusid kirjest ja roll oli „OTSUSTUSPROTSESSIST KÕRVAL“. Opositsioonis algatas SDE 659 SE ja 876 SE (100 eurot). Roll → KAASALGATAJA. Järjepidevus jääb OSALISELT KOOSKÕLAS, sest erinevalt E200-st on SDE-l ka positiivne tegu. |
| 509 SE | **ISA-062 parandatud** (valimist, vt b). |
| 16/288 SE | ISA-027 (Isamaa hääletas tagasilükkamise vastu) jääb TÕENDAMATA. Koondeelnõu reegel kehtib mõlemas suunas, seega on see KESK-056-ga sidus. |
| 148 SE | ISA-002 (Isamaa: vastuhääl ja 38 OE) on sidus. |
| Taastuvenergia seadused | KESK-081 VASTUOLUS ja SDE-078 KOOSKÕLAS on sidusad erakondade hääletustega. |
| Maksutõusud | REF-025, REF-K03 ja E200-036 VASTUOLUS; KESK-K01 ja ISA-061 KOOSKÕLAS. Sidus. |

Muud ühtluse ja faktide parandused:
- **E200-021:** sama doktoriõppe viga mis SDE-043-s, parandatud.
- **EKRE-063:** vt (c), REF-009.

## (b) Juhuvalim: 40 kirjet

**Valimi moodustamine:**
- Kogum: kõik V_* ja W_* failides muudetud kirjed, millest on välja jäetud 27 vastuolukirjet (298 ID-d).
- Valik: `sorted()` ja seejärel `random.seed(5); random.sample(kogum, 40)`.
- Jaotus: EKRE 15, ISA 6, KESK 6, E200 6, SDE 4, REF 3. Kõik erakonnad on kaetud.

**Kontrolli meetod:**
- Kõigi API-viidete (hääletused ja eelnõud) kontroll programmiga. Algatajate fraktsioonid kontrollisin `rk_eelnoud.json`-ist.
- 8 allika avamine WebFetchiga: ERR 1610208787, 1610144467, 1609904155 ja 1609774863, EMTA kütuseaktsiisid, SEI aruanne ning 509/510/519 SE tekstid.

| ID | Tulemus | Märkus |
|---|---|---|
| E200-003 | OK | 653 SE: E200 13 poolt; valitsuse eelnõu, minister Eesti 200-st. |
| E200-006 | OK | 419 SE API vastab. |
| E200-010 | OK | 653 SE. |
| E200-033 | OK | 662 SE API vastab (66:0, E200 9 poolt). |
| E200-072 | parandatud (tekst) | Kirjes oli lause, et algse seaduse vastuvõtmist ega hääli ei kontrollitud, samas kui hääletus oli kirjas (257 SE, 15.05.2024). Lause ja põhjendus parandatud. |
| E200-105 | OK | SEI aruanne (okt 2026): kohustuslikke kriteeriume ei ole, need on kavas alates 1.01.2027. |
| EKRE-013 | OK | 29 SE algatajad olid algatamise ajal EKRE fraktsioonis. |
| EKRE-019 | OK | 552 SE, EKRE liikmed. |
| EKRE-035 | OK | KONTROLLIMATU, eesliide on õige. |
| EKRE-038 | OK | 839 SE ja 831 SE hääletus (EKRE 9 vastu). |
| EKRE-048 | OK | 16, 288 SE ja 283 OE (EKRE 13 poolt). |
| EKRE-059 | OK | 30 SE (EKRE liikmed) ja 330 SE. 963 SE algatajaid ei ole EKRE-le õigesti omistatud. |
| EKRE-060 | OK | 274 OE (14 poolt), 1058 OE ja 1116 SE. |
| EKRE-071 | OK | 540 OE: EKRE 8 poolt. |
| EKRE-072 | OK | KONTROLLIMATU. |
| EKRE-086 | OK | ERR: arengukava on koostamisel ja kinnitamata, seega ELLUVIIMISEL on õige. |
| EKRE-098 | OK | 650 OE ja 806 OE vastavad. |
| EKRE-100 | OK | 856 SE avanes nüüd (1. faktikontrollis ei avanenud): 63:10, EKRE 3 poolt, 2 ei hääletanud, 4 puudus. |
| EKRE-104 | OK | Toimetaja parandus on korrektne. |
| EKRE-107 | OK | 510, 857 SE ja 874 OE vastavad. |
| EKRE-110 | OK | KONTROLLIMATU. |
| ISA-021 | OK | 740 SE: ISA 4 poolt, 3 ei hääletanud, 1 puudus. „Jagunenud“ on konservatiivne. Säte jõustub 1.01.2027, seega ELLUVIIMISEL on õige. |
| ISA-022 | OK | 58, 94 ja 715 SE (Isamaa fraktsioon). |
| ISA-039 | OK | KONTROLLIMATU. |
| ISA-062 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. Lubatud piirmäärad tõstis 509 SE, mille vastu Isamaa hääletas (5 vastu). Eelnõu lükkas ühtlasi edasi ühtse maksuvaba tulu, seega on tegu koondeelnõuga. Käsitlus on sama mis KESK-056 puhul. Kirjest puudus see hääletus. |
| ISA-071 | OK | 816 OE (tagasi võetud), 1021 ja 1103 SE. |
| ISA-093 | OK | KONTROLLIMATU. |
| KESK-023 | OK | 51, 91 ja 141 SE (KESK), 659 SE ning 876 SE tagasilükkamised vastavad. |
| KESK-036 | OK | KONTROLLIMATU. |
| KESK-045 | parandatud (fakt) | Vt (c). |
| KESK-047 | OK | ERR 8.01.2026: alammäär 1970 eurot, arvestuslik keskmine 2403 eurot. |
| KESK-051 | OK | KONTROLLIMATU. |
| KESK-084 | OK | 928 SE tagasilükkamisettepanek: KESK 4 poolt. Esitatud põhjus annab OSALISELT KOOSKÕLAS. |
| REF-035 | OK | ERR 27.11.2026: Riigikohus tühistas VVK otsuse, seega TÄITMATA on õige. |
| REF-067 | OK | 657 SE vastab. |
| REF-069 | OK, märkus | EMTA: 21 €/1000 l alates 1.05 ja 1.07.2025. 510 SE ei tõsta erimärgistatud diislikütuse määra. TÄIDETUD eeldab, et „kuni 2027“ tähendab 2027. a alguseni. |
| SDE-078 | OK | 308, 359 ja 541 SE vastavad. |
| SDE-084 | OK | ERR 21.08.2025: arengukava raiemahtu ei määra; 890 SE ja 967 OE (SDE). |
| SDE-090 | OK | KONTROLLIMATU. |
| SDE-124 | parandatud (tekst) | Lause, et 752 SE algatajat ja sisu ei õnnestunud avada, oli vastuolus järgmise lausega. Eemaldatud. |

Tulemus:
- 36 kirjet olid korras.
- 4 kirjes parandati viga (10%), neist 1 hinnang (2,5%) ja 3 teksti või fakti.
- Ühtegi väljamõeldud ega sisuga vastuolus olevat URL-i ei leitud.

## (c) Kuus avatud küsimust 1. faktikontrollist

| ID | Lahendus | Põhjendus |
|---|---|---|
| REF-009 | **parandatud**: OSALISELT TÄIDETUD → TÄITMATA | Vt selgitus tabeli all. |
| E200-052 | lahendatud, TÄIDETUD kinnitatud | Rahandusministeeriumi koond „2026. aasta riigieelarvele Riigikogus tehtud muudatused“ ei sisalda saadikute ega fraktsioonide jagatavat reservi ega nimelisi kohalikke toetusi. Tõend lisati kirjesse. Aastaid 2024–2025 eraldi ei kontrollitud, seega usaldusväärsus jääb keskmiseks. |
| KESK-069 | lahendatud, VASTUOLUS kinnitatud | KESK-i põhjendus leiti stenogrammist (14.10.2026, L. Laats): ta vaidles vastu ka 18-aastaste kandideerimisele. Usaldusväärsus jääb kõrgeks. |
| REF-050 | lahendatud | Riigikogu API (esmaallikas) järgi oli REF-i tagasilükkamise poolthääli 27, mitte 23. Tekst parandati ja roll → VASTANE. |
| REF-062 | lahendatud, tekst parandatud | ERR 20.04.2023: riigihalduse kavandamine ja koordineerimine läks rahandusministrile (Võrklaev), regionaalministrile jäi regionaalhaldus. TÄIDETUD jääb. |
| KESK-045 | lahendatud, fakt parandatud | Vt selgitus tabeli all. |

**Parandatud hinnangute selgitused:**

- **REF-009.** Sõnaselge tähtaeg (2025) möödus ilma võimeta. Esimene IRIS-T tuliüksus saabus 22.06.2026 ja kaks järgmist tulevad 2027. a. Töövalmidust kinnitavat allikat ei leidnud (2 otsingut, Kaitseministeeriumi teade 10.02.2026). BRIEF.md järgi on see TÄITMATA. Käsitlus on sama mis REF-035 puhul: eeltöö on tehtud, kuid tulemust tähtajaks ei ole. Viivitus on märgitud väljas „hilinemine“.
  - Sama põhjusel muudeti **EKRE-063** (tähtajata, oli „ühtlustatud REF-009-ga“): OSALISELT TÄIDETUD → ELLUVIIMISEL.
  - Kui keegi leiab allika, mis kinnitab esimese üksuse töövalmidust 2026. a, võib REF-009 puhul kaaluda OSALISELT TÄIDETUD koos hilinemisega.
- **KESK-045.** 410 eurot oli eelnõu näide, mis vastas 2024. a alammäärale 820 eurot. Vastuvõetud 519 SE § 9¹ järgi on baasmäär 50% eelmise aasta 1. juuli alammäärast jagatuna 30-ga. 2026. a on see 886 euro alusel u 14,77 € päevas ehk u 443 € 30 päeva kohta. Seaduse § 6¹ ei piira õigust töösuhte lõppemise aluse järgi, seega saab hüvitist ka omal soovil lahkunu. Hinnang jääb samaks.

## (d) Allikate kvaliteet

| Domeen | Kasutus | Hinnang ja tegevus |
|---|---|---|
| adr-docs.karlerss.com | 11 viidet 7 kirjes | Kolmanda osapoole peegelsait ametlike dokumendiregistrite dokumentidele. Dokumendid (allkirjastatud lepingud, käskkirjad) paistavad autentsed, kuid see ei ole ministeeriumi register. **Asendatud** esmaallikaga kolmes kirjes: E200-122 (sama seletuskiri Riigikogu failina), ISA-031 ja E200-118 (kultuurikomisjoni protokollid nr 160 ja 173 Riigikogu API-st). **Märgitud** neljas kirjes, kus originaalregistri kirjet ei leidnud: REF-051, KESK-095, E200-068, SDE-053. Need tuleks asendada ministeeriumi ADR-i lingiga. REF-051 VASTUPIDISELT hinnang tugineb nendele summadele. |
| en.wikipedia.org | 12 viidet 11 kirjes | Tertsiaarallikas. **Eemaldatud** kõigist. Kus Vikipeedia toetas konkreetset fakti, lisasin esmase või sõltumatu allika: norden.org (E200-034), ERR 24.03.2025 ministrite nimetamine (E200-054, -084, -096, -107), ERR 22.07.2024, ERR SDE ministrite vabastamine (E200-K07) ja Riigikogu stenogramm 2.12.2025 (justiits- ja digiminister Pakosta; E200-058, -074). |
| edicomgroup.com | E200-062 | Tarkvaramüüja blogi. **Eemaldatud**; hinnang tugineb Riigikogu API-le ja PwC-le. |
| sonajategu.ee | 326 viidet (E200, EKRE, KESK) | Lubaduste koondaja, mida kasutatakse programmi asukoha viitena. **Märgitud, ei parandatud.** Ükski staatuse- ega järjepidevuse hinnang ei tugine üksnes sellele: 17 kirjes on see ainus URL, kuid need on kõik KONTROLLIMATU/TÕENDAMATA (v.a KESK-096: tähtaeg 2027 pole saabunud). Soovitus: lisada E200 ja EKRE kirjetele algprogrammi URL (eesti200.ee, ekre.ee). |
| sud.ua (EKRE-112, -114, -K05) | Ukraina õigusajaleht | Täiendav allikas (3. tase), mitte koopiasait. Jäetud alles; peamine allikas on pmlp.gov.lv / EL-i otsus. |
| meduza.io, kesknadal.ee, baltictimes.com, kpmg.com, pwc.com | üksikud | Kesknädal on erakonna väljaanne ja sobib ainult lubaduse allikaks. Ülejäänud on tunnustatud meedia või audiitorid. Jäetud alles. |

Teisi koopiasaite, sotsiaalmeediat ega anonüümseid lehti andmestikus ei leidnud. Toimetaja parandus (estonianews.pages.dev, EKRE-104) on korrektne.

## (e) Paranduste osakaal ja üldhinnang

**Põhikontrolli ulatus:** 70 eri kirjet: 27 vastuolukirjet, 40 valimikirjet ja 3 avatud küsimust, mis ei kuulunud kumbagi rühma (REF-009, E200-052, REF-062).

| Rühm | Kirjeid | Parandatud (sh tekst) | Hinnang muutus |
|---|---|---|---|
| Vastuolukirjed | 27 | 7 (26%) | 5 (19%) |
| Juhuvalim | 40 | 4 (10%) | 1 (2,5%) |
| Avatud küsimused (lisaks) | 3 | 2 | 1 |
| **Kokku** | **70** | **13 (19%)** | **7 (10%)** |

**Lisaks parandatud:**
- 3 ühtluse parandust: SDE-022, E200-021 ja EKRE-063 (viimase hinnang muutus).
- 19 allikaparandust või -märget.

Kokku on patše 37.

**Üldhinnang:**

- **Faktiline alus on tugev.** Kõigi 41 kontrollitud hääletuse fraktsioonide jaotus vastas Riigikogu API-le; ainus erand oli ERR-ilt võetud arv REF-050 juures. Eelnõude numbrid, kuupäevad ja algatajad vastasid samuti. Seadusetekstide kontroll (148, 509, 519 SE) kinnitas kirjete sisu, välja arvatud KESK-045 summa. Väljamõeldud allikaid ei leitud.
- **Nõrk koht on endiselt vastuoluhinnangute rangus.** Hääletusandmete ja eelnõude voorud lisasid vastuolusid, mis olid tegelikult osalised või kaudsed (REF-029, E200-115) või eirasid erakonna avaldatud põhjendust (KESK-056). Mõnel juhul hindasid nad opositsioonierakonda rangemalt kui sama eelnõu algatanud valitsuserakondi (KESK-055). V/W voorudes lisandunud 8 vastuolust (REF-029, REF-031, KESK-055, KESK-056, KESK-081, E200-115, SDE-064 ning W-voorus E200-078 taastatud vastuolu) parandasin 5. Alles jäid REF-031, KESK-081 ja E200-078, sest neil on otsene, lubadusepõhine tõend.
- **Pärast parandusi** tuginevad kõik 16 VASTUPIDISELT TEGUTSETUD hinnangut erakonna enda hääletusele, ministri otsusele või allkirjastatud leppele, mis on lubadusega otseses vastuolus. Opositsioonierakondadel (EKRE, KESK, ISA) ei ole ühtegi VASTUPIDISELT hinnangut. SDE kaks opositsiooniaegset juhtumit (SDE-043, SDE-112) tuginevad lisaks valitsusaegsele leppele või erakonna juhatuse otsusele.
- **Avaldamiseks sobivus:** vastuolukirjed sobivad pärast Y-patši rakendamist avaldamiseks. Enne avaldamist tuleks käivitada `apply_patches.py` ja koondskriptid ning kontrollida, et `top20.py` ei prindi hinnanguta vastuolusid.

## Toimetajale jäetud otsused (ei ole vead)

1. **E200-118.** Eesti 200 fraktsiooni liige K. Tali hääletas 20.10.2026 kultuurikomisjonis laulu- ja tantsupeoseaduse teisele lugemisele saatmise vastu ja pidas eraldi seadust tarbetuks. Reeglid arvestavad ainult fraktsiooni täiskogu hääli ja algatusi, seega jätsin järjepidevuse TÕENDAMATA. Fakt on kirjesse lisatud. Kui toimetaja peab komisjoniliikme häält fraktsiooni teoks, oleks hinnang VASTUOLUS.
2. **SDE-043.** Rangema „osalise vastuolu“ lugemise korral võiks ka siin kaaluda OSALISELT KOOSKÕLAS, sest 2024. a leppe tasu oli „teatud juhtudel“. Jätsin VASTUPIDISELT, sest:
   - lubadus oli tasuta õpe kõigil astmetel, nii et iga tasulise õppe laiendus on lubadusele vastupidine;
   - tõend on kaks SDE enda tegu (lepe ja poolthääl).
3. **REF-031.** Üksik, kuid otsene ja seletuskirjas tunnistatud rikkumine (509 SE). Suured maksutõusud järgisid kuuekuulist reeglit. Kinnitasin VASTUPIDISELT; põhjendus toob mõlemad pooled välja.
4. **REF-051 ja KESK-095** tuginevad peegelsaidil olevatele lepingutele. Asendusallikas tuleks leida Kultuuriministeeriumi dokumendiregistrist.
