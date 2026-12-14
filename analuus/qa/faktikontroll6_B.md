# Faktikontroll 6, rühm B: 10. vooru muudatused (Keskerakond, Isamaa; KESK, ISA, E200 ja SDE jäägid)

Kontrolli kuupäev: 14.12.2026. Kontrollija ei koostanud ühtegi kontrollitavat kirjet.

**Ulatus:** failid `patch/Zzzzzzzzz_r10_B.json` (25 patši) ja `patch/Zzzzzzzzz_r10_D.json` (10 patši). Taastasin 10. vooru eelse seisu: rakendasin `data/v1` failidele kõik patšid enne 10. vooru, samas järjekorras nagu `apply_patches.py`. Seejärel võrdlesin seda `out/lubadused.json`-iga.
- Staatus muutus 18 kirjel: B-failis 15, D-failis 3.
- Järjepidevus ega roll ei muutunud ühelgi kirjel.
- Ülejäänud 17 kirjel muutusid ainult märkused, need jäid kontrollist välja.
- Kõigi 35 patši tekst vastab `out/lubadused.json`-ile.

**Väljund:** `patch/Zzzzzzzzzz_fk6_B.json`, 1 patš (SDE-105, ühtluse parandus). JSON on valideeritud ja väljad kuuluvad hulka ALLOWED. Fail järjestub pärast `Zzzzzzzzz_r10_*` faile. `apply_patches.py`-d ma ei käivitanud.

**Kontrolli meetod:**
- **Riigi Teataja (public-api blob-html):** avasin 8 viidatud akti ja otsisin neist asjakohaseid sätteid: 109012026025, 102082025014, 122032023015, 104122024010, 112052026042, 116012026006, 128062024006 ja 120062026006. Lisaks avasin KVTS-i muudatused 127012023001 ja 107032023007.
- **Riigikogu API:** avasin 4 viidatud hääletust (894 AE, 612 SE, 437 SE ja 335 SE) ja arvutasin fraktsioonide jaotuse ise üksikhäältest. Kõik kirjetes toodud arvud klappisid.
- **WebFetch (13 allikat):**
  - TÜ haldusleping 2026–2028;
  - Kaitseministeeriumi programm 2025–2028;
  - ERR 1608890510, 1609577053, 1609879543, 1609091600 ja 1609976820;
  - e-residentsuse teabebaasi artikkel;
  - Riigikontrolli „Hooldereform“ ja IT-kulude ülevaade;
  - laste toitlustamise määruse seletuskiri;
  - Rektorite Nõukogu 11.11.2025 aruanne.
- **WebSearch:** 2 päringut 5 lubatust (kaevandamise taluvustasu, ajateenijate juhilubade hüvitis).

## Kasutatud reeglid

- **Koondeelnõu reegel.** Ükski 18 staatusemuutusest ei tugine eelarve- ega koondeelnõu hääletusele. Hääletusi kasutati ainult järjepidevuse tausta kirjeldamiseks ja need jäid muutmata.
- **Massiettepanekud.** Ükski muudatus ei tugine muudatusettepanekutele. ISA-109 kirjes nimetatud Isamaa 612 SE ettepanekud (nr 8, 11, 12, 22, 39) ei ole takistamise eesmärgil esitatud massettepanekud. Järjepidevuse hinnangut (OSALISELT KOOSKÕLAS) ei muudetud ja see kinnitati juba faktikontrollis 5.
- **Mitmeosaline lubadus.** Kui üks osa on tõendatult täidetud ja teine tõendamata, on hinnang OSALISELT TÄIDETUD. Nii hindas 10. voor KESK-106 kirjet ja sama reeglit rakendasin ka SDE-105 kirjele.
- **Vaikimisi tähtaeg.** Kui tähtaeg on märts 2027, tulemus puudub ja erakond pole lubadusest loobunud, on hinnang TÄHTAEG POLE SAABUNUD.
  - ISA-111: valitsus (Kliimaministeerium) loobus looduskaitsealuse maa vahetamisest, kuid Isamaa ise lubadusest ei loobunud.
  - E200-022: minister K. Kallase ütlus (ERR 7.09.2023), et raha arutatakse igal eelarveaastal uuesti, ei ole lubadusest loobumine.

