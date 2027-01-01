# HANDOFF: Eesti erakondade 2023. a valimislubaduste audit

Seis: 01.01.2027 (Europe/Tallinn). Audit on valmis. Teekonnad on suhtelised kausta `analuus/` suhtes; väljundid tekivad kausta `out/`.

## Tehtud

1. Metoodika ja andmeskeem: `BRIEF.md` (1. voor), `BRIEF2.md` (2. voor, teemaklastrid).
2. Esimene voor, kuus erakonnaagenti: `data/REF.json`, `EKRE.json`, `KESK.json`, `E200.json`, `ISA.json`, `SDE.json`.
   Esimeses voorus 715 kirjet (677 programmi, 38 kampaania); pärast 6. vooru 914 (876 programmi, 38 kampaania). Muutmata koopia tekib `data/v1/` esimesel `apply_patches.py` käivitusel.
3. Viiteandmed: `data/koalitsioonid.json`, `data/haaletused.json` (45 kirjet), `data/majandus.json` (41 näitajat),
   `data/maksuparameetrid.json` (2023–2027).
4. Algtekstid, loetud brauseriga: EKRE programm ja riigikaitseprogramm (ümbersõnastatud punktid `data/_EKRE_programm_punktid.md`),
   Eesti 200 programm (algtekst ei ole repos).
5. Skriptid (`scripts/`): `compute.py` (koond, tundlikkus, heatmap, CSV), `leibkonnad.py`, `worklists.py`,
   `apply_patches.py`, `metoodika.py`, `build_xlsx.py`, `build_pdf.py`, `build_json.py` (koond-JSON), `export_app_data.py` (veebirakenduse andmed). Rakenduse testid: repo `tests/e2e.py`.
6. Proovifailid `out/` kaustas: XLSX (recalc 0 viga), PDF (~85 lk), HTML (brauseris testitud, konsoolivigu pole).

## Valmis

- Teine voor: 6 klastrit, `patch/A_…E_*.json`, kokku 549 parandust. Faktikontroll: `patch/U_faktikontroll.json` (19 parandust; algne nimi Z_faktikontroll.json), aruanne `qa/faktikontroll.md`.
- Väljundid `out/`: XLSX (17 lehte), PDF (120 lk), HTML, JSON, CSV, Riigikogu_loppaaletused.csv, Faktikontrolli_aruanne.md. Kõik on ka repos kaustas `failid/`.

## Kolmas voor: Riigikogu hääletused (12.12.2026 õhtu)

- Töökeskkonnale lubati ligipääs api.riigikogu.ee ja www.riigiteataja.ee domeenidele.
- `scripts/rk_fetch.py` laeb XV koosseisu lõpphääletused (vahemälu `rk/cache/`, ei ole repos), `scripts/rk_build.py` koostab
  `data/rk_loppaaletused.json` ja `out/Riigikogu_loppaaletused.csv` (598 hääletust).
- `BRIEF3.md` järgi kõrvutasid kolm agenti lubadused hääletustega: `patch/V_*.json` (149 parandust).
- Avalik leht: https://hexcon.github.io/valimislubaduste-audit-2023/ (repo hexcon/valimislubaduste-audit-2023).

## Neljas voor: eelnõude register (12.12.2026 õhtu)

- `scripts/rk_drafts.py` laeb XV koosseisu kõik 1123 eelnõu (ka tagasi lükatud), `scripts/rk_drafts_build.py` koostab
  `data/rk_eelnoud.json` ja `out/Riigikogu_eelnoud.csv` (algatajad, algatajate fraktsioonid, seis, kokkuvõte).
- `BRIEF4.md` järgi kontrollisid viis agenti tõendamata järjepidevuse ja kontrollimata tulemused: `patch/W_*.json` (166 parandust).
- Toimetaja parandus `patch/X_toimetaja.json`: eemaldatud kolmanda osapoole koopiasaidi viide (EKRE-104).
- Parandusfailide järjekord: A–E (2. voor), U (faktikontroll, varem Z), V (hääletused), W (4. voor), X (toimetaja).
- Pärast 4. vooru (kõik kirjed koos kampaanialubadustega): kontrollimata tulemusi 85, ebamääraseid 56, tõendamata järjepidevusega kirjeid 342 (enne 148 ja 413). Ainult programmilubadused: 80, 53 ja 328.

