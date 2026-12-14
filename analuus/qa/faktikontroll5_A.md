# Sõltumatu faktikontroll 5, rühm A: 9. vooru muudatused (REF, EKRE, E200, SDE)

Kontrolli kuupäev: 14.12.2026. Kontrollija ei koostanud ühtegi kontrollitavat kirjet.

**Ulatus.** Failides `patch/Zzzzzz_r9_A.json` (24 patši) ja `patch/Zzzzzz_r9_C.json` (26 patši) muutus 21 kirjel staatus, järjepidevus või roll: REF 10, EKRE 3, E200 2 ja SDE 6. Need 21 kirjet on kõik kontrollitud. Ülejäänud 29 patši muutsid ainult teksti ega kuulunud kontrolli alla. Muutuse tuvastasin nii: rakendasin kõik varasemad patšid failile `data/v1` ilma 9. vooruta ja võrdlesin tulemust failiga `out/lubadused.json`. Kõigi 50 patši väljad vastavad failile `out/lubadused.json`.

**Väljund.** `patch/Zzzzzzz_fk5_A.json` sisaldab 2 patši. JSON on valideeritud, väljad kuuluvad ALLOWED-hulka ja staatus on lubatud väärtus. Faili nimi järjestub pärast `Zzzzzz_r9_*` faile. `apply_patches.py`-d ma ei käivitanud.

**Meetod.**
- **Hääletused.** Avasin Riigikogu API-st 14 viidatud hääletust ja arvutasin fraktsioonide jaotuse ise üksikhäältest: 260, 509, 830, 612 (tagasilükkamine, lõpphääletus, ettepanekud nr 3 ja 4), 668 (tagasilükkamine, lõpphääletus), 431 OE (ettepanekud nr 1 ja 3), 430, 657 ja 456 SE. 657 SE ettepanekute nr 10, 11, 21 ja 22 jaotust kontrollisin failist `rk_muud_haaletused.json`.
- **Eelnõude tekstid.**
  - 509 SE: algtekst (RAM-24-0915) ja vastuvõetud tekst.
  - 668 SE: vastuvõetud tekst (§-d 77–80, 162 ja 286) ning presidendi otsus nr 741.
  - 612 SE: II lugemise muudatusettepanekute loetelu ja vastuvõetud tekst (§ 20).
  - 431 OE: II lugemise muudatusettepanekute loetelu. Ettepaneku nr 3 esitajate fraktsiooni kontrollisin hääletuse liikmeandmetest.
  - 657 SE: vastuvõetud tekst.
- **Riigi Teataja.** Põhikooli riiklik õppekava (RT I, 23.12.2025, 6; muudatus RT I, 08.03.2023, 1) ja HTM määrus (RT I, 15.01.2026, 1).
- **WebFetch.** Avasin 23 allikat:
  - Euroopa sotsiaalõiguste komitee 2021. a järeldused;
  - Sotsiaalministeeriumi vähitõrje vahehindamine;
  - TalTechi turbaanalüüs;
  - PRIA SK_26_2023 ja PRIA 2023. a määrus (ei puudutanud kirjet);
  - Baltic Times;
  - Rektorite Nõukogu aruanne;
  - Elektrilevi;
  - 15 ERR-i artiklit.
- **WebSearch.** 2 päringut 5 lubatust: PRIA toetuskord ja rahvapensioni määr 2026.

## (a) Kirjete kaupa

