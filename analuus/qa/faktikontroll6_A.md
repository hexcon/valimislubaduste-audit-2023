# Sõltumatu faktikontroll 6, rühm A: 10. vooru muudatused (REF, EKRE, E200, SDE)

Kontrolli kuupäev: 14.12.2026. Kontrollija ei koostanud ühtegi kontrollitavat kirjet.

**Ulatus.** Failides `patch/Zzzzzzzzz_r10_A.json` (24 patši) ja `patch/Zzzzzzzzz_r10_C.json` (19 patši) muutus 19 kirjel staatus, järjepidevus või roll: REF 4, EKRE 7, E200 1 ja SDE 7. Kõik 19 kirjet on kontrollitud. Ülejäänud 24 patši muutsid ainult teksti (kirjed jäid KONTROLLIMATU) ega kuulunud kontrolli alla. Muutuse tuvastasin nii: rakendasin kõik varasemad patšid failile `data/v1` ilma 10. vooruta (oma töökaustas /tmp) ja võrdlesin tulemust failiga `out/lubadused.json`. Kõigi 43 patši väljad vastavad failile `out/lubadused.json`.

Ainsana muutus 10. voorus järjepidevus ja roll kirjel SDE-086. Kõigil teistel muutus ainult staatus (KONTROLLIMATU → TÄHTAEG POLE SAABUNUD 13, → OSALISELT TÄIDETUD 5, → ELLUVIIMISEL 1).

**Väljund.** `patch/Zzzzzzzzzz_fk6_A.json`, 3 patši (REF-086, SDE-083, SDE-086). JSON on valideeritud, väljad kuuluvad ALLOWED-hulka ja iga muudetud `pohjendus` lõpeb märkega „[Faktikontroll 6, 14.12.2026: …]“. Hinnanguid (staatus, järjepidevus, roll) ei muudetud. Teisi faile ei muudetud ja `apply_patches.py`-d ma ei käivitanud.

**Meetod.**
- **Riigikogu API (curl):**
  - hääletused 610 SE tagasilükkamine (14.05.2025) ja 831 SE lõpphääletus (18.05.2026); fraktsioonide jaotuse arvutasin ise üksikhäältest;
  - 831 SE vastuvõetud tekst (§-d 19, 78, 79 ja VSS § 61⁵) ja seletuskiri (§ 79) ning 282 OE tekst;
  - 14.05.2025 täiskogu istungi stenogramm (`/api/steno/verbatims`), 610 SE esimene lugemine.
- **Riigi Teataja (curl):** Natura 2000 erametsatoetuse määrus nr 78 (RT I, 22.03.2023, 15 ja RT I, 02.08.2025, 14) ning muutmismäärus nr 87 (RT I, 27.12.2024, 30).
- **WebFetch, 22 lehte:** kõik 10. vooru lisatud allikad: Eurostat env_wasfw; Civitta KEKK-i lõpparuanne; ENMAK 2035; fin.ee ÜKP vaheülevaade (lk 37–40); TAIE 2024. a tulemusaruanne; Kaitseministeeriumi kaitsetööstuspoliitika; Sõjateadlane 25 (2025); agri.ee ühistranspordireformi kontseptsioon; industry.enefit.com; ERR-i artiklid 1609545769, 1609904143, 1609267686, 1608950605, 1610191213, 1609389700, 1610071852, 1610214247, 1609349919, 1610149276 ja 1610085571.
- **WebSearch:** 1 päring 5 lubatust (kas 831 SE § 79 lg 2 90/180 päeva reegel kehtis juba varem). Tulemust see ei andnud.

## Rakendatud otsused