## Viies voor: teine faktikontroll (12.12.2026 õhtu)

- `BRIEF5.md` järgi kontrollis sõltumatu agent kõik 27 vastuolukirjet, 40 juhuslikku kirjet (seeme 5) ja lahtised küsimused: `patch/Y_faktikontroll2.json` (37 parandust), aruanne `qa/faktikontroll2.md`.
- Parandati 13 kirjet 70-st, hinnang muutus seitsmel. VASTUPIDISELT TEGUTSETUD 18 → 16. Opositsioonierakondadel (EKRE, KESK, ISA) neid hinnanguid ei ole.
- Põhimõte: osaline või kaudne vastuolu või põhjendatud hääl on OSALISELT KOOSKÕLAS, mitte VASTUOLUS (sama reegel valitsusele ja opositsioonile).
- Eemaldatud Vikipeedia ja müüja blogi viited; peegelsaidi (adr-docs.karlerss.com) viited asendatud kolmes kirjes, märgitud neljas.

## Kuues voor: katvuse laiendamine (12.12.2026 õhtu)

- `BRIEF6.md` järgi laiendas iga erakonna agent katvust vähemalt 60%-ni konkreetsetest programmilubadustest: `patch/Z_katvus_*.json` (199 uut kirjet, väli `uued_kirjed`, katvuse arvestus väljal `katvus`).
- Katvus enne → pärast: REF 35,3 → 60,4%; EKRE 88,5 → 100%; KESK 38,7 → 60,5%; E200 44,3 → 60,7%; ISA 58,7 → 63,3%; SDE 56,8 → 62,3%. Konkreetse lubaduse piir on kaalutlus (±10 erakonna kohta).
- `apply_patches.py` toetab nüüd uusi kirjeid ja katvuse plokki; lubatud parandusväljadele lisati `kokkuvote`, `originaalsonastus_viide`, `peatykk` (E200-112 parandus: üürimaja ainult Ida-Virumaa omavalitsustes).
- Toimetaja ühtlustus `patch/Zz_toimetaja2.json`: KESK-149 VASTUOLUS → OSALISELT KOOSKÕLAS (nagu E200-136). NB: failinimi `Zz_` järjestub pärast `Z_`; `ZZ_` järjestuks enne.
- SDE-129 (lamellrehvide käibemaks) lisati top20.py SC sõnastikku sama skooriga kui SDE-015.
- Parandusfailide järjekord: A–E, U, V, W, X, Y (5. voor), Z_katvus (6. voor), Zy (7. voor), Zz (toimetaja), Zzz_r8 (8. voor), Zzzz_fk4 (8. vooru kontroll), Zzzzz_toimetaja3, Zzzzzz_r9 (9. voor), Zzzzzzz_fk5 (9. vooru kontroll), Zzzzzzzz_toimetaja4, Zzzzzzzzz_r10 (10. voor), Zzzzzzzzzz_fk6 (10. vooru kontroll), Zzzzzzzzzzz_toimetaja5. NB: iga uus fail peab järjestuma pärast eelmist; lisa üks z juurde.
- Pärast 6. vooru (ainult programmilubadused, 876): kontrollimata 118, ebamääraseid 53, tõendamata järjepidevusega 467. Vastuolude loendis on 23 kirjet (järjepidevus VASTUOLUS, sh kampaanialubadused); staatusega VASTUPIDISELT TEGUTSETUD on 16 programmilubadust.

## Seitsmes voor: uute kirjete kontroll (14.12.2026)