| ID | Muutus 9. voorus | Tulemus | Põhjendus |
|---|---|---|---|
| REF-055 | KONTROLLIMATU → TÄHTAEG POLE SAABUNUD | kinnitatud | Võrdlustase 40% mediaanist (382 €) ja rahvapension 221,63 € vastavad komitee 2021. a järeldustele (not in conformity). Vaesuspiir 893 € vastab ERR-ile (24.11.2026). Rahvapension 414,1 € alates 1.04.2026 vastab ERR-ile (12.03.2026). Siht ei ole saavutatud ja tähtaeg ei ole möödas. |
| REF-095 | KONTROLLIMATU → TÄIDETUD; TÕENDAMATA → KOOSKÕLAS, PEAMINE ALGATAJA | kinnitatud | TuMS § 32 lg 2 ja § 48 lg 5 ning 5⁵ muudatused on juba 509 SE algtekstis (Rahandusministeerium, minister Ligi, REF). Vastuvõetud seaduse § 3 järgi jõustus muudatus 1.01.2025. REF 28 poolt. Sätted on konkreetsed ja kuuluvad erakonna ministri eelnõusse, seega koondeelnõu reegel hinnangut ei välista. |
| REF-099 | KONTROLLIMATU → OSALISELT TÄIDETUD | kinnitatud | ERR 2.10.2025: lävend jääb statistikaks ja järeleksameid ei tehta. ERR 12.03.2026: lävend kaotatakse 2026. a kevadest. 830 SE: REF 37 poolt. OSALISELT on piiripealne, kuid kaitstav hinnang. |
| REF-100 | KONTROLLIMATU → OSALISELT TÄIDETUD | kinnitatud | Määruses RT I, 15.01.2026, 1 on summad 985 € ja 591 €. ERR 16.10.2022: 1,5-kordne palk alates 2023/2024. ERR 7.01.2026: toetust said üle 1500 haridustöötaja. |
| REF-101 | KONTROLLIMATU → ENNE VALIMISI TÄIDETUD | kinnitatud | § 15 lg 3³ võeti vastu 23.02.2023 (RT I, 08.03.2023, 1) ja see jõustus 11.03.2023. Hinnang vastab pretsedentidele, kus otsus tehti enne valimisi ja see jõustus hiljem: KESK-022, SDE-138, E200-143. Ministeeriumi juhtis Isamaa minister, seega jääb TÕENDAMATA õigeks. |
| REF-105 | KONTROLLIMATU → TÄHTAEG POLE SAABUNUD | kinnitatud | ERR 21.11.2024 käsitleb ainult spordi sihtkapitali rahastusallikat. Eelnõude registris (146, 338, 793, 823, 984, 1106 SE) spordirajatiste süsteemi ei ole. |
| REF-113 | KONTROLLIMATU → ELLUVIIMISEL | kinnitatud | SM-i vahehindamine: pilootprojekt algas 2024 PERH-is ja TÜK-is, teenus on tervishoiuteenuste loetelus alates 1.01.2025 ja üleriigilist võrgustikku ei ole. Palliatiivravi voodikohti on u 30 (siht 100) ja hospiitsi kohti üle 50 (siht 80). |
| REF-121 | KONTROLLIMATU → ELLUVIIMISEL; TÕENDAMATA → OSALISELT KOOSKÕLAS, PEAMINE ALGATAJA | kinnitatud | Analüüsi tellis Kliimaministeerium ja tegi TalTech (juuni–detsember 2024). Tehti 31 intervjuud, sh 6 turbatootja ja 5 teadlasega. Ajahorisont on 2030/2040, mitte 2050, ja poliitikadokumenti ei ole. Ministrid Michal ja Alender kuuluvad Reformierakonda. ERR 17.12.2025: kaevandamistasu tõus aastatel 2027–2036. |
| REF-122 | KONTROLLIMATU → OSALISELT TÄIDETUD; TÕENDAMATA → OSALISELT KOOSKÕLAS, PEAMINE ALGATAJA | kinnitatud | 612 SE (KLIM-24-0810, minister Sutt). Tagasilükkamisel REF 32 vastu, lõpphääletusel REF 34 poolt. Isamaa ettepanekud nr 11 ja 12 („arvestada täielikult“) ning § 20 lg 1 tekst on kontrollitud. ERR 16.01.2026: 911 ha, 10,2 mln € ja järjekorras üle 460 kinnisasja. Sidus ISA-109-ga. |
| REF-126 | KONTROLLIMATU → TÄIDETUD; TÕENDAMATA → KOOSKÕLAS, PEAMINE ALGATAJA | **parandatud** | TÄIDETUD → ENNE VALIMISI TÄIDETUD. 10 mln € oli juba 2023. a riigieelarves, mis kehtis valimiste ajal (Baltic Times 6.10.2022, Kruuse rahanduskomisjonis). PRIA seletuskirja järgi on raha 2023. a eelarvest ja riigiabi teatis esitati 3.03.2023. Lubadus anti jaanuaris 2023, kui eraldis oli juba otsustatud. Sama vooru REF-101 ja varasemad E200-143 (2022. a sügisel otsustatud rahastus, kehtis 2023. aastast), KESK-022 ning SDE-138 on hinnatud ENNE VALIMISI TÄIDETUD. Järjepidevuse (KOOSKÕLAS) ja rolli jätsin, sest valimiseelne tegu on loetud ka ISA-K06, ISA-134 ja REF-091 puhul. |
| EKRE-126 | KONTROLLIMATU → TÄIDETUD; TÕENDAMATA → OSALISELT KOOSKÕLAS, VASTANE | kinnitatud | 668 SE vastuvõetud tekst sisaldab §-e 77–80 (sundkasutus ja sundvõõrandamine) ja § 162 (õiglane hüvitis). § 286 lg 1 järgi jõustus seadus 1.10.2026 ja need sätted ei ole erandite hulgas. President kuulutas seaduse välja 16.06.2026. Tagasilükkamisel EKRE 7 poolt, lõpphääletusel 3 vastu, 3 ei hääletanud ja 3 puudus. Hinnang on sidus EKRE-085, -091 ja -092 ning ISA-055-ga. |
| EKRE-028 | KONTROLLIMATU → TÄHTAEG POLE SAABUNUD | kinnitatud | ERR 25.11.2026 (Mikko): Tallinnas võõrutusravi ei ole, Viljandis on 7 kohta ja uusi keskusi ei nimetata. |
| EKRE-035 | KONTROLLIMATU → TÄHTAEG POLE SAABUNUD | kinnitatud | Põhikooli õppekava terviktekstis (RT I, 23.12.2025, 6) kultuuriloo õppeainet ei ole. Gümnaasiumi õppekava jäi kontrollimata, kuid see hinnangut ei muuda. |
| E200-103 | TÕENDAMATA → KOOSKÕLAS (TOETAJA) | kinnitatud | 430 SE: E200 11 poolt. 657 SE: E200 12 poolt, 1 ei hääletanud. 657 SE ettepanekute nr 11, 21 ja 22 poolt ning nr 10 vastu. Mõlemad on Reformierakonna ministri valitsuse eelnõud, seega on roll TOETAJA õige. 657 SE ei sea lubadusest madalamat sihti, nii et osalise katvuse reegel (vt REF-118) ei kohaldu. Sidus E200-147, REF-067 ja REF-116-ga. |
| E200-015 | KONTROLLIMATU → TÄHTAEG POLE SAABUNUD | kinnitatud, **tekst parandatud** | Hinnang on ERR-i (3.09.2026 ja 25.05.2024) põhjal õige. Toendusmaterjali esimene lause („sõltumatut tõendit ei õnnestunud avada“) oli vananenud ja kirjega vastuolus, selle eemaldasin. ERR ei ütle, millal või kes lõpetas litsentsitasude hüvitamise (hüvitis oli COVID-aegne), seega ei saa seda Eesti 200 ministri teoks lugeda ja TÕENDAMATA jääb. |
| SDE-076 | TÕENDAMATA → OSALISELT KOOSKÕLAS, PEAMINE ALGATAJA | kinnitatud | 612 SE loetelu: nr 3 esitas SDE fraktsioon üksi, nr 4 esitasid eraldi SDE ja Isamaa. Hääletustel SDE 7 poolt (13:50) ja 8 poolt (15:47). Ettepanekud on kaudsed ega käsitle 30% sihti, seega OSALISELT. Sidus REF-063-ga. |
| SDE-140 | TÕENDAMATA → KOOSKÕLAS, KAASALGATAJA | kinnitatud, märkus | 431 OE: nr 1 (Maastik) SDE 8 poolt (27:42), nr 3 SDE 8 poolt (27:40), lõpphääletusel SDE 8 vastu. Ettepaneku nr 3 esitajate seas oli 7 SDE fraktsiooni liiget. Kirjes on nimetatud 6, R. Kaljulaid puudub, kuid sõnastus „sh“ ei ole väär. Nr 3 esitajate seas oli ka Eesti 200 liikmeid, kuid E200 fraktsioon jagunes (5 poolt, 5 vastu), seega sellest järeldust ei tee. |
| SDE-079 | KONTROLLIMATU → TÄHTAEG POLE SAABUNUD | kinnitatud | Elektrilevi lehe järgi määratakse liitumistasu pakkumises ja võrgu tugevdamise kulud tasub liituja. ERR 18.11.2026 annab näited 689 € ja 72 000 €. Kirje sõnastus „15 kW-lt 25 kW-le“ on artikli põhjal ebatäpne (72 000 € oli taotletud 10 kW müügivõimsuse hind), kuid see hinnangut ei mõjuta. |
| SDE-087 | KONTROLLIMATU → TÄHTAEG POLE SAABUNUD; TÕENDAMATA → OSALISELT KOOSKÕLAS, TOETAJA, koalitsioonikompromiss | kinnitatud | ERR 29.05.2024: koalitsioon leppis kokku lisadividendides, peamiselt RMK-lt (Võrklaev). 456 SE kokkuvõte nimetab dividendide suurendamist meetmena. 456 SE: SDE 6 poolt, 3 puudus. **Otsus:** OSALISELT jääb. Põhjused: lisaeelarve on koondeelnõu, ja SDE ei hääletanud ühegi ettepaneku vastu, mis oleks dividendid metsakaitsesse suunanud. See eristab juhtumit E200-078 ja E200-109 VASTUOLUS-hinnangust, kus lükati tagasi lubadust otse täitev eelnõu või ettepanek. |
| SDE-046 | KONTROLLIMATU → TÄHTAEG POLE SAABUNUD | kinnitatud | Rektorite Nõukogu aruanne: palgatõus 10% (2023) ja 13% (2024); 30% doktorikraadiga lektoritest saab õpetajate keskmisest madalamat põhipalka (magistrikraadiga 54%). |
| SDE-057 | KONTROLLIMATU → TÄHTAEG POLE SAABUNUD | kinnitatud | ERR 25.06.2026 (K. Mäesepp): nõutava ujumisoskuse saavutab umbes pool õpilastest, liidu siht on 90%. |

