# Sõltumatu faktikontroll 4, rühm A: 8. vooru muudatused (EKRE ja Keskerakond)

Kontrolli kuupäev: 14.12.2026. Kontrollija ei koostanud ühtegi kontrollitavat kirjet.

**Mida kontrolliti:** kõik 36 kirjet failidest `patch/Zzz_r8_EKRE.json` (18) ja `patch/Zzz_r8_KESK.json` (18). Lähtetekst on võetud failist `out/lubadused.json`, kus 8. voor on juba rakendatud.

**Väljund:** `patch/Zzzz_fk4_A.json`, milles on 15 patši. JSON on valideeritud, väljad kuuluvad hulka ALLOWED ja iga muudetud `pohjendus` lõpeb märkega „[Faktikontroll 4, 14.12.2026: …]“. Teisi faile ei muudetud.

**Kasutatud tööriistad:**
- Riigikogu API (curl):
  - 29 viidatud hääletust. Iga hääletuse fraktsioonide jaotuse arvutasin ise üksikhäältest.
  - Eelnõukirjed: 303, 306, 389 ja 1037 SE ning 279 OE.
  - Muudatusettepanekute failid:
    - 303 SE: loetelu (89 ettepanekut) ja 2 saadikute faili;
    - 306 SE: 21 EKRE saadikute faili ja Keskerakonna fraktsiooni fail;
    - 389 SE: loetelu;
    - Keskerakonna fraktsiooni failid 513, 737 ja 1037 SE kohta (sh III lugemise fail);
    - EKRE fraktsiooni 1037 SE fail ja selle lisa;
    - Isamaa 306 SE fail (võrdluseks).
  - Eelnõude tekstid: 76 SE, 282 OE ning 279 OE seletuskiri.
  - Stenogrammid: 10.09.2025 (668 SE), 18.02.2026 (696 SE) ja 22.04.2026 (785 SE).
- WebSearch: 0 päringut 5 lubatust.

## Kasutatud reeglid ja otsused

1. **Massiettepanekud (2023. a menetluse venitamine)**
   - **303 SE:** EKRE saadikud esitasid 89 ettepanekust 86. Hääletati ainult nr 1–61, öisel istungil 9.11.2023 (alates kella 03.00-st). Kõigil EKRE ettepanekute hääletustel oli fraktsiooni seisukoht „ei osalenud“: poolt hääletas 1–4 saadikut, üldjuhul ainult esitajad.
   - **306 SE:** EKRE saadikud esitasid 21 dokumendis üle 600 ettepaneku. Kuus dokumenti on peaaegu identsed (u 90 ettepanekut igaühes) ja nende summad erinevad 1000 euro kaupa. Näiteks rahvuskaaslaste programmi ettepanekud olid vahemikus 16 996 000 – 17 100 000 eurot ja Haapsalu raudtee ettepanekud 15, 16, 17 ja 19 mln eurot (H.-M. Helme eraldi failis 20 mln eurot). Teine lugemine seoti usaldusküsimusega ja ettepanekuid ei hääletatud.
   - **Otsus:** mõlemal juhul on tegu nõrga tõendiga ja järjepidevus saab olla kõige rohkem OSALISELT KOOSKÕLAS, kui muud tõendit ei ole.
2. **389 SE (2024)** ei olnud massiettepanek. EKRE fraktsioon esitas seal neli ettepanekut ja Isamaa kolm. Fraktsiooni enda lubadusepõhine ettepanek on tõend. Ettepaneku nr 4 poolt hääletas 6 EKRE liiget, 9 ei hääletanud.
3. **Keskerakonna eelarveettepanekud (306, 513, 737 ja 1037 SE)** ei olnud massiettepanekud.
   - Igaüks oli üks fraktsiooni dokument: 306 SE-le 30 ettepanekut, 513 SE-le 16, 737 SE-le 7 ja 1037 SE-le 9.
   - Keskerakond hääletas opositsiooni ettepanekute poolt (513 SE: 22 korda 30-st, 737 SE: 29 korda 32-st).
   - Koondeelnõu reegel neid ei välista, sest tegu on fraktsiooni sihtotstarbelise ettepanekuga.