1. **SDE-086 ja 610 SE.** Tagasilükkamise hääletusel oli „poolt“ hääl tagasilükkamise poolt.
   - SDE fraktsioon oli üks kolmest ettepaneku esitajast (koos Isamaa ja EKRE-ga). API järgi hääletas SDE 6 poolt ja 3 ei hääletanud.
   - Stenogrammi järgi ütles T. Maran SDE fraktsiooni nimel, et piirangud on maaomanikule ebaõiglus, mis tuleb hüvitada. Seni, kuni eelnõus ei ole kirjas, kuidas see hüvitatakse, ei saa SDE eelnõu heaks kiita.
   - Hääletus on seega lubadusega **kooskõlas** ja selle põhjus on otse lubaduse sisu. 8. vooru märkus „põhjust fraktsiooni nimel ei esitatud“ (fail `Zzz_r8_SDE.json`) oli vale.
   - Hinnang OSALISELT KOOSKÕLAS jääb, sest erakonna enda ministri määrus nr 87 katab lubadusest ainult osa: raiemahu vähendamise eraldi hüvitist ei ole. Määrus sisaldab ka vähendavaid sätteid: alla 0,30 ha lappidele kuni 60 €/ha ja KIK-i laiendatud õigus vähendada madalamaid määrasid. Sama struktuuriga on ISA-109 (osaline oma tegu ja sama tagasilükkamisettepanek), mille hinnang on samuti OSALISELT KOOSKÕLAS.
   - Roll KAASALGATAJA jääb. Määruse allkirjastas SDE minister Hartman (ametis kuni 11.03.2025), kuid lisaraha taotles Reformierakonna kliimaminister (ERR 29.08.2024).
2. **831 SE ja EKRE-110/111.** EKRE vastuhääl (9 vastu) on koondeelnõule, mis võtab üle kogu EL-i rände- ja varjupaigapaketi. Koondeelnõu reegli järgi see ei tõenda vastuseisu üksikule sättele, seega on 10. vooru otsus järjepidevust mitte muuta õige.
3. **Staatus TÄHTAEG POLE SAABUNUD** on kinnitatud kõigil 13 kirjel, kus vaikimisi tähtaeg (märts 2027) ei ole möödas, tulemust ei ole ja ametlikku loobumist ei leitud. Kahes kirjes on alus nõrgem (EKRE-093, REF-117; vt märkused).

## (a) Kirjed

### Reformierakond

| ID | Tulemus | Põhjendus |
|---|---|---|
| REF-086 | **parandatud (fakt)** | TÄHTAEG POLE SAABUNUD on kinnitatud: eraldi vesinikustrateegiat ega vesinikuoru liikmesust ei leitud; ERR 8.01.2026 kinnitab ENMAK 2035 vastuvõtmist. Viga: kirje järgi on vesiniku teekaart ENMAK-i tabelis 4 meede „alates 2027“. Tegelikult on see taastuvgaaside meetme tegevus, mille rea tähtaeg on 2035, ja algusaastat tabelis ei ole. Lisaks nimetatakse koda.ee faili tekstis eelnõuks. |
| REF-098 | kinnitatud | ERR 9.12.2024 (T. Viik): kõrghariduse kulud olid 2012. a 1,4% SKP-st, 2021. a u 1% ja stsenaariumi järgi alates 2027. a alla 1,1%. Rektorite hinnangul on vaja 1,5%. Siht ei ole saavutatud, tähtaeg ei ole möödas ja ametlikku loobumist ei ole. Kirje on sidus KESK-053-ga (TÄHTAEG POLE SAABUNUD). |
| REF-117 | kinnitatud, märkusega | Civitta aruanne (veebruar 2026) on kontrollitud: 61 omavalitsusel on KEKK ja 18-l ei ole; u 80% kavadest koostati 2022–2023; protsendid (KOHAK 92%, põhialused 75%, REKK 66%) vastavad. Märkus: riigi elukeskkonna arengukava ei ole ja suur osa kavadest koostati enne valimisi või nende paiku. OSALISELT TÄIDETUD on piiripealne, vt (c). |
| REF-118 | kinnitatud | Eurostat env_wasfw vastab: 2022 180 747 t, 2023 180 140 t, 2024 138 789 t; kodumajapidamised 107 334 → 66 087 t. Täitmisprotsent 69,6 on õigesti arvutatud. Mõõtmise muutuse hoiatus on kirjas. |