- `BRIEF7.md` järgi kontrollisid kolm sõltumatut agenti kõik 199 kuuenda vooru kirjet: `patch/Zy_faktikontroll3_{A,B,C}.json`, aruanded `qa/faktikontroll3_{A,B,C}.md` (A = REF ja EKRE, B = KESK ja ISA, C = E200 ja SDE).
- Parandati 29 kirjet (REF 13, EKRE 0, KESK 12, ISA 1, E200 1, SDE 2), staatus muutus kümnel, 7 kontrollimatut kirjet said hinnangu. Kõik viidatud hääletused ja eelnõud vastasid Riigikogu andmetele; väljamõeldud allikaid ei leitud.
- Lisaks: REF-058 TÄIDETUD → OSALISELT TÄIDETUD (programm ei luba suurpere toetuse määra muuta).
- Toimetaja ühtlustused (`patch/Zz_toimetaja2.json`): E200-126 → ELLUVIIMISEL (nagu ISA-046, KESK-105); E200-160 järjepidevus → OSALISELT KOOSKÕLAS (põhjendatud otsus mitte teha); REF-015 roll → PEAMINE ALGATAJA (nagu REF-087, 906 SE); REF-082 ja REF-136 roll → PEAMINE ALGATAJA (668 SE valmistasid ette Riigikantselei ja Kaitseministeerium); KESK-149 põhjendusse viide ISA-085-le; E200-129, -169, -171 ajavorm.
- Pärast 7. vooru (programmilubadused, 876): kontrollimata 112, ebamääraseid 53, tõendamata järjepidevusega 463.

## Kaheksas voor: erakonna tegevus muudest hääletustest (14.12.2026)

- Uus andmestik: `scripts/rk_all_votes.py` laadis XV koosseisu 1369 muud täiskogu hääletust (442 tagasilükkamist, 552 muudatusettepanekut, 103 katkestamist, 272 muud) fraktsioonide kaupa: `data/rk_muud_haaletused.json`, `out/Riigikogu_muud_haaletused.csv`. Tagasilükkamise hääletusel „poolt” = tagasilükkamise poolt.
- `scripts/r8_candidates.py` koostas igale TÕENDAMATA kirjele märksõnapõhised kandidaateelnõud (`r8/kandidaadid_*.json`; vihjed, palju müra).
- `BRIEF8.md` järgi otsis kuus agenti erakonna enda tegevust (fraktsiooni eelnõud, tagasilükkamis- ja muudatusettepanekute hääletused, eelarve muudatusettepanekute nimekirjad, stenogrammid): `patch/Zzz_r8_*.json` (66 parandust; failid nimetati ümber `Zx_` → `Zzz_`, et need rakenduksid pärast Zy/Zz faile).
- `BRIEF8V.md` järgi kontrollis kaks sõltumatut agenti kõik 66: `patch/Zzzz_fk4_{A,B}.json`, `qa/faktikontroll4_{A,B}.md`. Parandati 22 kirjet, hinnang muutus 15-l. Reeglid: eelarve muudatusettepanek, mis katab lubadusest vaid osa, ja 2023. a menetluse takistamiseks massiliselt esitatud ettepanekud (EKRE 303/306 SE) on OSALISELT KOOSKÕLAS; eelarvepuudusega põhjendatud tagasilükkamine on koalitsioonikompromiss (nagu E200-078), seega E200-109 → VASTUOLUS.
- Toimetaja ühtlustused `patch/Zzzzz_toimetaja3.json`: ISA-082 → KOOSKÕLAS/TOETAJA (Rohuküla ettepanekute poolt), SDE-013 roll → VASTANE, SDE-014 ja SDE-031 → OSALISELT KOOSKÕLAS, SDE-K05 nagu SDE-066/067, REF-054 lisatõend.
- E200-109 lisati top20.py SC sõnastikku (2, 1, 2, 3, 2).
- Pärast 8. vooru (programmilubadused, 876): tõendamata järjepidevusega 397 (enne 463), kontrollimata 111, ebamääraseid 53. Vastuolude loendis 24 kirjet.
- Lahtised: REF-130 võib olla sama parvlaevahange kui REF-093; E200-126 seos 789 SE-ga on kaudne.

## Üheksas voor: kontrollimata tulemused ja eelnõude muudatusettepanekud (14.12.2026)