## (b) Erakondadevahelised lahknevused

| Otsus või tulemus | Kirjed | Leid ja tegevus |
|---|---|---|
| Valimiste eel otsustatud ja hiljem jõustunud või rakendatud tulemus | REF-126 (TÄIDETUD), REF-101, E200-143, KESK-022, SDE-138 (ENNE VALIMISI) | **Lahknevus, REF-126 parandatud.** |
| Palliatiivravi võrgustik üle Eesti | REF-113 (ELLUVIIMISEL), ISA-102 (KONTROLLIMATU, „Ebamäärane lubadus“) | **Lahknevus, ei parandatud.** ISA-102 ei ole 9. vooru kirje ja REF-113 hinnang on õige. Toimetajale: sama SM-i vahehindamise põhjal võiks ISA-102 olla ELLUVIIMISEL. |
| 612 SE (looduskaitse) | REF-122 ja ISA-109 (OSALISELT, PEAMINE ALGATAJA); SDE-076 ja REF-063 (OSALISELT, 30% siht) | Sidus. |
| 668 SE | EKRE-126, -085, -091, -092, ISA-055 (OSALISELT, VASTANE) | Sidus. Erinev staatus (TÄIDETUD või ELLUVIIMISEL) tuleneb lubaduste erinevast sisust. |
| 430 ja 657 SE | E200-103, E200-147 (KOOSKÕLAS, TOETAJA), REF-067, REF-116 (KOOSKÕLAS, PEAMINE ALGATAJA) | Sidus. |
| 431 OE ettepanekud nr 1 ja 3 | SDE-140 (KOOSKÕLAS); KESK ja Isamaa samuti poolt; E200 jagunenud | Sama sisuga lubadust teistel erakondadel ei ole. KESK-082 ja ISA-076 käsitlevad põlevkivi. |
| 509 SE | REF-095 (KOOSKÕLAS), EKRE-024, SDE-006 | Lubaduste sisu on erinev (400 või 800 euro piir). SDE poolthääl 509 SE-le on koondeelnõu reegli järgi tõendina kasutamata, mis on õige. |
| 456 SE | SDE-087 | Teistel erakondadel RMK dividendide lubadust ei ole. |