### EKRE

| ID | Tulemus | Põhjendus |
|---|---|---|
| EKRE-014 | kinnitatud | ERR 29.02.2024: Swedbanki asi lõpetati, sest eelkuritegu ei õnnestunud tõendada. ERR 17.04.2023: Danske asjas esitati süüdistus kuuele inimesele pärast ligi viieaastast uurimist, mis on menetluse jätk. Uuesti algatamist ei leitud. |
| EKRE-029 | kinnitatud | ERR 10.11.2026: Eestis on ainult kolm ööpäevaringset valveapteeki, väikestes asulates on apteeke suletud ja apteegiautomaadid jõustuksid 1.03.2027. |
| EKRE-072 | kinnitatud | Sõjateadlane 25 (2025), T. Schvak: pärast 2021. a otsust jäi tegevteenistusse ainult peakaplan ja teenistus toetub reservkaplanitele. Taastamist ei mainita. Artikkel on ajalooline ja nüüdisolukord on selle sissejuhatuses. |
| EKRE-080 | kinnitatud | Kaitsetööstuspoliitika 2024–2030: koostöökomitees (lk 8) ei ole Siseministeeriumi ega ülikoole; testimisvõrgustik on lk 12 ja 16; kaitsetööstusfond lk 14. Neljapoolset arendusplatvormi ei ole. |
| EKRE-093 | kinnitatud, märkusega | ERR 6.07.2024: FMF-i summad (140,5 / 38 / 47,3 mln USD) ja BSI summad (225 / 228 mln USD kolme riigi peale) vastavad. Lubaduse tegu (taotlemine) ei ole avalikest allikatest kontrollitav. Hinnang tugineb saadud abi mahule, seega on usaldusväärsus „madal“ õige. |
| EKRE-110 | kinnitatud | 831 SE vastuvõetud tekst: § 19 lg 9 (taustakontroll määruse 2024/1356 alusel), § 78 lg 1 p 4 ja VSS § 61⁵ on olemas. Lõpphääletus API järgi: 53 poolt, 20 vastu; EKRE 9 vastu. Kõigi saabujate ühetaolist kontrolli seadus ette ei näe, seega OSALISELT. |
| EKRE-111 | kinnitatud, märkusega | 831 SE § 79 lg 2 (üle 90 päeva eemal 180 päeva jooksul) ja seletuskiri on kontrollitud. Tööle asumise nõuet ei ole. Seletuskiri ei ütle, kas reegel on uus. Ka mina ei suutnud kontrollida, kas see kehtis enne 2023. aastat (kirje märgib selle). |

### Eesti 200

| ID | Tulemus | Põhjendus |
|---|---|---|
| E200-113 | kinnitatud | fin.ee vaheülevaade (märts 2025), regionaalse arengu peatükk: kohustustest 68%; 39% mitme asukoha või digiprojektid; maakonnaga seotud projektidest u 46% (636 mln €) Harjumaale ning 27% Ida-Virumaale ja 27% teistele; Ühtekuuluvusfondist 73% (388 mln €) Harjumaale. Väljaspool Harjumaad on 54%, siht 66,7%. |

### SDE