- `BRIEF9.md` järgi kolm agenti (A = REF ja EKRE, B = KESK ja ISA, C = E200 ja SDE): `patch/Zzzzzz_r9_{A,B,C}.json` (97 parandust).
- Kontrollimata tulemusi 111 → 78 (33 said hinnangu), tõendamata järjepidevusega 397 → 383. Tavaliste eelnõude muudatusettepanekute nimekirjadest leiti vähe (2 eelnõud 22-st puudutasid lubadusi).
- `BRIEF9V.md` järgi sõltumatu kontroll: `patch/Zzzzzzz_fk5_{A,B}.json`, `qa/faktikontroll5_{A,B}.md`; parandati 5 kirjet 40-st (REF-126 → ENNE VALIMISI TÄIDETUD; ISA-007 → KOOSKÕLAS).
- Toimetaja: ISA-102 → ELLUVIIMISEL (nagu REF-113), `patch/Zzzzzzzz_toimetaja4.json`.
- Tavaliste eelnõude muudatusettepanekute allikas on ammendunud (saak 3,5%). Kontrollimata tulemused andsid veel 30% saagi.

## Kümnes voor: viimane kontrollimata tulemuste otsing (14.12.2026)

- `BRIEF10.md` järgi kolm agenti ja üks lisaagent vahele jäänud kümnele kirjele: `patch/Zzzzzzzzz_r10_{A,B,C,D}.json`. Kontrollimata tulemusi 78 → 40 (38 said hinnangu; REF-106 märgiti ebamääraseks).
- `BRIEF10V.md` järgi sõltumatu kontroll: `patch/Zzzzzzzzzz_fk6_{A,B}.json`, `qa/faktikontroll6_{A,B}.md`. Kõik 37 muutunud hinnangut kinnitati; parandati 3 faktiviga (REF-086, SDE-083, SDE-086) ja ühtlustati SDE-105 (nagu KESK-106).
- Toimetaja `patch/Zzzzzzzzzzz_toimetaja5.json`: KESK-108 → TÄHTAEG POLE SAABUNUD (nagu EKRE-072); E200-022 → OSALISELT KOOSKÕLAS (894 AE poolthääl, nagu REF-098).

## Toimetaja parandused ja automaatne uuendus (14.12.2026 õhtu)

- `BRIEF11.md` järgi lahendati HANDOFF-i väikesed küsimused: `patch/Zzzzzzzzzzzz_toimetaja6.json`, aruanne `qa/toimetaja6.md`. Hinnang muutus neljal: ISA-134 → OSALISELT TÄIDETUD (sisenemiskeelul on laiemad erandid), REF-117 → TÄHTAEG POLE SAABUNUD (riiklikku kava ei ole), EKRE-110 järjepidevus → OSALISELT KOOSKÕLAS (831 SE vastuhäält põhjendati muuga), REF-130 → nagu REF-093 (sama parvlaevahange). REF-051 ja KESK-095: esmaallikat ei ole, peegelsaidi viide jääb.
- Ümardamine: `compute.py` `r1()` ja veebirakenduse `fmt()` ümardavad mõlemad pool üles samade tehetega (EKRE kaalutud 41,25 → 41,3 kõikjal).
- `scripts/run_all.sh` ehitab kõik uuesti (Riigikogu andmed tänase kuupäevaga, parandused, arvutused, failid, veebirakenduse andmed, võrguühenduseta fail). `SKIP_FETCH=1` jätab API päringud vahele, `RECALC=<recalc.py tee>` arvutab Exceli valemid ümber. Riigikogu skriptid kasutavad nüüd tänast kuupäeva (`RK_END` kirjutab üle).
- Ajastatud töö „Valimislubaduste audit: kuine uuendus” käivitub iga kuu 1. kuupäeval kell 3.17 (Tallinn): laadib uued hääletused ja eelnõud, uuendab pooleliolevad lubadused agentidega, laseb muudatused sõltumatult kontrollida ning avab haru `uuendus-<AAAA-KK>` pull requesti. Avaldamine toimub alles siis, kui omanik selle main-i liidab. Pärast 2027. a märtsi valimisi tuleks ajastatud töö välja lülitada.

## Kuine uuendus 01.01.2027

