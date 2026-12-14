# Faktikontroll 5, rühm B: 9. vooru muudatused (Keskerakond ja Isamaa)

Kontrolli kuupäev on 14.12.2026. Kontrollija ei koostanud ühtegi kontrollitavat kirjet.

**Ulatus.** Failis `patch/Zzzzzz_r9_B.json` on 47 patši. Võrdlesin neid 9. vooru eelse seisuga, mille taastasin mälus kõigist varasematest patšifailidest (v1 + kõik patšid enne `Zzzzzz_r9`). Staatus, järjepidevus või roll muutus 19 kirjes:
- ainult staatus muutus 14 kirjes;
- ainult järjepidevus ja roll muutusid 4 kirjes;
- KESK-103 puhul muutusid mõlemad.

Ülejäänud 28 patši muudavad ainult teksti ja URL-e ning neid ei kontrollitud. Kõigi 47 patši väärtused vastavad failile `out/lubadused.json`.

**Väljund.** `patch/Zzzzzzz_fk5_B.json` sisaldab 3 patši. JSON on valideeritud, väljad kuuluvad hulka ALLOWED ja iga muudetud `pohjendus` lõpeb märkusega „[Faktikontroll 5, 14.12.2026: …]“. Fail järjestub pärast `Zzzzzz_r9_*` faile. `apply_patches.py`-d ma ei käivitanud ja teisi faile ei muutnud.

**Kontrolli meetod.**
- **Riigikogu API (curl):**
  - 7 viidatud hääletust (`/api/votings/{uuid}`). Fraktsioonide jaotuse arvutasin ise üksikhäältest ja kontrollisin ka R. Solmani ja P. Sibula fraktsiooni hääletuse ajal.
  - Eelnõukirjed: 417 SE, 612 SE ja 944 OE.
  - Failid:
    - Isamaa fraktsiooni muudatusettepanekud 417 SE kohta;
    - muudatusettepanekute loetelud: 417 SE II, 427 SE II₋₂ ja 612 SE II;
    - 944 OE eelnõu ja seletuskiri;
    - 612 SE lõpptekst.
  - Teiste ettepanekute hääletused võtsin failist `data/rk_muud_haaletused.json`.
- **Riigi Teataja (curl):**
  - VV määrus nr 52 (RT I, 09.07.2025, 2), § 14;
  - haiglavõrgu arengukava (RT I, 05.04.2023, 14), § 2;
  - toetusfondi määruse muudatus (RT I, 30.01.2018, 14);
  - RPKS § 24 lg 1¹ ja selle muutmise ajalugu;
  - riigilõivuseadus § 338.
- **Veeb:**
  - WebSearch: 1 päring 5 lubatust.
  - WebFetch: 11 lehte: ERR 1609810404, 1609917602, 1609245057, 1609770543 ja 1610221228, koda.ee ENMAK 2035 PDF, SKA ISTE kirjeldus (2 päringut), esm.ee, tallinn.ee matusetoetus ja HTM riigikeele nõukoja ülevaade.

## Reeglite rakendamise otsused

