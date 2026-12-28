# BRIEF_2027: 2027. aasta valimislubadused

Riigikogu valimised on 7. märtsil 2027. Andmete seis on 28. detsember 2026.
See juhend kehtib kõigile erakondadele ühtemoodi. Üldreeglid (neutraalsus, allikad,
sõnastus) tulevad failist `BRIEF.md`.

## 1. Erakonnad ja allikad

| Kood | Erakond | Mis on avaldatud |
|---|---|---|
| REF | Reformierakond | Programmi kavand, volikogu kinnitab 16.01.2027 |
| EKRE | EKRE | Volikogu avaldus 8.11.2026 programmi teesidega |
| KESK | Keskerakond | Terviklikku programmi ei ole. Dokumenteeritud kampaanialubadused |
| ISA | Isamaa | 15 punkti |
| SDE | SDE | Terviklikku programmi ei ole. Kaks poliitikadokumenti, teemalehed ja kõned |
| PAR | Parempoolsed | Põhiseisukohad, 12 peatükki |

Eesti 200 ei kandideeri (volikogu otsus 12.12.2026).

## 2. Mis on lubadus

- Üks lubadus on üks mõõdetav tulemus või üks konkreetne otsus.
- Jaga liitlause osadeks, kui osad saab täita eraldi. Ära jaga sama meetme üksikasju.
- Jäta välja: hinnangud teistele erakondadele, kirjeldused, loosungid ilma teota.
- Üldine siht ("toetame Ukrainat") on lubadus ainult siis, kui see on programmi eraldi punkt.
- Sama lubadus mitmes allikas on üks kirje. Põhiallikas on programm, teised lähevad välja `lisaallikad`.
- Kampaanialubadus loeb, kui erakond või selle esimees, peaministrikandidaat või volikogu ütleb,
  et erakond teeb selle ära, ja ütlus on tehtud pärast 1.01.2025. Üksikliikme arvamus ei loe.
- Ettepanek praegusele valitsusele või Riigikogule (eelnõu, muudatusettepanek, arupärimine, nõue) ei ole
  valimislubadus. See loeb ainult siis, kui erakond kordab seda oma valimismaterjalis: programm,
  poliitikadokument, teemaleht, volikogu avaldus, üldkogu kõne või esimehe või peaministrikandidaadi
  valimiskõne. Välja jäetud kirjed koos põhjusega on failis `data/2027/valjajaetud.json`.
- `tyyp` = `programm`, kui allikas on 2027. aasta programm, selle kavand või volikogu programmi teesid.
  Muidu `kampaania`.

## 3. Kirje väljad (`analuus/data/2027/<KOOD>.json`, JSON-massiiv)

- `id`: `<KOOD>27-001` ja edasi, allika järjekorras
- `erakond`: täisnimi nagu andmestikus
- `tyyp`: `programm` või `kampaania`
- `valdkond`: üks 32 valdkonnast (2023. aasta andmestiku nimekiri)
- `kokkuvote`, `kokkuvote_en`: üks lause oma sõnadega, kuni 200 märki. Mitte tsitaat. Arvud täpselt.
- `viide`: täpne asukoht (peatükk, punkt, lk või lõik)
- `allika_url`, `allika_kuupaev` (AAAA-KK-PP või null)
- `lisaallikad`: URL-ide massiiv
- `sihtvaartus`: arvuline siht tekstina või null
- `tahtaeg`: tekst (nt `2030`) või null
- `varem`: massiiv varasematest kordadest, uuem ees:
  - `aasta`: aasta, mil seda öeldi või tehti. 2022. aasta sügise avaldus on 2022, ka siis, kui see käis 2023. aasta valimiste kohta
  - `kus`: `programm` | `koalitsioonileping` | `eelnõu` | `avaldus` | `KOV programm` | `Euroopa programm`
  - `kirjeldus`, `kirjeldus_en`: üks lühike lause, mida tookord öeldi või tehti
  - `url`: kontrollitud link
  - `id2023`: 2023. aasta andmestiku ID või null
  - `seos`: `SAMA` (sama meede ja suund) | `SARNANE` (sama eesmärk, teine meede või ulatus, või ainult sama teema) | `VASTUPIDINE` (varem lubati vastupidist)
- `markus`: vajaduse korral, muidu null

Varasem kord peab olema SAMA erakonna oma ja enne 2027. aasta kampaaniat (2026. aasta eelnõu loeb,
kampaaniaallikas ise ei loe). Ära lisa vastet, mida sa ei näinud ise tekstis. Kui ei leidnud, jäta massiiv tühjaks.

## 4. Pimekodeerimine

Kodeerija näeb ainult lubaduse teksti, valdkonda, sihti ja tähtaega. Ta ei näe erakonda ega staatust.
Sama juhend kehtib 2023. ja 2027. aasta lubadustele.