- Riigikogu andmed uuendati 1.01.2027 seisuga: lõpphääletusi 598 → 612 (14 uut, 16. ja 17.12.2026), muid hääletusi 1369 → 1374, eelnõusid 1127 → 1132 (uued 1128–1132 SE; 1130 SE ja 1132 SE algatasid Isamaa fraktsiooni liikmed koos fraktsioonitutega).
- `BRIEF_2027-01.md` järgi vaatasid kolm agenti (A = REF ja EKRE, B = KESK ja ISA, C = E200 ja SDE) läbi 134 kirjet (uued hääletused ja eelnõud, 1.01.2027 jõustumised, möödunud tähtajad, kontrollimata tulemused): `patch/Zzzzzzzzzzzzz_u2701_{A,B,C}.json` (17 parandust).
- `BRIEF_2027-01V.md` järgi sõltumatu kontroll: `patch/Zzzzzzzzzzzzzz_fk7_{A,B}.json`, `qa/faktikontroll7_{A,B}.md`. Kõik 14 hinnangumuudatust kinnitati; REF-068 roll KAASALGATAJA → TOETAJA (990 SE koostas Eesti 200 ministri Siseministeerium); EKRE-084 ühtlustati ISA-041-ga (OSALISELT TÄIDETUD).
- Staatus muutus 13 programmilubadusel: TÄIDETUD REF-023, REF-061, KESK-070, ISA-021, E200-074, SDE-111; OSALISELT TÄIDETUD REF-054 (tähtaeg 1.01.2027, pension 860 €), REF-068, EKRE-084, ISA-041, ISA-057, SDE-113; TÄITMATA E200-104 (tähtaeg 2026). Roll või järjepidevus muutus: ISA-020, ISA-033 (KAASALGATAJA; ISA-033 KOOSKÕLAS), ISA-041 ja ISA-057 (PASSIIVNE OSALEJA, nagu KESK-070).
- Programmilubadused (876) enne → pärast: TÄIDETUD 106 → 112, OSALISELT TÄIDETUD 130 → 136, ELLUVIIMISEL 138 → 127, TÄITMATA 27 → 28, TÄHTAEG POLE SAABUNUD 359 → 357, KONTROLLIMATU 91 (kontrollimata 38), VASTUPIDISELT 16; tõendamata järjepidevusega 380 → 379. Vastuolude loendis 24 kirjet (uusi ei ole).
- Ingliskeelsed tõendid ja põhjendused uuendati 18 kirjel; muudatuste logis on uus kirje 2027-01-01.
- Lahtised: KESK-017 ja KESK-K02 (pension 1000 €, tähtaeg „2027”) jäävad TÄHTAEG POLE SAABUNUD, kuid REF-054 põhjenduses on märge, et neid tuleks hinnata samamoodi; vaata üle aprillis pärast indekseerimist. REF-077 programmi sõnastust ei avatud: kui „koondamine” tähendas maakohtute ühendamist, millest loobuti, tuleks ELLUVIIMISEL üle vaadata. Fraktsiooni mitteosalemine on osas kirjetes PASSIIVNE OSALEJA, osas ROLLI EI SAA TÕENDADA (nt ISA-012, ISA-014); tava võiks ühtlustada. Järgmine uus parandusfail peab algama `Zzzzzzzzzzzzzzz_` (Z + 14 z).

## Ingliskeelne leht ja muudatuste logi (14.12.2026 hilisõhtu)

- Ingliskeelne leht on `en/index.html` (sama kood, keel tuleb `<html lang>`-ist). Kõik liidese tekstid on `assets/js/i18n.js`-is ja ingliskeelne õpetus `assets/js/tour.js`-is (`stepsEn`).
- Lubaduste kokkuvõtete tõlked: `analuus/data/en/kokkuvote_en.json` (`{id: {et, en}}`). `export_app_data.py` lisab tõlke ainult siis, kui eestikeelne tekst on sama mis tõlkimisel; muidu prindib „NB: ingliskeelne kokkuvõte puudub või on aegunud” koos ID-dega. Siis tuleb need tõlkida ja faili lisada. Tõendid, põhjendused ja lühiväljad (alamvaldkond, tähtaeg, hilinemine, mõõtühik) on tõlgitud failis `analuus/data/en/detail_en.json` (`{id: {väli: {et, en}}}`); `export_app_data.py` kirjutab need eraldi faili `assets/data/detail_en.json`, mida laeb ainult ingliskeelne leht. Aegunud või puuduva tõlke korral prinditakse „NB: ingliskeelne põhjendus või tõend puudub või on aegunud”. Viide originaalsõnastusele jääb eesti keelde.
- Muudatuste logi allikas on `analuus/data/muudatused.json` (uusim üleval; iga kirje `kuupaev`, `et` ja `en` koos pealkirja ja punktidega). Päise kuupäev („Seis”) võetakse viimase kirje kuupäevast. Iga uuendus peab lisama sinna uue kirje mõlemas keeles.