4. **Osalise katvuse reegel.** Kasutasin sama reeglit, mida 8. voor rakendas EKRE kirjetele (EKRE-009, -069, -095, -102, -111) ja mis on kirjas faktikontrolli 2 põhimõtetes („eelnõu oleks lubadust täitnud vaid osaliselt“):
   - kui erakonna tegu kataks ainult osa lubadusest, annab see OSALISELT KOOSKÕLAS;
   - sama kehtib, kui tegu jääb kvantitatiivsest sihist kaugele alla või on kaudne.
   - 8. voor ei rakendanud seda reeglit Keskerakonna eelarveettepanekutele, kuigi kirjete enda tekst nimetas puuduvat osa. Need kirjed parandasin (vt b).

## (a) Kirjed

### EKRE

| ID | Tulemus | Põhjendus |
|---|---|---|
| EKRE-007 | kinnitatud | 1083 OE (17.11.2026): API järgi EKRE 7 poolt ja 2 ei hääletanud. Kaitseb ainult väikest osa üldisest suveräänsuslubadusest, seega OSALISELT on õige. |
| EKRE-009 | kinnitatud | 76 SE tekst on kontrollitud: V. Vooglaid kuulus algatamise ajal EKRE fraktsiooni. Eelnõu kriminaliseerib sundimise, ka töösuhte lõpetamisega ähvardamise. Tagasilükkamisel oli EKRE 13 vastu (3 puudus), mis vastab kirjele. 303 SE nr 89 ja 306 SE ettepanek (200 000 €) on massiettepanekud. Kuna 76 SE ei näe ette hüvitist, on OSALISELT õige. |
| EKRE-045 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. Ainus tõend on 303 SE nr 4, 5 ja 7 (poolt 2, ei hääletanud 12; summad vastavad) ning 306 SE rahvuskaaslaste ettepanekud. Kõik on massiettepanekud, mille poolt fraktsioon ei hääletanud (vt reegel 1). |
| EKRE-069 | kinnitatud | 306 SE ettepanekud on kontrollitud: Mart Helme 30 mln € (katteallikas arengukoostöö), R. Kokk 10 mln €, A. Frosch 5 mln € ja A. Poolamets 1 mln €. Massiettepanek ja summa jääb sihist kaugele alla, seega OSALISELT on maksimum ja kirje on õige. |
| EKRE-082 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. 303 SE nr 29 (5 mln €) on kontrollitud. Hääletusel oli 1 poolt ja 13 ei hääletanud. Tegu on massiettepanekuga ja muud tõendit ei ole. |
| EKRE-083 | kinnitatud | 662 SE: EKRE 3 poolt, 4 ei hääletanud, 3 puudus. 306 SE ettepanekud (30 mln ja 10 mln €) on kontrollitud. Massiettepanek, seega OSALISELT on maksimum ja kirje on õige. Rolli PEAMINE ALGATAJA jätsin, kuid see tugineb ainult massiettepanekule. |
| EKRE-085 | kinnitatud | 668 SE tagasilükkamine (10.09.2025): 7 poolt, kõik EKRE-st. Stenogrammis põhjendab A. Aller eelnõu tagasilükkamist kohalike omavalitsuste kriisiplaanide tööga ja valitsuse liiga laiade volitustega. Kirje on ühtlustatud ISA-055-ga. |
| EKRE-091 | kinnitatud, märkus | Hinnang on õige. Põhjenduse lõpulause („mitte elanikkonnakaitse eesmärgiga“) on üle võetud EKRE-085-st ega sobi peaministri volituste lubadusega. Kuna see ei ole faktiviga, ei parandanud ma seda. |
| EKRE-092 | kinnitatud | Sama tõend mis EKRE-085 puhul. 668 SE lõpphääletus: 3 vastu, 3 ei hääletanud, 3 puudus. |
| EKRE-087 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. 303 SE nr 30–45, 48–51 ja 54 on kontrollitud. Nr 45 hääletusel oli EKRE-st 4 poolt ja 11 puudus, nr 54 hääletusel 3 poolt ja 11 puudus. Massiettepanekud ning 335 SE lõpphääletusel EKRE ei osalenud. |
| EKRE-095 | kinnitatud | 678 OE (22:0, nõutav oli koosseisu häälteenamus): EKRE 7 poolt. Ühekordne lisa ei tõsta pensioni taset, seega OSALISELT. |
| EKRE-102 | kinnitatud | 619 OE: EKRE fraktsioon, 8 poolt, 2 ei hääletanud. Tegevus on kaudne ja osaline. |
| EKRE-108 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. 279 OE seletuskiri on kontrollitud: eelnõu sisu on ukrainakeelne õpe Eestis ja naasmine on üks põhjendus. Sõjajärgse naasmise toetamist eelnõu ette ei näe, seega on tegu kaudse teoga. Otsene seos on EKRE-109 lubadusega. Sama käsitlus on EKRE-009 ja EKRE-102 puhul. |
| EKRE-110 | kinnitatud | 282 OE tekst on kontrollitud: kõigi kaitse saajate ja taotlejate taustakontroll ning tervisekontroll. Eelnõu käsitleb lubaduse objekti otse. Kas kontroll on „täielik“, jääb ebamääraseks, seega jätsin KOOSKÕLAS. |
| EKRE-111 | kinnitatud | 282 OE punktid 4–6 on kontrollitud. |
| EKRE-112 | kinnitatud | 282 OE punkt 3: kaitset ei anta 18–60-aastastele meestele, kes ei tõenda õigust Ukrainast lahkuda. See on lubaduse tuum. Pikendamise keeldu eraldi ei ole, kuid kirje märgib selle ära. |
| EKRE-114 | kinnitatud | EKRE fraktsiooni 1037 SE ettepanekud on kontrollitud: −733 000 € pagulastoetusi, −29,335 mln € arengukoostööd ja humanitaarabi, −116,1 mln € Ukraina kaitseabi ja −10 mln € sissemakseid. Mart Helme 306 SE ettepaneku katteallikas oli arengukoostöö. Tegevus on kahesuunaline, seega OSALISELT. |
| EKRE-118 | **parandatud (tekst)** | Hinnang KOOSKÕLAS jääb, sest 389 SE nr 4 (115 mln €) on fraktsiooni enda lubadusepõhine ettepanek ja see ei ole massiettepanek. Parandused tekstis: (1) 389 SE katteallikas oli kulurida „Raudteetransporditaristu arendamine ja korrashoid“, mitte nimeliselt Rail Baltic; (2) 303 SE ettepanekute (nr 68 ja 78) katteallikas oli reserv ja neid ei hääletatud; (3) Rail Balticu arvel olid ainult 306 SE massiettepanekud. |