## (a) Kirjed

| ID | Tulemus | Põhjus |
|---|---|---|
| ISA-024 | kinnitatud | OSALISELT TÄIDETUD. TÜ halduslepingu p 3.2.2 kohustab tagama eestikeelse õppe kahel esimesel astmel ja p 3.3.2 piirab tegevustoetuse kasutamist ingliskeelseks bakalaureuseõppeks. Eestikeelse õppe sihtrahastust lepingus ei ole (p 4). Tulemusrahastamise määruses (RT I, 09.01.2026, 25) keelenäitajat ei ole. Märkus: määruse see redaktsioon kehtis kuni 18.07.2026, uuemat redaktsiooni ei avatud. Hinnang sellest ei sõltu. |
| ISA-023 | kinnitatud | ELLUVIIMISEL. TÜ halduslepingu p 3.2.6 sõnastus on „tagab“ (vähemalt 50% doktoriõppe lõpetajatest oskab eesti keelt vähemalt B2-tasemel), kirje nimetab seda eesmärgiks. Kohustus toetab hinnangut veelgi. Tulemuse andmeid pole. |
| ISA-048 | kinnitatud | TÄIDETUD. Kaitseministeeriumi programmi 2025–2028 tabel 3 annab 55,2 / 58,2 / 60,0 mln eurot (2024–2026). ERR 19.02.2023 järgi oli eraldis 2023. aastal 50 mln (2022: 48,5 mln). Märkus: `tegelik_vaartus` 58,2 on 2025. a kavandatud summa, märge viitab väärtusele 55,2. Ebatäpsus, mitte viga. |
| ISA-109 | kinnitatud | OSALISELT TÄIDETUD. Määruse nr 78 § 3 lg 1 järgi oli toetus 134 €/ha (RT I, 22.03.2023, 15) ja alates 1.01.2025 on see 160 €/ha (RT I, 27.12.2024, 30). Madalam määr jäi kuni 60 €/ha. 612 SE hääletus klapib: Isamaa 7 ei hääletanud, 1 puudus. |
| ISA-110 | kinnitatud | TÄHTAEG POLE SAABUNUD. Määruse nr 60 seletuskirjas ei ole mahenõuet ja kohaliku toidu eelistamine on soovitus („võimaluse korral“). |
| ISA-111 | kinnitatud | TÄHTAEG POLE SAABUNUD. KAHOS (vastu võetud 6.06.2018) § 22 lg 1 p 3 ja § 24 lubavad vahetust ainult läbirääkimiste teel. Uut õigust asendusmaale ei ole loodud. |
| ISA-113 | kinnitatud | TÄHTAEG POLE SAABUNUD. Kehtivas maapõueseaduses (RT I, 12.05.2026, 42) ei esine sõna „taluvustasu“. Otsing leidis ainult kaevandamisõiguse tasu tõstmise kavad. |
| ISA-117 | kinnitatud | ENNE VALIMISI TÄIDETUD. Määrus nr 84 on vastu võetud 8.10.2014. § 4 lg 3: kuni 7 töötajat, käive kuni 1 mln eurot, vähemalt 5 loomühikut. § 5 lg 1: kuni 100% asenduskuludest puhkuse ja haiguse ajal. § 5 lg 4: kuni 140 eurot päevas. |
| ISA-119 | kinnitatud | TÄHTAEG POLE SAABUNUD. Määruse nr 38 § 2 lg 2 järgi taotletakse kaarti Keskkonnaametist või e-kanalist ja § 4 lg 1 järgi antakse kaardid ajalises järjekorras. Elukohapõhist eelisõigust ei ole. Muudatused 7.07.2023 ja 20.06.2024 on olemas. |
| ISA-121 | kinnitatud | TÄHTAEG POLE SAABUNUD. Riigikontrolli 22.09.2025 ülevaate järgi rahuldati IT-vajadused umbes poolde mahtu ja baasrahastuse mehhanismi ei mainita. Märkus: lause „puudujääki kaeti lisaeelarvetega“ on veidi liiga tugev, sest allika järgi lisati raha, kuid puudus jäi alles. Hinnang ei muutu. |
| ISA-123 | kinnitatud | OSALISELT TÄIDETUD. ERR 15.01.2025: alates 2025. aastast hüvitatakse tasandusfondi kaudu, saamata tulu on u 6 mln eurot ja riik katab u 3 mln. 437 SE hääletus (Isamaa 6 vastu, 2 puudus) klapib. |
| ISA-104 | kinnitatud | TÄHTAEG POLE SAABUNUD. Riigikontrolli „Hooldereform“ (27.01.2025 / 3.02.2025): rahastamisreeglite muudatused puudutavad „eranditult hooldekoduteenust“, kliendi osa langes 78%-lt 61%-ni ja koduteenuse saajate arv kasvas 2023. aastal u 5%. Koduteenuse omaosaluse ülempiiri allikas ei maini. |
| ISA-094 | kinnitatud | TÄHTAEG POLE SAABUNUD. ERR 25.03.2026 kirjeldab nõudeid, mis jõustuvad 1.05.2026. Patsiendilepingut ega terviseplaani nõuetes ei ole. |
| KESK-106 | kinnitatud | OSALISELT TÄIDETUD. Kasutab sama programmi tabelit 3 kui ISA-048. Võrdset kohtlemist ei ole tõendatud. 335 SE hääletus (KESK 4 poolt, 2 puudus) klapib. |
| KESK-138 | kinnitatud | TÄHTAEG POLE SAABUNUD. Spordiseaduses (RT I, 20.06.2026, 6) on § 10¹ sportlasestipendium alles. § 10⁵ sportlasetoetus eeldab lepingut ja vähemalt alampalga suurust tasu, kuid see säte pärineb 2020. aastast ja stipendiume ei asendanud. |
| SDE-108 | kinnitatud | OSALISELT TÄIDETUD. Teabebaasi (uuendatud 13.11.2026) järgi hüvitatakse kuni 150 € ja 265 €, kui ettevõte registreeritakse enne 31.12.2026. Hüvitis eeldab ettevõtte registreerimist. Toimetajale: algatus käivitus enne valimisi (6.04.2022) ja seda on hiljem pikendatud. Hinnang „ENNE VALIMISI TÄIDETUD (osaliselt)“ oleks samuti põhjendatav. 10. vooru valik ei ole viga. |
| KESK-051 | kinnitatud | TÄHTAEG POLE SAABUNUD. ERR 8.12.2025 järgi on ajateenijate 1000-eurone hüvitis makstud alates 1.04.2023, saajaid on 4421. Koolilõpetajate toetust ei ole. Märkus: kirje väide, et hüvitis võeti vastu enne valimisi, jäi kinnitamata. Kaks avatud KVTS-i muudatust (vastu võetud 11.01.2023 ja 15.02.2023, mõlemad jõustusid 1.04.2023) seda sätet ei sisalda. Hinnang sellest ei sõltu. |
| E200-022 | kinnitatud | TÄHTAEG POLE SAABUNUD. RN-i 11.11.2025 aruanne viitab ainult rahastuskokkuleppele 2023–2026 (valitsus ja ülikoolid) ja erakondadeülest kokkulepet ei maini. ERR 7.09.2023 kinnitab ministri ütlust. 894 AE hääletus klapib: E200 10 poolt, 2 ei hääletanud. |