## (c) Paranduste osakaal ja usaldusväärsus

| | Kirjeid | Osakaal |
|---|---|---|
| Kontrollitud | 21 | 100% |
| Parandatud kokku | 2 | 10% |
| sh hinnang muutus (REF-126 staatus) | 1 | 5% |
| sh ainult tekst (E200-015) | 1 | 5% |
| Kinnitatud | 19 | 90% |

Kokku 2 patši: REF 1, E200 1, EKRE 0, SDE 0. Järjepidevuse ja rolli hinnanguid ma ei muutnud.

**Usaldusväärsus**

- **Faktiline alus on tugev.**
  - Kõigi 14 viidatud hääletuse fraktsioonide jaotus vastas API üksikhäältele.
  - Eelnõude numbrid, algatajad, muudatusettepanekute numbrid ja esitajad ning seadusesätted vastasid esmaallikatele (509, 612, 668, 657 SE, 431 OE, RT).
  - Kõik avatud artiklid toetasid kirjetes esitatud fakte.
  - Väljamõeldud URL-e ega arve ei leitud.
  - Väikesed ebatäpsused, mis hinnangut ei mõjuta: SDE-079 (võimsuse kirjeldus) ja SDE-140 (SDE esitajate loetelu ei ole täielik).
- **Reeglite rakendamine on üldiselt õige.**
  - Koondeelnõu reeglit on õigesti kasutatud (REF-095, SDE-087).
  - Põhjendusega hääletus annab OSALISELT (EKRE-126).
  - Osalise katvuse reeglit on rakendatud SDE-076, REF-121 ja REF-122 puhul.
  - Massiettepanekute reegel neid kirjeid ei puuduta.
- **Nõrk koht** on valimiseelsete otsuste käsitlus. Sama voor hindas REF-101 kui ENNE VALIMISI TÄIDETUD, kuid REF-126 kui TÄIDETUD.
- **Piiripealsed, kuid kaitstavad hinnangud,** mida ma ei muutnud: REF-099 (OSALISELT vs TÄIDETUD), SDE-087 (OSALISELT vs VASTUOLUS) ja E200-103 (KOOSKÕLAS: meetmed sihi suunas, kuid ilma 70% sihita).
- **Kokkuvõttes** sobivad need 21 kirjet pärast `Zzzzzzz_fk5_A.json` rakendamist avaldamiseks.