- `liik` (vali esimene, mis sobib):
  1. `POHISEADUS`: vajab põhiseaduse muutmist, rahvusvahelist lepingut või Euroopa Liidu ühist otsust
  2. `HOIA`: olemasolev kord jääb või midagi jääb tegemata (ei tõsta, ei kehtesta, säilitab)
  3. `TARISTU`: suur ehitis või rajatis (tee, raudtee, haigla, elektrijaam)
  4. `TULEMUS`: ühiskonna näitaja, mida riik ei otsusta otse (palk, sündimus, hind, osakaal)
  5. `RAHA`: püsiv lisaraha, toetuse või palga tõus, maksu langetamine
  6. `SEADUS`: seaduse või määruse muudatus ilma suure püsikuluta (ka maksutõus)
  7. `TEGEVUS`: programm, kava, uuring, korraldus, teenuse arendus
  8. `HOIAK`: väärtus või toetusavaldus ilma mõõdetava teota
- `kulu` riigieelarvele aastas: 0 = null või hoiab kokku, 1 = alla 10 mln, 2 = 10 kuni 100 mln, 3 = üle 100 mln eurot
- `konkreetne`: 1, kui kõrvalseisja saab üheselt öelda, kas lubadus on täidetud. Muidu 0.
- `valissoltuvus`: 1, kui tulemus sõltub suurel määral välisriigist, EL-ist, NATO-st, turust või ettevõtete otsusest. Muidu 0.

## 5. Tõenäosus

Arvutab `scripts/lubadused2027.py`. Valem on kõigil erakondadel sama:

P = summa üle võimalike valitsuste: kaal × määr.

1. **Valitsuste kaalud.** Kolme küsitluse keskmine, juhuslik viga (standardhälve 3 protsendipunkti 25% toetuse
   juures), 5% künnis ja muudetud d'Hondti jagajad (n^0,9). Valimisi korratakse 20 000 korda. Loevad kõik
   vähemalt 51 kohaga valitsused, kus iga erakond on vajalik. Iga rikutud avalik välistus korrutab kaalu 0,25-ga.
   Küsitlused ja välistused on failis `data/2027/koalitsioon.json`.
2. **Määr.** Kaks logistilist mudelit (täielikult tehtud, vähemalt osaliselt tehtud) õpivad 805 hinnatud
   2023. aasta lubadusest. Tunnused: osa ajast valitsuses, `liik`, `kulu`, `konkreetne`, `valissoltuvus` ja
   tähtaeg pärast perioodi lõppu. Tunnused tulevad pimekodeerimisest (punkt 4). `POHISEADUS` loeb mudelis
   seadusena, sest selle liigi viis täidetud lubadust on ainult kaks sündmust.
3. **Sama lubadus mujal.** `data/2027/teemad2027.json` seob samad meetmed. Valitsuse määr kehtib, kui lubaja või
   sama lubaduse andnud partner on valitsuses ja ükski partner ei ole lubanud vastupidist. Kui kodeeringus on
   `pohiseadus: 1`, loevad ainult vähemalt 61 kohaga valitsused (3/5 häältest).
4. **Varasem tulemus.** Kui erakond oli 2023.-2026. aastal valitsuses (REF, SDE) ja lubas sama
   (`seos` = `SAMA`), on valitsuse määr (4 × mudel + tulemus) / 5. Tulemus on 1 (täidetud),
   0,5 (osaliselt), 0,25 (töös) või 0.
5. **Vahemik.** 200 korda uuesti valitud õppeandmed, välistuse kaal 0, 0,25 või 0,5 ja punkti 4 kaal 2, 4 või 8.
   Näitame 10. ja 90. protsentiili.

Kodeerimise kontroll: iga kodeerija sai teadmata 20 lubadust 2023. aastast. Kokku langes `liik` 72%
(kapa 0,64), `kulu` 85% (0,79), `konkreetne` 95% (0,90) ja `valissoltuvus` 88% (0,63) kirjetest (n = 60).

Kontroll: `python3 scripts/lubadused2027.py --kontroll`. Mudel eristab üksikuid lubadusi mõõdukalt
(AUC 0,64). Üldine tase on õige. Seepärast on protsent arvutuslik hinnang, mitte ennustus ühe lubaduse kohta.

### Faktikontroll

Sõltumatu agent kontrollis 28.12.2026 algallikast 62 kirjet: kõik 12 KESK kirjet ja 10 juhuslikku kirjet igalt teiselt
erakonnalt. Vigu oli neljas kirjes. Parandused ja aruanne: `qa/lubadused2027_kontroll.md`.
Ülejäänud 293 kirjet ei ole teine agent kontrollinud.

## 6. Uuendamine

1. Kontrolli `data/2027/erakonnad.json` allikaid. Lisa uued lubadused erakonna faili uue ID-ga.
2. Koosta uutele kirjetele pimekodeering ja lisa see faili `data/2027/kodeering2027.json`.
3. Lisa samad meetmed faili `data/2027/teemad2027.json`.
4. Uuenda küsitlused ja välistused failis `data/2027/koalitsioon.json` ja kuupäev `SEIS` skriptis.
5. Käivita `python3 scripts/lubadused2027.py` kaustast `analuus/`.