### Keskerakond

| ID | Tulemus | Põhjendus |
|---|---|---|
| KESK-007 | kinnitatud | 509 SE: Keskerakond 4 poolt, 2 vastu, 1 ei hääletanud. Vastuolu on kaudne ja tuleb koondeelnõust, seega OSALISELT. Roll TOETAJA vastab andmestiku tavale (roll kirjeldab hääletust). |
| KESK-037 | kinnitatud | 306 SE ja 513 SE: +100 mln € Tervisekassale ravijärjekordade lühendamiseks. Ettepanek on lubadusega otseselt sama. |
| KESK-038 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. 306 SE ettepaneku selgituse järgi on vaja vähemalt 30 mln € hooldereformi elluviimiseks. Omaosaluse lage ettepanek ei käsitle. Tekstist eemaldasin ettepanekus puuduva sõnastuse „omaosaluse vähendamise“. |
| KESK-039 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. 30 mln € on väike osa 2%-st SKP-st (u 0,8 mld €) ja SKP-sihti ei algatatud. Ühtlustatud EKRE-069-ga. |
| KESK-046 | kinnitatud, tõend täpsustatud | 785 SE II lugemise katkestamise ettepaneku esitasid stenogrammi järgi ühiselt Keskerakonna, Isamaa, SDE ja EKRE fraktsioon (P. Ernits Keskerakonna nimel). Keskerakond oli 4 poolt, 3 puudus. Hinnang on sidus SDE-117 ja ISA-087-ga. |
| KESK-072 | kinnitatud | 306 SE (+4 mln €), 513 SE (+46 mln €; selgitus: „peab olema jätkuvalt kõigile tasuta“) ja 737 SE (+50 mln €). Ettepanekud käsitlevad lubadust otse. |
| KESK-073 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. 306 SE: +50 mln € teehoidu Jõhvi–Narva lõigu ja Via Baltica jaoks, Tallinna–Tartu maanteed ei nimetata. Ühtlustatud REF-037 ja EKRE-111-ga. |
| KESK-075 | kinnitatud | 306 SE ja 513 SE: 34 mln € Turba–Risti lõigule („Rohuküla raudtee projektiga jätkamine“). Ettepanek käsitleb lubatud tegevust otse. |
| KESK-079 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. Ettepanek oli üks Narva üürielamu (9,8 mln €) toetusfondi kaudu, mitte programmi jätkamine eri piirkondades. Kirje tekst ise nimetas seda osaliseks. |
| KESK-080 | **parandatud (tekst)** | Hinnang jääb. Hääletuste arvud parandatud: kõigil neljal tagasilükkamisel (133, 151, 155 ja 181 SE) oli Keskerakond 10 vastu, mitte „8–10“. |
| KESK-095 | kinnitatud | 306 SE: +2,5 mln € Team Estoniale. Märkus: hilisematel eelarvetel sama ettepanekut ei tehtud. |
| KESK-096 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. 20 mln € jalgpallihallidele kolmes piirkonnas, mitte igasse maakonda. |
| KESK-097 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. +1 mln € treenerite toetusmeetmele ei loo seost õpetaja alammääraga. Ühtlustatud EKRE-095-ga. |
| KESK-101 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. Faktikontroll 3 jättis kirje tõendamata, sest palgaseost ei olnud. Uus tõend (sama +1 mln € mis KESK-097-l) ei loo palgaseost ega puuduta huvikooliõpetajaid. See ei ole piisav „selge uus tõend“ täielikuks kooskõlaks. Faktikontrolli 3 märkus jääb alles. |
| KESK-102 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. 1037 SE: +20 mln € EIS-i rakendusuuringutele. See on väike osa 2% sihi saavutamiseks puuduvast u 0,8%-st SKP-st (u 0,3 mld €). Ühtlustatud EKRE-069-ga. |
| KESK-119 | **parandatud** | KOOSKÕLAS → OSALISELT KOOSKÕLAS. 513 SE ja 737 SE taotlesid tasuta maakonnaliinide taastamist ning kvaliteedi ja kättesaadavuse parandamist. Maakondadevahelist tasuta sõitu ettepanekud ei nimeta. |
| KESK-120 | kinnitatud | 1037 SE: +40 mln € korterelamute rekonstrueerimise toetuseks (I ja III lugemise failid). Lubaduse tuum on toetuste jätkamine. Ettepanek ei piiritle toetust väljaspool suuri linnu, kuid hõlmab ka neid. |
| KESK-154 | kinnitatud | 696 SE lõpphääletus: Keskerakond 5 vastu. II lugemise katkestamine: 5 poolt. Stenogrammi (18.02.2026) järgi pidas L. Laats kehtivat reklaami- ja erakondade reklaamiregulatsiooni piisavaks ning kritiseeris platvormide poliitreklaami keelde. Tegu on kaudse vastuoluga, millel on esitatud põhjus, seega OSALISELT. |