| ID | Tulemus | Põhjendus |
|---|---|---|
| SDE-010 | kinnitatud | TAIE 2024. a tulemusaruanne (21.05.2025): alates 2022. a II poolest u 92 mln € ja 145 otsust, rakendusuuringute alategevustes u 85 mln €. Siht 300 mln € ei ole saavutatud. |
| SDE-014 | kinnitatud, märkusega | Kontseptsioon (01.2026): nõudetranspordi laiapõhjaline juurutamine on eesmärk, rahastusmudel on välja töötamata ja regionaalsete liinide väljumised on vähenenud. ERR 7.07.2026: rütmilist sõiduplaani raha puudumise tõttu ei tule ja analüüs on tehtud pooles Eestis. Märkus vt (b). |
| SDE-039 | kinnitatud | ERR 26.07.2026 (E. Viilma, arvamuslugu): tugispetsialistidel ei ole riiklikult tagatud palgafondi. Usaldusväärsus „keskmine“ on põhjendatud. |
| SDE-081 | kinnitatud | ERR 3.12.2026: kokku u 67 mln € (36 mln € ülekoormustulust, 31 mln € eelarvest); elektri võrgutasu 100% kuni 300 kWh kuus, gaasi võrgutasu 100% kuni 2500 kWh kuus, kaugküte 80% üle 110 €/MWh; arvetel alates jaanuarist 2027; vaja on Konkurentsiameti kinnitust. Puiduküttest ega energia hinnast juttu ei ole. ELLUVIIMISEL on õige. |
| SDE-083 | **parandatud (fakt)** | TÄHTAEG POLE SAABUNUD on kinnitatud: hakkepuitu kasutatakse jätkuvalt ja lõpetamise kuupäeva ei ole. Viga: kirjes toodud kogused (474 561, 461 624 ja 388 845 t) on ainult Eesti päritolu hakkepuit. Lisaks on Läti päritolu hakkepuit: 2024. a 9 371 t ja 2025. a 1 782 t. |
| SDE-086 | **parandatud (tõend lisatud)** | Määrus nr 87 (RT I, 27.12.2024, 30, allkirjastas Hartman) on kontrollitud: määr 134 → 160 €/ha. Lisaks lisati punktid 6–8 (alla 0,30 ha lapid kuni 60 €/ha) ja KIK-i vähendamisõigus laienes. Lisatud on 610 SE tagasilükkamise hääletus koos põhjendusega (vt otsus 1). Hinnangud OSALISELT TÄIDETUD, OSALISELT KOOSKÕLAS ja KAASALGATAJA jäävad. |
| SDE-089 | kinnitatud, märkusega | ERR 23.05.2024 (tulumaksu jaotuse muudatus, minister Hartman) ja ERR 26.09.2026 (toetusfondi liitmine) ei maini maakonnakeskuste lisarahastust. Seletuskiri on avatud peegelsaidilt adr-docs.karlerss.com (vt faktikontroll 2, punkt d). Hinnang tugineb sellele, et tõendit ei leitud, seega on usaldusväärsus „keskmine“ õige. |

## (b) Erakondadevahelised lahknevused

| Otsus või lubadus | Kirjed | Leid |
|---|---|---|
| Kaitseväe kaplaniteenistuse taastamine (sama lubadus) | EKRE-072 (TÄHTAEG POLE SAABUNUD), KESK-108 (KONTROLLIMATU, „Kontrollimata:“) | **Lahknevus.** Fakt on sama: tegevteenistusse jäi peakaplan ja taastamist ei ole. EKRE-072 on õige, sest sellele lisati 10. voorus Sõjateadlane 2025. KESK-108 ei kuulu minu rühma ega 10. vooru A/C-faili, seega ma seda ei muutnud. Soovitus: KESK-108 → TÄHTAEG POLE SAABUNUD sama allika põhjal. |
| 610 SE tagasilükkamine (Isamaa, SDE ja EKRE ühine ettepanek) | SDE-086 ja ISA-109 (mõlemad OSALISELT TÄIDETUD ja OSALISELT KOOSKÕLAS) | Hinnangud on sidusad. ISA-109-st puudub 610 SE hääletus (Isamaa 6 poolt, 2 ei hääletanud; A. Metsoja rääkis fraktsiooni nimel maaomaniku kuludest). Soovitus rühmale B või toimetajale: lisada tõend, hinnang ei muutu. EKRE-l sama sisuga lubadust ei leitud. |
| 894 AE ja kõrghariduse 1,5% SKP-st | REF-098, KESK-053 (mõlemad TÄHTAEG POLE SAABUNUD ja OSALISELT KOOSKÕLAS) | Sidus. |
| 831 SE lõpphääletus | EKRE-110 ja EKRE-111 (EKRE vastu, järjepidevust ei muudetud) | Sidus koondeelnõu reegliga. Isamaa hääletas samuti vastu (5 vastu), kuid tal ei ole sama sisuga lubadust. |
| Nõudepõhine ühistransport | SDE-014 (TÄHTAEG POLE SAABUNUD), E200-167 (OSALISELT TÄIDETUD) | Ei ole otsene lahknevus, sest lubaduste ulatus erineb. E200: nõudetransport käivitatakse maapiirkondades. SDE: liinide tihendamine ja nõudetransport kogu Eestis. Riigikontrolli järelaudit (13.10.2025, kirjes E200-167) näitab, et nõudeliinide osakaal on maakonniti 5–91%. SDE-014 lause „nõudetransporti üleriigiliselt kättesaadavaks tehtud ei ole“ peab paika, kuid toimetaja võiks lisada auditi andmed. Kuna liinivõrku ei ole tihendatud, jätsin staatuse muutmata. |
| 737 SE ettepanek nr 24 | SDE-014, E200-166 (OSALISELT KOOSKÕLAS) | Sidus (toimetaja ühtlustus jääb). |