1. **ISA-007, massiettepanekute reegel.** Reegel nõuab mõlemat tingimust: (a) fraktsioon esitas eelnõu takistamiseks sadu ettepanekuid ja (b) ei hääletanud oma ettepaneku poolt.
   - Isamaa fraktsiooni dokumendis 417 SE kohta on ainult **4 ettepanekut**: kolm kiirkorras väljastatavate dokumentide lõivude kohta (loetelus nr 13, 14 ja 17) ning nr 27 (§ 338 kehtetuks, abielu riigilõivuvabaks). Tingimus (a) ei ole täidetud.
   - Fraktsiooni sihtotstarbeline ettepanek täidaks lubaduse otse, seega kehtib reegel „fraktsiooni ettepanek selle konkreetse punkti kohta loeb“.
   - Seisukoht „ei osalenud“ (1 poolt, 7 ei hääletanud, 0 vastu) kehtis öisel istungil 6.06.2024 (kell 03.07). Isamaa osalus kahanes kõigil selle istungi hääletustel: nr 3–11 juures oli poolt 4, fraktsiooni enda ettepanekute nr 13, 14 ja 17 juures 3, nr 20–24 juures 2 ning nr 25–27 ja katkestamise juures 1 liige.
   - Mitteosalemine ei olnud seega just selle ettepanekuga seotud tegu. BRIEF3 järgi ei järeldata „ei osalenud“ seisukohast toetust ega vastuseisu.
   - 9. voor nimetas ise, et mittehääletamisest vastuseisu ei järeldata, kuid alandas hinnangut just selle põhjal. Hinnang erines ka samaväärsetest juhtumitest: ISA-039 ja ISA-054 (Isamaa ettepanekud 306 SE-le, mida ei hääletatud) ning EKRE-118 (389 SE nr 4: 6 poolt, 9 ei hääletanud) on kõik KOOSKÕLAS.
   - **Otsus:** KOOSKÕLAS ja roll PEAMINE ALGATAJA.
2. **KESK-103, kaudne tegu.**
   - 944 OE seletuskiri põhjendab koolispordi toetuse taastamist laste liikumisharjumuste ja vähese liikumisega. Eelnõu nõuab aga Eesti Koolispordi Liidu ja Spordiliidu Jõud rahastuse taastamist, mitte 60 minutit liikumist koolipäeva õppekavas.
   - Tegu on lubadusega samasuunaline ja kaudne, mitte juhuslik märksõnavaste. Käsitlus on sama mis EKRE-108 ja KESK-097 puhul (faktikontroll 4): OSALISELT KOOSKÕLAS.
   - Roll PEAMINE ALGATAJA on õige, sest ainus algataja on Keskerakonna fraktsioon.
   - Keskerakonna enda vähene osalus hääletusel (3 poolt, 4 ei hääletanud, öine istung kell 02.51) ei mõjuta hinnangut. See on sama põhimõte mis ISA-007 puhul.
3. **Koondeelnõu reegel.** 417 SE ja 427 SE lõpphääletuste vastuhääli ei kasutatud iseseisva tõendina. 9. voor järgis seda reeglit õigesti.
4. **Erakonna minister.** Ühtegi järjepidevuse hinnangut ei põhjendatud valitsuse eelnõuga kui erakonna oma algatusega, seega ministri reeglit ei rakendatud.

## (a) Kirjete kaupa

### Järjepidevuse ja rolli muutused

| ID | Tulemus | Põhjendus |
|---|---|---|
| ISA-007 | **parandatud (hinnang)** | OSALISELT KOOSKÕLAS → KOOSKÕLAS (vt otsus 1). Kontrollitud: dokument 1-1/15-417/4 (H.-V. Seeder fraktsiooni nimel), nr 4 → loetelus nr 27, juhtivkomisjon jättis selle arvestamata. Hääletus 6.06.2024: 6 poolt, 34 vastu; Isamaa 1 poolt, 7 ei hääletanud. Lõpphääletus 12.06.2024: Isamaa 6 vastu, 1 puudus, 1 ei hääletanud. Riigilõivuseaduse § 338 järgi on lõiv 70 eurot. Kõik andmed klapivad. |
| ISA-013 | kinnitatud | 427 SE II₋₂ loetelu nr 1–4 (R. Solman, hääletuse ajal Isamaa fraktsioonis) vastavad kirjeldusele: kuritegude loetelu laiendamine ja kontroll isikukoodi alusel nimevahetuse tõttu. Hääletused: nr 1–2 puhul 4 poolt ja 4 ei hääletanud (jagunenud), nr 3–4 puhul 5 poolt ja 3 ei hääletanud, EKRE ettepanekute nr 5–6 puhul 5 poolt. Lõpphääletus 11.12.2024: Isamaa 7 vastu. Ettepanekud katavad lubadusest ainult osa (eraldi registrit ei looda), seega OSALISELT on õige. |
| ISA-109 | parandatud (fakt) | Hinnang on kinnitatud. 612 SE loetelus on Isamaa ettepanekud nr 8, 11 ja 12 arvestatud täielikult. Nr 22 ja 39 jäeti arvestamata ning RKKTS § 106 lg 2 järgi need hääletamisele ei kuulunud. Lõpptekstis väärtuse poolitamist ei ole. **Viga:** lõpphääletuse arvud „3 ei hääletanud, 2 vastu, 1 erapooletu, 1 puudus“ on Keskerakonna omad. Isamaa arvud on 7 ei hääletanud ja 1 puudus. Parandatud ja lisatud Isamaa tagasilükkamise poolthääl (15.05.2025: 6 poolt) ning katkestamise poolthääl (10.06.2026: 7 poolt). Staatus KONTROLLIMATU jääb. |
| ISA-036 | kinnitatud | 944 OE lõpphääletus 12.11.2026: 21 poolt, 40 vastu; Isamaa 6 poolt, 2 ei hääletanud. Tegu on kaudne, seega OSALISELT KOOSKÕLAS ja roll TOETAJA. Hinnang on sidus KESK-103-ga. |
| KESK-103 | kinnitatud | Staatus: VV määruse nr 52 § 14 lg 2 nõuab vähemalt 20 minutit õues liikumist (hetkel kehtiv, jõustus 1.09.2025), seega OSALISELT TÄIDETUD. Hinnang on ühtlustatud ISA-036-ga. Järjepidevus: vt otsus 2. 944 OE algataja on Keskerakonna fraktsioon (L. Laats), Keskerakond 3 poolt ja 4 ei hääletanud. |