**Viidete kontroll:**
- **Hääletused:** kõigi 29 viidatud hääletuse fraktsioonide arvud vastasid API üksikhäältele, välja arvatud KESK-080 „8–10“.
- **KESK-102 ja KESK-120 dokumendiviide** `api/documents/9cf87335-…` andis esimesel päringul vastuse „not found“, kordusel aga HTTP 200. Dokument on 1037 SE ettepanekute nimekirjas viitega 1-1/15-1037/10 ja viide on ehtne.
- Väljamõeldud viiteid ei leitud.

## (b) Erakondadevahelised ja vooru sisesed lahknevused

| Otsus või tõendi liik | Kirjed | Leid ja tegevus |
|---|---|---|
| Eelarveettepanek, mis jääb lubatud SKP-määrast kaugele alla | EKRE-069 (OSALISELT) ja KESK-039, KESK-102 (KOOSKÕLAS) | Lahknevus. Parandasin Keskerakonna kirjed OSALISELT KOOSKÕLAS hinnanguks. Sidus on ka REF-034 (OSALISELT). |
| Tegu katab ainult osa mitmeosalisest lubadusest | EKRE-009, -102, -111 (OSALISELT) ja KESK-073, -079, -096, -119 (KOOSKÕLAS, kuigi tekst nimetas puuduvat osa) | Lahknevus. Keskerakonna kirjed parandatud. KESK-073 on nüüd sidus ka REF-037-ga (2+2 maanteed, OSALISELT). |
| Samasuunaline raha ilma lubatud taseme või seoseta | EKRE-095 (OSALISELT) ja KESK-097, -101 (KOOSKÕLAS) | Lahknevus, Keskerakonna kirjed parandatud. |
| 303 ja 306 SE massiettepanekud | EKRE-069, -083 (OSALISELT) ja EKRE-045, -082, -087 (KOOSKÕLAS) | Vooru sisene lahknevus, kolm EKRE kirjet parandatud. |
| 306 SE fraktsiooni ettepanekud | ISA-039 ja ISA-054 (KOOSKÕLAS) | Ei ole lahknevus. Isamaa 306 SE fail on üks 13 ettepanekuga fraktsiooni dokument, mitte massiettepanek. |
| Haapsalu–Rohuküla raudtee | EKRE-118 ja KESK-075 (KOOSKÕLAS, oma ettepanekud), E200-109 (OSALISELT, VASTANE) | Sidus. |
| 785 SE | KESK-046, SDE-117, ISA-087 ja EKRE-044 (KOOSKÕLAS, VASTANE) | Sidus. Keskerakond ja SDE ei osalenud lõpphääletusel, kuid esitasid ühiselt katkestamise ettepaneku. |
| 668 SE | EKRE-085, -091, -092 ja ISA-055 (OSALISELT, VASTANE) | Sidus. |
| 678 OE | EKRE-095 (OSALISELT), EKRE-097 (13. pension, KOOSKÕLAS), KESK-017 (5 SE, KOOSKÕLAS) | Sidus, sest lubaduste sisu on erinev. |
| 279 ja 619 OE | EKRE-108 (nüüd OSALISELT) ja EKRE-109 (KOOSKÕLAS); EKRE-102 (OSALISELT) ja EKRE-103, EKRE-K04 (KOOSKÕLAS) | Sidus: otsene ja kaudne seos on eristatud. |