## Lõppseis 14.12.2026 ja peatumise põhjus

- Programmilubadusi 876: kontrollimata 38, ebamääraseid 53, tõendamata järjepidevusega 380 (pärast toimetaja parandusi), vastuolude loendis 24 kirjet (VASTUPIDISELT TEGUTSETUD 16).
- Otsing peatati, sest allikad on ammendunud: tavaliste eelnõude muudatusettepanekud andsid 9. voorus 3,5% saagi; ülejäänud 38 kontrollimata lubaduse kohta ei ole avalikke andmeid (salastatud NATO sihid, avaldamata koolitus- ja palgaandmed, abortide 2023–2025 statistika, sõjaväelaste palgad inflatsiooni suhtes jm). Tõendamata järjepidevus tähendab enamasti, et teemaga seotud eelnõu ega hääletust Riigikogus ei olnud.
- Lahtised väiksemad küsimused: REF-117 piiripealne; ISA-109 kirjes puudub 610 SE hääletus; REF-130 ja REF-093 võivad olla sama hange; E200-126 seos 789 SE-ga on kaudne; EKRE hääletas 831 SE vastu, põhjust ei kontrollitud (EKRE-110, -111).

## Toimetaja otsused, mis jäeti agendi vaikevalikuks

7. voorust:
- KESK-114 (OSALISELT TÄIDETUD) ja SDE-052 (TÄHTAEG POLE SAABUNUD) erinevad sõnastuse tõttu põhjendatult; SDE-052 võiks 338 SE ära mainida.
- KESK-123 jääb TÄHTAEG POLE SAABUNUD: jäämurdja hankest loobus valitsus, mitte erakond.
- KESK-144: kui rakenduskava koostati pärast 5.03.2023, on õige TÄIDETUD (praegu ENNE VALIMISI TÄIDETUD); kuupäev kontrollimata.
- ISA-134: sisenemispiirangu erandid on laiemad kui humanitaarsed; rangemalt OSALISELT TÄIDETUD.
- SDE-099 ja E200-031 on mõlemad PEAMINE ALGATAJA: E200 ministeerium valmistas ette 662 SE, SDE algatas varjendikohustuse eelnõu 635 SE.
- KESK-095, REF-051: Kultuuriministeeriumi register (adr.rik.ee/kum) ei võimalda otsingut; peegelsaidi viited jäävad, märgitud.
- KESK-105, KESK-107: Kaitseministeeriumi PDF („2026. aasta riigikaitses”) avati hiljem ja faktid kinnitati (toimetaja märge kirjetes).
- KESK-144: vahehindamise aruanne ei nimeta rakenduskava koostamise kuupäeva; staatus jääb ENNE VALIMISI TÄIDETUD.
- Ajakontroll 14.12.2026: ühelgi „TÄHTAEG POLE SAABUNUD” kirjel ei ole tähtaeg möödas; „jõustuma” vormid seitsmes kirjes on ajalooliselt õiged (edasilükkamised).

5. voorust:

1. E200-118: fraktsiooniliikme komisjonihääl ei ole fraktsiooni tegu, järjepidevus TÕENDAMATA. Teise lugemise korral VASTUOLUS.
2. SDE-043 jääb VASTUPIDISELT (lubadus kõigil astmetel, SDE allkiri ja poolthääl).
3. REF-031 jääb VASTUPIDISELT (509 SE seletuskiri tunnistab kuuekuulise reegli rikkumist).
4. REF-051 ja KESK-095 tuginevad peegelsaidi lepingutele; leia asendus Kultuuriministeeriumi dokumendiregistrist.
5. REF-058 parandati 7. voorus.