**Kokku:** 18 kinnitatud, 0 parandatud.

## (b) Erakondadevahelised lahknevused

1. **SDE-105 ja ISA-048 / KESK-106 – parandatud.**
   - SDE lubas tõsta Kaitseliidu rahastust ja palgataset. 10. voor (C-fail, ainult märkused) jättis kirje hinnanguks KONTROLLIMATU, kuigi B-rühm leidis samal päeval Kaitseministeeriumi programmi tabeli 3 (50 → 55,2 → 58,2 → 60,0 mln eurot).
   - Lahknevuse põhjustab 10. vooru kirje SDE-105. Kuna kirje kuulub C-faili, kontrollib seda ka C-rühm.
   - Parandus: staatuseks OSALISELT TÄIDETUD (rahastus kasvas, palgatase on tõendamata), samuti nagu KESK-106 puhul. Eemaldasin eesliite „Kontrollimata:“. Järjepidevus ja roll jäid muutmata.
   - Kui C-rühma faktikontroll seda kirjet samuti parandab, tuleb üks patš kõrvale jätta.
2. **E200-022 ja REF-098 / KESK-053 (894 AE) – ainult märkus.**
   - REF-098 ja KESK-053 kirjetes annab 894 AE poolthääl või kaasalgatamine tulemuse OSALISELT KOOSKÕLAS.
   - E200-022 kirjes on sama poolthääl (10 poolt) kirjas, kuid järjepidevus on TÕENDAMATA.
   - Lubadused on erinevad: REF-098 ja KESK-053 lubavad 1,5% SKP-st, E200-022 erakondadeülest rahastamiskokkulepet. 894 AE ei ole rahastamiskokkulepe.
   - 10. voor järjepidevust ei muutnud, nagu BRIEF10 nõuab. Toimetaja võib kaaluda hinnangut OSALISELT KOOSKÕLAS, kuid tegu ei ole selge veaga.
