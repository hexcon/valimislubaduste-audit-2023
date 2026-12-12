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


---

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