Ühtegi lahknevust, kus 10. vooru kirje oleks teistest erinev, ei leitud.

## (c) Paranduste osakaal ja usaldusväärsus

| Rühm | Kontrollitud | Patšitud | Hinnang muutus | Ainult fakt või tekst |
|---|---|---|---|---|
| REF | 4 | 1 (REF-086) | 0 | 1 |
| EKRE | 7 | 0 | 0 | 0 |
| E200 | 1 | 0 | 0 | 0 |
| SDE | 7 | 2 (SDE-083, SDE-086) | 0 | 2 |
| **Kokku** | **19** | **3 (16%)** | **0 (0%)** | **3** |

**Hinnang.**
- **Faktiline alus on hea.** Kõigis 19 kirjes viidatud allikad on olemas ja toetavad arve: Eurostat, Civitta, fin.ee, TAIE, ERR-i artiklid, Riigi Teataja määrused, 831 SE tekst ning 831 SE ja 610 SE hääletus. Väljamõeldud URL-e ega arve ei leitud. Leitud kolm viga on väikesed: vale aasta (REF-086), päritoluriikide summa (SDE-083) ja määruse sisu puudulik kirjeldus (SDE-086).
- **10. vooru nõrgim koht** oli SDE-086 järjepidevuse muutus, mis tehti ilma 610 SE hääletust arvestamata. Lisatud tõend toetab lubadust, seega hinnang ei halvene, kuid 8. vooru väide, et põhjust ei esitatud, oli vale.
- **Piiripealsed hinnangud** (ei ole vead, otsustab toimetaja):
  1. **REF-117 OSALISELT TÄIDETUD.** Lubaduse uus osa, riigi elukeskkonna arengukava, puudub. Omavalitsuste kavad on enamasti koostatud 2022–2023 EL-i rahaga, osaliselt enne valimisi. Rangema lugemise korral oleks hinnang TÄHTAEG POLE SAABUNUD.
  2. **EKRE-093.** Taotlemise fakti ei saa kontrollida. Hinnang TÄHTAEG POLE SAABUNUD tugineb saadud abi mahule, seega on usaldusväärsus madal.
  3. **EKRE-111.** Ei ole teada, kas 90/180 päeva reegel kehtis juba enne 2023. aastat. Kui kehtis, oleks see osa ENNE VALIMISI TÄIDETUD.
  4. **SDE-089** tugineb peegelsaidi dokumendile.
- **Avaldamiseks sobivus:** 10. vooru A- ja C-faili staatusemuutused sobivad avaldamiseks pärast selle patši rakendamist.