### Staatuse muutused

| ID | Tulemus | Põhjendus |
|---|---|---|
| KESK-036 | kinnitatud, märkus | Haiglavõrgu arengukava (RT I, 05.04.2023, 14, hetkel kehtiv) § 2: 3 + 4 + 11 + 1 = 19 haiglat ja taastusravihaigla. Need katavad kõik 15 maakonda. Märkus: lubadus on säilitamise lubadus, seega kehtib TÄIDETUD praeguse seisu kohta. Uue arengukava kavand (17 haiglat) võib seisu muuta. |
| KESK-040 | kinnitatud | Tallinna teenuselehe järgi on matusetoetus 250 €, ühekordne ja sissetulekust sõltumatu. 2018. a muudatus suunab raha toetusfondi kaudu. Tõusu ei ole, seega TÄHTAEG POLE SAABUNUD ja 0%. |
| KESK-086 | kinnitatud | ERR 21.01.2026: toetus u 1500 €/ha, raha jätkub u 2000 ha jaoks, sobivat maad on u 20 000 ha. Lutteri sõnul metsamaa väheneb ja 75 000 ha sihti artikkel ei nimeta. |
| KESK-078 | kinnitatud | ERR 10.12.2026: Tallinn jätkab tasuta ühistranspordi pakkumist, laiendust artikkel ei nimeta. ERR 29.01.2025 artiklit ei avanud. |
| KESK-129 | parandatud (tekst) | Hinnang on kinnitatud. HTM-i ülevaate järgi tõusis rahastus 2%, kohtade arv vähenes 7%. **Ebatäpsus:** Töötukassa lõpetab alates 2026. aastast töötavate inimeste eesti keele õppe rahastamise ainult koolituskaardi alusel. Töötute kursused ja tööandja koolitustoetus keelekursusteks jäävad alles. Tekst täpsustatud. |
| KESK-145 | kinnitatud | ERR 6.02.2024: õe õppekohad kasvasid kolme aasta jooksul, aastas võetakse vastu üle 700 õppija, Pärnus alustas 30 õppijat. ERR 14.08.2025: vastu võetakse u 700 õppijat, kohtade muutust artikkel ei nimeta. Residentuuri arvud (ERR 2.09.2025 ja 18.09.2026) on kirjes juba varem olnud ja neid uuesti ei avatud. OSALISELT on põhjendatud. |
| KESK-058 | kinnitatud | Eesti Sõjamuuseumi uudis (20.01.2025): sõjaväeorkester tegutseb Sõjamuuseumi koosseisus ja Kaitseväe orkester nimetati ümber. Tagasiviimist ei ole, seega TÄHTAEG POLE SAABUNUD. |
| KESK-089 | kinnitatud, märkus | koda.ee PDF tabel 2: taastuvgaasi osakaal 33% ehk 1 TWh (indikatiivne, algtase 0,21 TWh). Tabel 4: 1 TWh aastaks 2035. ERR 8.01.2026 järgi kinnitas valitsus kolmandiku sihi. Märkus: koda.ee dokument nimetab end „ENMAK 2035 eelnõuks“. Kirje ütleb ise, et kinnitatud lõppversiooni tabelit ei avatud. OSALISELT on mõistlik. |
| KESK-013 | kinnitatud | `rk_eelnoud.json` ei sisalda tööandjapensioni eelnõu (pensionieelnõud 434, 464, 935 ja 1075 SE käsitlevad muud). Hinnang on sidus SDE-071-ga. |
| ISA-099 | kinnitatud | Samad allikad mis KESK-145 puhul. Sidus KESK-145-ga. |
| ISA-093 | kinnitatud | RPKS § 24 lg 1¹ p 2–3 vastab kirjeldusele. Pärast valimisi muudeti sätet 2023. a (RT I, 06.07.2023, 6, registreeritud elukaaslane) ja 2025. a (RT I, 08.04.2025, 1, sissejuhatav lause). Õiguse laiendust ei ole. Märkus: viidatud RT redaktsioon jõustub 1.01.2037, kuid § 24 lg 1¹ p 2–3 sisu on sama. |
| ISA-103 | kinnitatud, märkus | SKA ISTE kirjeldus (IV redaktsioon, kehtib alates 1.01.2023): eesmärk nr 8 on analüüsida kulusid, sh isikupõhiseid eelarveid. Isikliku eelarve määratlus on joonealuses märkuses. Katsetus algas 2017–2019 ja 2022. a osales 28 omavalitsust. Otsingu järgi jätkus ISTE ka 2025–2026 (SKA konkursi tingimused ja „ISTE mudeli kohandamine“; neid ei avanud). Märkus toimetajale: katsetuse algus eelneb valimistele. Kui seda ei loeta lubatud piloodiks, tuleks kaaluda TÄHTAEG POLE SAABUNUD. Kindlat viga ei ole, sest kirje märgib selle ära ja usaldusväärsus on madal. |
| ISA-044 | kinnitatud | Täielikku embargot ei ole ja vaikimisi tähtaeg pole möödas. ERR-i 2024. ja 2025. a artikleid uuesti ei avanud; kirje märgib, et 2026. a seisu ei kontrollitud. |
| ISA-039 | kinnitatud | ERR 24.09.2025: kaitsekulud kasvavad 2026. a vähemalt 5%-ni SKP-st ja +844,5 mln € võrreldes 2025. aastaga. Siseministeerium jätkab investeerimist elanikkonnakaitsesse, kuid summat ei nimetata. Kahest osast on üks täidetud ja teine mitte, seega OSALISELT. |