**Teistele rühmadele (ei parandatud):** KESK-095 ja KESK-120 jätsin KOOSKÕLAS, sest ettepanek vastab lubaduse tuumale. Kui toimetaja rakendab ajalist katvust rangemalt (Team Estonia ettepanek ainult ühel aastal), võib kaaluda OSALISELT hinnangut.

## (c) Paranduste osakaal ja usaldusväärsus

| Rühm | Kirjeid | Patšitud | Hinnang muutus | Ainult tekst |
|---|---|---|---|---|
| EKRE | 18 | 5 (28%) | 4 (EKRE-045, -082, -087, -108) | 1 (EKRE-118) |
| Keskerakond | 18 | 10 (56%) | 9 (KESK-038, -039, -073, -079, -096, -097, -101, -102, -119) | 1 (KESK-080) |
| **Kokku** | **36** | **15 (42%)** | **13 (36%)** | **2** |

- Kõik hinnangumuutused on suunaga KOOSKÕLAS → OSALISELT KOOSKÕLAS.
- Rolle, staatuseid ja vastuolu liike ei muudetud.
- 21 kirjet kinnitati.

**Usaldusväärsuse hinnang:**

- **Faktiline alus on tugev.**
  - Kõik viidatud hääletused, muudatusettepanekute numbrid, summad, esitajad ja kuupäevad vastasid esmaallikale.
  - Stenogrammide tsitaadid on parafraseeritud õigesti.
  - Leidsin kaks tekstiviga: KESK-080 hääletuste arv ning EKRE-118 Rail Balticu omistamine 389 SE ettepanekule.
- **Nõrk koht on hinnangute rangus ja ebaühtlus.**
  - 8. voor rakendas osalise katvuse reeglit EKRE kirjetele, kuid mitte Keskerakonna eelarveettepanekutele. Üheksas Keskerakonna kirjes nimetas põhjendus ise puuduvat osa („kõiki maakondi ei katnud“, „palgaseost ei loonud“, „SKP-sihti ei algatatud“), kuid hinnang oli siiski KOOSKÕLAS.
  - EKRE 2023. a massiettepanekuid käsitleti kolmes kirjes täisväärtusliku tõendina, kuigi samu 306 SE ettepanekuid hinnati teistes EKRE kirjetes OSALISELT.
- **Pärast parandusi** tuginevad kõik 36 kirjet lubadusepõhisele tõendile ja sama tõendi liiki hinnatakse mõlemal erakonnal ühtemoodi.
- **Avaldamine:** kirjed sobivad avaldamiseks pärast `Zzzz_fk4_A.json` rakendamist. Patšid jõuavad koondfaili alles pärast `apply_patches.py` ja koondskriptide käivitamist; mina neid ei käivitanud.