## 2027. aasta lubadused (28.12.2026)

- Leht „Lubadused 2027” (`#vaade=2027`): 355 lubadust, REF 48, EKRE 38, KESK 12, ISA 81, SDE 57, PAR 119. Eesti 200 ei kandideeri.
- Reeglid, andmeskeem, valem ja uuendamise sammud: `BRIEF_2027.md`. Andmed: `data/2027/`. Arvutus: `scripts/lubadused2027.py`.
- Välja jäi 22 kirjet, mis olid ainult ettepanekud praegusele valitsusele või Riigikogule: `data/2027/valjajaetud.json`.
- Kolm agenti kodeerisid lubaduste tunnused ilma erakonna nimeta. Neljas agent kontrollis 62 kirjet: `qa/lubadused2027_kontroll.md`.
- Pärast esimest arvutust muutsime kaht reeglit, sest presidendi otsevalimine sai suurema protsendi kui tavaline seadus:
  liik `POHISEADUS` loeb mudelis seadusena ja põhiseaduse muutmine vajab vähemalt 61 kohaga valitsust.
- Väikesed erakonnad, kelle toetus jääb künnisest kaugele, ei ole kaetud.
- Leidmata või lugemata allikad: EKRE 2015. aasta programm, KESK 2019. aasta programm, SDE 2015., 2016. ja 2022. aasta
  koalitsioonilepingud. Puuduv vaste ei tõesta, et erakond ei ole sama varem lubanud.
- **Järgmine samm:** Reformierakonna volikogu kinnitab programmi 16.01.2027. Võrdle siis REF kirjeid lõpliku programmiga.
  Lisa ka KESK, SDE, EKRE ja ISA täisprogrammid, kui need ilmuvad.

## Uuendamine tulevikus

1. Lisa parandused uue failina `patch/` kausta (sama vorming, vt BRIEF2.md).
2. Käivita järjekorras: rk_fetch.py, rk_build.py, rk_drafts.py ja rk_drafts_build.py (kui vaja uusi Riigikogu andmeid), apply_patches.py, compute.py, leibkonnad.py, top20.py, narratiiv.py, metoodika.py, build_xlsx.py (+ recalc), build_pdf.py, build_json.py, export_app_data.py, lubadused2027.py; repo juurkaustas `npm run build:offline` ja `npm test`.
3. Veebirakendus (repo juurkaust: index.html, assets/) loeb andmeid kaustast assets/data/. Tee push; GitHub Pages avaldab muudatuse.
4. Kontrolli: narratiiv.py prindib tundmatud ID-d; top20.py prindib hinnanguta vastuolud (lisa neile punktid SC sõnastikku).

## Lahtised küsimused faktikontrollist

Esimese faktikontrolli lahtised küsimused (REF-009, E200-052, KESK-069, REF-050, REF-062, KESK-045) lahendati 5. voorus.
6. voorus loeti iga erakonna programm algtekstist (PDF või brauser) ja kaeti peatükkide kaupa.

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
- KESK ja osaliselt E200, EKRE lubadused eraldati esimeses voorus Sõna ja Tegu registri kaudu; 6. voorus kontrolliti katvust algteksti vastu.
- 6. voorus loeti PDF-e WebFetchi kokkuvõtete kaudu, mitte sõna-sõnalt; leheküljenumbrid võivad olla ühe võrra nihkes.
- Esimeses voorus sai ühine veebiotsingu limiit täis. Pärast kümmet vooru on kontrollimata 38 ja ebamääraseid 53 programmilubadust; 380 programmilubaduse puhul ei leitud erakonna enda tegevust (uued kirjed on suures osas tõendamata järjepidevusega).
- Esimene faktikontrolli aruanne (`qa/faktikontroll.md`) on koostatud enne hääletusandmete vooru; teine (`qa/faktikontroll2.md`) pärast neljandat vooru. Kolmas (`qa/faktikontroll3_*.md`) kontrollis 6. vooru kõiki uusi kirjeid.