3. **Lahknevust ei leitud:**
   - ISA-110 ja REF-124: REF-124 on rahastuslubadus, ISA-110 üleminekukohustus.
   - ISA-104 ja SDE-070: mõlemad TÄHTAEG POLE SAABUNUD.
   - ISA-024 ja EKRE-040: EKRE lubas täielikku üleminekut, ISA eestikeelse õppe tagamist.
   - ISA-117 ja SDE-106: SDE-106 käsitleb asendusteenistust ajateenistuse asemel, mitte talusid.
   - ISA-109 ja ISA-123: teistel erakondadel vastavat lubadust ei ole.

## (c) Paranduste osakaal ja usaldusväärsus

- Kontrollitud kirjeid on 18 ja parandatud 0 (0%). Lisaks tegin ühe ühtluse paranduse kirjele väljaspool rühma (SDE-105). Patše on kokku 1.
- **Faktiline alus on tugev.**
  - Kõik 8 Riigi Teataja akti, 4 hääletust ja 13 veebiallikat vastasid kirjetele. Väljamõeldud allikaid, arve ega sätteid ei leitud.
  - Ebatäpsusi on kolm: ISA-023 kirjes on „eesmärk“ allikas „tagab“, ISA-048 `tegelik_vaartus` on kavandatud summa ja ISA-121 lauses „kaeti“ on liiga tugev sõna. Neist ükski hinnangut ei muuda.
  - KESK-051 kirje väide hüvitise vastuvõtmise kohta enne valimisi jäi kinnitamata.
- **Reegleid on rakendatud järjekindlalt.**
  - Vaikimisi tähtaja reeglit (TÄHTAEG POLE SAABUNUD) ja mitmeosalise lubaduse käsitlust (OSALISELT TÄIDETUD) on kasutatud ühtemoodi.
  - Ühtegi uut VASTUPIDISELT ega VASTUOLUS hinnangut 10. voor ei lisanud.
- **Nõrk koht on katvus.** Mitu hinnangut tugineb ühele asutusele või lepingule, näiteks ISA-024 ja ISA-023 ainult Tartu Ülikooli lepingule. Seetõttu on usaldusväärsus „keskmine“ põhjendatud.
- **Sobivus avaldamiseks:** pärast patši rakendamist sobivad B- ja D-faili staatusemuutused avaldamiseks.
