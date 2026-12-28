# Faktikontroll: 2027. aasta lubadused

Kontrolli kuupäev: 28.12.2026. Andmefaile ei muudetud.

## Kokkuvõte

| Näitaja | Arv |
|---|---|
| Kontrollitud kirjeid | 62 |
| Korras | 58 |
| Veaga | 4 |
| Kontrollimata | 0 |

Valim on kõik 12 KESK kirjet ja 10 kirjet igalt teiselt erakonnalt (REF, EKRE, ISA, PAR, SDE).
Valik tehti käsuga `random.Random(7).sample(records, 10)`.
Iga kirje kohta kontrolliti kuni kahte varasemat mainimist.

Erakonniti on vead järgmised: KESK 0, REF 0, EKRE 1, ISA 2, PAR 0, SDE 1.

## Mis pärast kontrolli tehti (28.12.2026)

- Kõik neli viga on parandatud. Kirjel SDE27-042 jäi `sihtvaartus` samaks (9%), sest kokkuvõte ütleb nüüd „põhitoiduainete”.
- Kirjel ISA27-065 oli ka kolmas seos (2019. aasta programm) sama vigaga. Ka see on nüüd SARNANE.
- Kahtlased juhtumid KESK27-009, KESK27-002, EKRE27-017, SDE27-038 ja PAR27-010 on parandatud.
- Toimetaja luges läbi kõigi 241 seose SAMA kirjeldused. PAR27-005 sai kaks seost SARNANE.
- `aasta` tähendab nüüd alati aastat, mil asi öeldi. Seepärast muutus ka REF27-006 (REF-K03 on 16.11.2022).
- Kontrolliti kõigi seitsme Keskerakonna fraktsioonile omistatud eelnõu algatajat. Need on õiged.

## Vead

### 1. SDE27-042: käibemaksu määr on laiendatud kogu toidule

Väljad: `kokkuvote`, `kokkuvote_en`, `sihtvaartus`.

Kirjes on "Toiduainete käibemaks langetatakse 9%-ni".
Põhiallikas lubab toiduainete käibemaksu langetada, kuid 9% määra ei nimeta.
Lisaallikad seovad 9% määra ainult põhitoiduainetega.

Allikas (25.03.2026): "alandada toiduainete käibemaksu üheksale protsendile ning sedagi peamistes toidugruppides".

Ettepanek:

- `kokkuvote`: "Põhitoiduainete käibemaks langetatakse 9%-ni."
- `kokkuvote_en`: "Cut the VAT rate on basic foods to 9 percent."
- `sihtvaartus`: "põhitoiduainete käibemaks 9%"

Allikad:

- https://www.sotsid.ee/piret-hartman-jurgen-ligi-ei-pea-rumalaks-vaid-eestlasi-vaid-ka-pea-koiki-euroopa-riike/
- https://www.sotsid.ee/lauri-laanemets-pohitoiduainete-madalam-maksumaar-teenib-inimeste-paremat-toimetulekut/
- https://www.riigikogu.ee/tegevus/eelnoud/eelnou/3f0327de-e159-4b9b-a99d-facb25d3a2f7 (eelnõu 661 SE)

### 2. ISA27-042: varasema mainimise link ei toeta väidet

Väli: 2023. aasta `varem` kirje `url`.

Kirjeldus on "Seeder: kaitsekulud vajadusel üle 3% SKP-st".
Link viib 2023. aasta programmi PDF-i.
PDF-is ei ole Seederi ütlust ega 3% kaitsekulu.

Programm ütleb ainult: "suurendab kaitsekulutusi eesmärgiga viia riigi kaitsevõimekus vastavusse julgeolekukeskkonnaga".

Õige allikas (ERR, 21.01.2023): "vajadusel ka üle kolme protsendi SKP-st, milleks võib kasutada riigikaitselaenu".

Ettepanek `url`: https://www.err.ee/1608858020/isamaa-kinnitas-volikogul-valimisprogrammi

Sama linki kasutab ka kirje ISA-K01 failis `assets/data/lubadused.json`.

### 3. ISA27-065: kaks seost SAMA on ainult sama teema

Väljad: mõlema `varem` kirje `seos`.

Lubadus on parandada vaimse tervise teenuste kättesaadavust.

2023. aasta programm: "käsitleb vaimse tervise edendamist esmatähtsa ülesandena".
2019. aasta koalitsioonilepe: "vaimse tervise alaseks harimiseks, kogunevate probleemide ennetamiseks ja raviprotsessi õigeaegseks käivitamiseks".

Kumbki tekst ei luba sama konkreetset meedet.

Ettepanek: mõlemal `seos` = "SARNANE".

Allikad:

- https://isamaa.ee/iwp/wp-content/uploads/2023/01/Isamaa-PROGRAMM-RK2023-pikk-02.pdf
- https://isamaa.ee/iwp/wp-content/uploads/2019/04/Eesti-Keskerakonna-Eesti-Konservatiivse-Rahvaerakonna-ning-Isamaa-Erakonna-valitsusliidu-aluspoS%CC%A7himoS%CC%A7tted-2019-2023.pdf

### 4. EKRE27-002: 2024. aasta mainimine ei ole sama meede

Väli: 2024. aasta `varem` kirje `seos`.

Lubadus on toota odavat elektrit põlevkivist ja käivitada jaamad täisvõimsusel.
2024. aasta programm ütleb ainult: "Peame kaitsma Eesti põlevkivitööstust".

Ettepanek: `seos` = "SARNANE".

Allikas: https://ekre.ee/eesti-eest-euroopas-ekre-programm-euroopa-liidu-parlamendi-valimisteks-2024/

## Kahtlased juhtumid

Need ei ole arvatud vigade hulka.

- KESK27-009: kirjeldus nimetab eelnõu 872 SE "Keskerakonna fraktsiooni eelnõuks". Riigikogu lehel on algatajad üksikud saadikud, sealhulgas teistest erakondadest. Erakonna teatel andis fraktsioon eelnõu üle. Võimalik sõnastus: "Keskerakonna üle antud eelnõu 872 SE".
- KESK27-002: eelnõu 672 OE käsitleb põhitoidugruppe. Lubadus räägib kõigist toiduainetest. Seos SARNANE oleks täpsem.
- EKRE27-017: 2023. aasta lubadus tõsta peretoetusi on laiem kui lastetoetused. Seos SARNANE oleks täpsem.
- SDE27-038: ERR-i artikkel on 19.11.2022, kuid `aasta` on 2023. Teised `id2023` viitega kirjed kasutavad enamasti aastat 2023. EKRE27-008 kasutab aastat 2022. Toimetaja peab valima ühe reegli.
- PAR27-010: inglise tekstis on "referee". Sõna "reference" oleks selgem.

## Märkus

REF27-004, REF27-005, REF27-007 ja REF27-010 väli `allika_kuupaev` on tühi.
Nende lehtede metaandmetes on avaldamise kuupäev 11.12.2026.
Lehel nähtavat kuupäeva ei leidnud, seega ei ole see viga.