## (b) Erakondadevahelised lahknevused

| Otsus või fakt | Kirjed | Leid |
|---|---|---|
| 944 OE (koolisport) | KESK-103 (PEAMINE ALGATAJA), ISA-036 (TOETAJA): mõlemad OSALISELT KOOSKÕLAS | Sidus. SDE hääletas samuti poolt (5), kuid SDE-l ei ole 60 minuti lubadust (SDE 914 OE on eraldi eelnõu). |
| 417 SE abielu riigilõiv | ISA-007 | Keskerakonna fraktsioon esitas ettepaneku nr 26 (jätta lõiv 30 eurole) ja hääletas selle poolt (4 poolt), kuid Keskerakonnal ei ole vastavat lubadust. Lahknevust ei ole. Pärast parandust on ISA-007 sidus ISA-039, ISA-054 ja EKRE-118-ga. |
| 427 SE lastega töötamise piirang | ISA-013 | EKRE esitas ettepanekud nr 5–6, kuid EKRE-l ei ole registri lubadust. Lahknevust ei ole. |
| Õe õpe ja residentuur | KESK-145, ISA-099 (OSALISELT TÄIDETUD); REF-111 (KONTROLLIMATU, õdede koolitustellimus) | Lubadused on lähedased, kuid mitte samad. REF-111 ei ole rühma B kirje, seega ei parandanud. Soovitus toimetajale: hinnata REF-111 samade ERR-i allikate põhjal (6.02.2024, 14.08.2025). |
| Tasuta eesti keele õpe | KESK-129, SDE-116 (mõlemad TÄHTAEG POLE SAABUNUD) | Sidus. |
| Tööandjapension | KESK-013, SDE-071 (TÄHTAEG POLE SAABUNUD) | Sidus. |
| Elanikkonnakaitse kulud | ISA-039, REF-136 (OSALISELT TÄIDETUD) | Sidus. EKRE-069 ja KESK-061 (0,5% SKP siht) on teistsuguse sisuga lubadused. |
| Haiglad, matusetoetus, orkester, biogaas, embargo | KESK-036, -040, -058, -089, ISA-044 | Teiste erakondade sama sisuga lubadusi ei leitud. |

Pärast parandust ei ole rühma B 9. vooru kirjetes ühtegi lahknevust teiste erakondadega.

## (c) Paranduste osakaal ja usaldusväärsus

| | Kirjeid | Osakaal |
|---|---|---|
| Kontrollitud (staatus, järjepidevus või roll muutus) | 19 | 100% |
| Parandatud kokku | 3 | 16% |
| sh hinnang muutus (ISA-007) | 1 | 5% |
| sh fakt või tekst parandatud, hinnang jäi (ISA-109, KESK-129) | 2 | 11% |
| Kinnitatud | 16 | 84% |
| sh märkusega toimetajale (KESK-036, KESK-089, ISA-103) | 3 | |

Staatuseid, rolle ega vastuolu liike ei muudetud. Uusi VASTUOLUS ega VASTUPIDISELT hinnanguid 9. voor rühmas B ei lisanud.

**Usaldusväärsus**

- **Faktiline alus on tugev.**
  - Kõik 7 kontrollitud hääletust, muudatusettepanekute numbrid, sisu, esitajad ja juhtivkomisjoni otsused vastasid esmaallikale.
  - Riigi Teataja sätted (§ 14, § 2, § 24 lg 1¹, § 338) vastasid kirjeldusele.
  - Väljamõeldud URL-e ega arve ei leitud.
  - Faktivigu oli üks (ISA-109: teise fraktsiooni arvud). Lisaks leidsin ühe üldistuse (KESK-129: Töötukassa muudatuse ulatus).
- **Hinnangute nõrk koht** oli ISA-007. 9. voor lõi uue rangema reegli (fraktsiooni mitteosalemine alandab hinnangut), mis ei ole kooskõlas BRIEF3 reegliga ega sama erakonna ISA-039 käsitlusega. Muud järjepidevuse hinnangud rakendasid kaudse ja osalise teo reeglit õigesti ja ühtlaselt (KESK-103, ISA-036, ISA-013, ISA-109).
- **Staatuste muutused** tuginevad enamasti vaikimisi tähtaja reeglile (TÄHTAEG POLE SAABUNUD, kui edasiminekut ei ole), mida on rakendatud õigesti. Piiripealsed on kolm kirjet:
  - KESK-036: säilitamise lubadus, TÄIDETUD hetkeseisu järgi;
  - ISA-103: piloot algas enne valimisi;
  - KESK-089: 1 TWh arv on pärit eelnõu tabelist.
  
  Need on toimetaja otsused, mitte vead.
- **Avaldamine:** rühma B 9. vooru kirjed sobivad avaldamiseks pärast `Zzzzzzz_fk5_B.json` rakendamist ning `apply_patches.py` ja koondskriptide käivitamist.
