# Sõltumatu faktikontroll 3, rühm C: Eesti 200 ja SDE 6. vooru kirjed

Kontrolli kuupäev: 14.12.2026. Kontrollija ei koostanud ühtegi kontrollitavat kirjet.

**Kontrollitud kirjed (62):**
- Eesti 200: E200-123 … E200-171 (49 kirjet, `patch/Z_katvus_E200.json`).
- SDE: SDE-129 … SDE-141 (13 kirjet, `patch/Z_katvus_SDE.json`).

`out/lubadused.json` kirjed on samad mis Z-failides; lahknevusi ei olnud.

**Väljund:** `patch/Zy_faktikontroll3_C.json`
- Selles on 3 patši, kõik ainult lubatud väljadega.
- JSON on valideeritud ja iga muudetud `pohjendus` lõpeb märkega „[Faktikontroll 3, 14.12.2026: …]“.
- Failinimi järjestub pärast `Z_katvus_*` ja enne `Zz_toimetaja2.json`.
- Skripte (`apply_patches.py` jt) ma ei käivitanud.

**Meetod:**
- **Programmitekst.**
  - Eesti 200: kõik 49 kirjet võrdlesin kohaliku täistekstiga `src/E200_rk2023.txt` (eesti200.ee/rk-2023 koopia). Iga lubaduse lause leiti õigest peatükist. Veebilehte ma uuesti ei avanud, sest WebFetchi päring jäi kinnitamata.
  - SDE: 13 kirjet võrdlesin PDF-iga (sotsid.ee, WebFetch). Leheküljed ja alapeatükid klappisid.
- **Hääletused.** Kõik 27 viidatud hääletust kontrollisin `data/rk_loppaaletused.json`-ist. Esimese lugemise hääletuse 246 SE kohta arvutasin üksikhäältest API-st. Kõik kuupäevad, koondarvud ning E200 ja SDE fraktsioonide jaotused klappisid.
- **Eelnõud.**
  - Kõigi 40 eelnõuviite numbri, algatajad, seisu ja kuupäevad kontrollisin `data/rk_eelnoud.json`-ist. Menetluse kuupäevad (väljakuulutamine, RT-s avaldamine) klappisid.
  - Vastuvõetud seaduste lõpptekste lugesin Riigikogu API failidest: 767, 426, 668, 684, 824 (ka seletuskiri), 556, 688 (ka seletuskiri), 555, 565, 401, 732, 612, 519 ja 819 SE. Lisaks lugesin 948 SE eelnõu teksti.
- **Veebiallikad.** WebFetchiga avasin 53 viidatud veebiallikat. Kõik olid olemas ja vastasid sisult, välja arvatud allpool nimetatud kõrvalekalded.
- **WebSearch:** kasutasin 5 päringut 25 lubatust.

## (a) Tulemus kirjete kaupa

| ID | Tulemus | Märkus |
|---|---|---|
| E200-123 | kinnitatud | 767 SE § 1 p 7–8: ülempiir 3% → 1,5% + euribor, laenusaaja maksab kuni 5%. Jõustus 1.09.2026 (§ 3). HTM-i juhtis K. Kallas (E200). Hääletus 77:0, E200 12 poolt. |
| E200-124 | kinnitatud | 767 SE § 1 p 14–15: tagasimakse kahekordsest neljakordseks õppeajaks, maksimum 20 → 25 aastat. |
| E200-125 | kinnitatud | ERR 19.12.2024 arvud klapivad. Arvutus 406/702 × 1,84 ≈ 1,06% SKP-st on õige. |
| E200-126 | kinnitatud, märkus | ERR-i allikad klapivad. Märkus toimetajale (vt (e) toimetaja otsused, p 1). |
| E200-127 | kinnitatud | ERR 3.01.2023 ja 27.02.2024 klapivad. Madal usaldusväärsus on põhjendatud. |
| E200-128 | kinnitatud | 565 SE sisu ja hääletus (62:0, E200 11 poolt) klapivad. Seadus jõustus avaldamisele järgneval päeval. |
| E200-129 | kinnitatud | 426 SE: HOS § 36 lg 2¹ p 1–2 ja ERR-i seaduse § 5 lg 4 klapivad. Jõustus 18.10.2024. 668 SE § 81 lg 3 p 4–5 klapib. Väike märkus: 668 SE „jõustub 1.10.2026“ on tegelikult juba jõustunud. |
| E200-130 | kinnitatud | 338 SE (algataja kultuurikomisjon) ja hääletus 54:1. Nordecon, nurgakivi 21.11.2025, valmimiseni „peaaegu kaks aastat“. |
| E200-131 | kinnitatud | 585 SE ülempiiri ei sisalda. 752 SE kokkuvõttes on kampaaniakulude ülempiir 1 000 000 €, eelnõu on II lugemisel. Ühtne SDE-127-ga. |
| E200-132 | kinnitatud | 585 SE. Registris sellist eelnõud ei ole. |
| E200-133 | kinnitatud | 684 SE § 15 lg 3: esitamine algab 12. ja lõpeb 9. päeval; erakorralistel valimistel 4.–2. päev. E200 on kaasalgataja, OSALISELT KOOSKÕLAS on põhjendatud. |
| E200-134 | kinnitatud | 688 SE lõpptekstis noortevolikogusid ei käsitleta. Rahvaküsitluse 10% klapib. |
| E200-135 | kinnitatud | 552 SE (EKRE, tagasi lükatud) ja 978 SE (I lugemine) klapivad. |
| E200-136 | kinnitatud | 246 SE tagasilükkamine 6.03.2024: 46:10, E200 10 poolt, 2 ei hääletanud, 2 puudus (API üksikhääled). Ühtne KESK-149-ga (Zz-patš). |
| E200-137 | kinnitatud | ERR: 192,82 / 90,79 / 87,27 / 80,39 €/MWh (ERR-i tekstis 80,38) ja 2026. a u 85 €/MWh. Täitmise protsent 84,6 on õige. |
| E200-138 | kinnitatud | 556 SE § 87¹ lg 6 (95%, 38 000 €/MVA) ja § 111³ lg 16 (17.03.2023) klapivad. Ühtne REF-019-ga (OSALISELT TÄIDETUD). |
| E200-139 | **parandatud (tekst)** | Vt (e). Kirjes oli väide, et ülevaade ei täpsusta elektri hinna leevenduse aega. See oli vale: ülevaate järgi oli see 2021–2023. Lisatud ERR 7.08.2026. Staatus jääb. |
| E200-140 | kinnitatud | ERR 30.07.2025 ja 18.08.2026 klapivad. |
| E200-141 | kinnitatud | fin.ee 31.10.2025: määrused nr 35 ja nr 6, 21 hanget, 52%. Süsiniku jalajälje kriteeriumi ei ole. |
| E200-142 | kinnitatud | 824 SE § 5 lg 1. Seletuskirja järgi juhtis minister komisjoni ka enne, koosseisu ametnike osas seadus ei muutnud. TÕENDAMATA on põhjendatud. |
| E200-143 | kinnitatud | ERR News 31.10.2022 (URL-i lõpp „research-education“, kuid artikkel on õige) klapib. |
| E200-144 | kinnitatud, allika märkus | Viidatud on ainult API üldaadress (vt (d)). |
| E200-145 | kinnitatud | ERR 3.10.2022 ja 5.11.2023 (riik toetas 2,25 mln €) klapivad. |
| E200-146 | kinnitatud | EMTA: 33%, 0,8/1,6%, kuumäär 886 € (2026) ja 946 € (2027). |
| E200-147 | kinnitatud | 657 SE ja hääletus 53:27 (E200 12 poolt). |
| E200-148 | kinnitatud | 401 SE § 15¹ (perearstiabi, ämmaemandus, füsioteraapia, õendusabi) ja ERR 5.05.2025 (230/125) klapivad. |
| E200-149 | kinnitatud | 1123 SE (E200 ja REF, 10.12.2026, menetluses). |
| E200-150 | kinnitatud | 999 SE sissejuhatus (koordinatsiooniteenus 1.05.2028) ja ERR 12.07.2025 (200–250 terviseteejuhti, 1/5 perearsti kohta) klapivad. |
| E200-151 | kinnitatud | 998 SE ja ERR 13.08.2026 (Tervisekassa alates 1.10.2027) klapivad. |
| E200-152 | kinnitatud | 999 SE: TERVIK 1.11.2027, kogukulu u 64 mln €. ERR nimetab 14,7 mln „välisabiks“, mitte otse EL-i toetuseks (väike sõnastuserinevus). |
| E200-153 | kinnitatud | 732 SE § 130¹²: lühiajaline, päevane kaugtõlge. Jõustus 1.01.2026. |
| E200-154 | kinnitatud | 1070 SE ja 500 SE (hääletus 63:4) klapivad. |
| E200-155 | kinnitatud | ERR 5.05.2025 ja 922 SE klapivad. |
| E200-156 | kinnitatud | 948 SE tekst ei laienda diskrimineerimiskeelu aluseid. Ühtne SDE-115-ga: SDE lubadus hõlmab ka voliniku volitusi, seepärast on seal ELLUVIIMISEL. |
| E200-157 | kinnitatud | 585 SE. |
| E200-158 | kinnitatud | 688 SE: rahvaküsitlus 10% ja § 31¹ klapivad. Hea tava kohustust tekstis ei ole. |
| E200-159 | kinnitatud | 688 SE § 2 lg 3 klapib sõna-sõnalt sisuga. |
| E200-160 | kinnitatud, märkus | 688 SE § 47 lg 1 klapib. Märkus toimetajale (vt (e) toimetaja otsused, p 2). |
| E200-161 | kinnitatud | Eurostat (3.11.2025): 1 NUTS 2 ja 5 NUTS 3 piirkonda. ERR-i arvamuslugu 30.07.2024. |
| E200-162 | kinnitatud | 683 SE (eriplaneeringu menetlus 4 a, detailplaneeringu 2,2 a, kehtivus 10 a) ja 906 SE hääletus klapivad. |
| E200-163 | kinnitatud | 555 SE sissejuhatus (1000 MW, 34 mln € aastas, põlevkivijaamad) klapib. Hange on tehnoloogianeutraalne. |
| E200-164 | kinnitatud | ERR 19.12.2023 (40%/70%, 10 + 15 mln) ja 11.02.2026 (kuni 80%, 50%, u 30 maja) klapivad. |
| E200-165 | kinnitatud | ERR 24.08.2023 ja 27.11.2025 klapivad. |
| E200-166 | kinnitatud | Riigikontroll 13.10.2025: siduvaid norme ei ole, ettepanek oli 1–2 väljumist. |
| E200-167 | kinnitatud | Riigikontrolli tabel: Hiiumaa 63/69 = 91%, Põhja-Eesti 5% (12/235). |
| E200-168 | kinnitatud | ERR 20.11.2024 (Svet, 9 huvilist, 27 mln) ja 16.07.2026 klapivad. |
| E200-169 | kinnitatud, ühtluse märkus | 426 SE toiduseaduse 7¹. ptk hõlmab töötlejaid (teravili, liha, piim), mitte primaartootjaid. Vt ühtlus KESK-115-ga allpool. |
| E200-170 | kinnitatud, allika märkus | Viidatud on API üldaadress (vt (d)). |
| E200-171 | kinnitatud | 612 SE (Keskkonnaamet, § 20 omandamine; jõustus 1.09.2026) ja 1121 SE (algataja keskkonnakomisjon) klapivad. |
| SDE-129 | kinnitatud | 147 SE (usaldusküsimus; 59:35, SDE 9 poolt) ja 512 SE (SDE 6 poolt) klapivad. Hinnang ja roll on samad mis FK2-s kinnitatud SDE-015 ja E200-042 puhul („sama otsus, sama hinnang“). |
| SDE-130 | kinnitatud | ERR 16.09.2024, 12.12.2025 ja 5.01.2026 klapivad. Ühtne EKRE-120-ga. |
| SDE-131 | kinnitatud | EMTA kaugtöö leht (5.11.2025): maksuvaba hüvitis ainult kuludokumendi alusel. |
| SDE-132 | **parandatud (fakt)** | Baasmäär ja tegelik_vaartus 410 → 443 € (vt (e)). Hinnang jääb. |
| SDE-133 | kinnitatud, allika märkus | themayor.eu (vt (d)). Esmaallikat ei leidnud. |
| SDE-134 | **lahtine** | KONTROLLIMATU jääb (vt (b)). |
| SDE-135 | kinnitatud | ERR 24.03.2023, 5.06.2025 ja 15.06.2026 klapivad. 814 SE kohustust ei sisalda. |
| SDE-136 | **parandatud (tekst)** | Programmis on „mitmekesisemaks ja pädevamaks“, kokkuvõttest puudus teine pool. Tõendusse lisatud 819 SE asjatundjaid puudutavad sätted. TÄIDETUD jääb. |
| SDE-137 | kinnitatud | sm.ee visioonidokument (6 maakonda, 1,9/1,9/1,7 mln) klapib. „Seaduspakett 2025. a oktoobriks“ on dokumendis ettevalmistuse tähtaeg, mitte vastuvõtmise tähtaeg (väike sõnastuserinevus). |
| SDE-138 | kinnitatud | ERR 20.07.2022: ainult tuulepargid, jõustus 1.07.2023. 541 SE hääletusel SDE: 6 ei hääletanud, 3 puudus. Programm ise nimetab tuulikutasu näitena. |
| SDE-139 | kinnitatud | 308 SE (SDE 7 poolt) ja 359 SE (SDE 6 poolt) klapivad. Ühtne ISA-078-ga (TÄIDETUD). |
| SDE-140 | kinnitatud | ERR 8.01.2026 ja ENMAK 2035 kokkuvõte (juhitav võimsus 1000 → 2000 MW, tuumaenergia võimalus avatud) klapivad. |
| SDE-141 | kinnitatud | ERR 15.01.2024 (19 mln €, rektor nimetab siseministri tööd), 20.06.2026 (515 lõpetajat, +68) ja 30.08.2026 (440 = 276 + 164) klapivad. Siseminister oli sel ajal Läänemets (SDE). |

## (b) KONTROLLIMATU kirjed

Rühmas oli üks „Kontrollimata:“ kirje.

- **SDE-134 (filmirežissööri- ja heliloojapalk): lahendamata.**
  - Kolm sihitud otsingut ei andnud allikat, mis näitaks, et sellised loomepalgad on kehtestatud või neist on loobutud.
  - Leitud allikad räägivad kunstniku- ja kirjanikupalgast, noorte loojate 10 000-eurosest stipendiumist ja kultuuritöötajate miinimumpalgast.
  - Registris sellist eelnõud ei ole.
  - Kirje jääb KONTROLLIMATU ja eesliide „Kontrollimata:“ jääb alles.

## (c) Lisaülesanded

Minu rühmale lisaülesandeid ei antud (REF-058, REF-051 ja KESK-095 kuuluvad teistele rühmadele).

**Ühtlus teiste erakondadega (ülesanne 2).** Võrdlesin kõiki kirjeid, mis viitavad samale eelnõule. Ühtsed on:
- 767 SE: ISA-027, REF-096, SDE-044;
- 585 ja 752 SE: SDE-127, SDE-124;
- 948 SE: SDE-115;
- 556 SE: REF-019;
- 308, 359 ja 541 SE: ISA-078, SDE-078;
- 819 SE: E200-070;
- 246 SE: KESK-149;
- 147 ja 512 SE: SDE-015, E200-042.

**Ebaühtlus (väljaspool minu erakondi, patšimata):** 426 SE puhul on KESK-115 („suuremad põllumajandus- ja toiduettevõtted määratakse elutähtsa teenuse osutajateks“) TÄIDETUD, aga E200-169 (sama sisu) OSALISELT TÄIDETUD.
- Seaduse tekst toetab E200-169 hinnangut. Toiduseaduse § 46² lg 3 hõlmab ainult teravilja-, pagari- ja makarontoodete tootmist ning liha ja piima käitlemist. Põllumajanduslikud primaartootjad ei ole hõlmatud.
- Soovitus: KESK-i rühm või toimetaja vaataks KESK-115 üle (OSALISELT TÄIDETUD).
- REF-070 („toiduga varustamine määratletakse elutähtsa teenusena“) on teistsuguse sisuga ja jääb TÄIDETUD.

## (d) Allikate kvaliteet

| URL või domeen | Kirje | Hinnang |
|---|---|---|
| themayor.eu | SDE-133 | Euroopa omavalitsusuudiste portaal, täiendav allikas (3. tase). Tallinna esmaallikat (linna otsus või teade) ühe otsinguga ei leidnud. Jäetud alles märkusega, usaldusväärsus on juba madal. |
| `https://api.riigikogu.ee/api/volumes/drafts` (ilma ID-ta) | E200-144, E200-170 | Esmase allika üldaadress, mitte konkreetne dokument. Väide „registris sellist eelnõud ei ole“ on kontrollitav ainult `data/rk_eelnoud.json` kaudu. Soovitus: lisada viide registri koondfailile või jätta üldaadress välja. Hinnangut see ei mõjuta. |
| news.err.ee/1608772486/research-education ja news.err.ee/1608739459/sports | E200-143, SDE-134 | URL-i lõpp ei vasta pealkirjale, kuid ERR-i artikli ID avab õige artikli (kontrollitud). Probleemi ei ole. |
| saaremaavald.ee, valga.ee | SDE-137 | Omavalitsuste ametijuhendid. Esmaallikad, sobivad. |
| eesti200.ee/rk-2023 | kõik E200 kirjed | Programmi esmaallikas. Tekst on kontrollitud kohaliku koopia põhjal. |

Teisi peegelsaite, Vikipeediat, sotsiaalmeediat ega sonajategu.ee viiteid neis 62 kirjes ei ole. Väljamõeldud URL-e, eelnõunumbreid, kuupäevi ega arve ei leidnud.

## (e) Paranduste osakaal ja üldhinnang

**Parandused:**

- **SDE-132 (fakt).**
  - Kirjes oli baasmääras töötuskindlustushüvitis 2026. aastal 410 €.
  - Vastuvõetud 519 SE § 9¹ järgi on see 50% eelmise aasta 1. juuli alammäärast, ehk 886 € alusel 443 € 30 päeva kohta.
  - Kirjes juba viidatud teabepäeva materjal (9.12.2025) nimetab samuti 443 €. 410 € oli eelnõu näide 2024. a alammäära põhjal.
  - Sama viga parandati 2. faktikontrollis kirjes KESK-045.
  - Hinnang OSALISELT TÄIDETUD jääb (443 € > 362 €).
- **E200-139 (tekst ja tõendus).**
  - Põhjenduse väide „elektri hinna leevenduse aega ülevaade ei täpsusta“ oli vale. ERR 6.03.2026 järgi oli see 2021–2022 ja 2022–2023, s.t valdavalt enne analüüsiperioodi.
  - Lisatud ERR 7.08.2026: seadus nõuab kvooditulu kasutamist kliima- ja energiaprojektideks, loetletud valdkonnad katavad u 79% tulust.
  - OSALISELT TÄIDETUD jääb, sest kogu tulu jaotust ei ole avaldatud. Usaldusväärsus jääb madalaks.
- **SDE-136 (lubaduse kokkuvõte ja tõendus).**
  - Kokkuvõttest puudus programmi sõna „pädevamaks“.
  - Tõendus kirjeldas ainult soolise esindatuse nõuet. Vastuvõetud 819 SE järgi on asjatundjaid ühe võrra rohkem kui fraktsioone, nad valitakse avalikul konkursil ja nad ei tohi olla erakonna juhtorgani liikmed.
  - TÄIDETUD jääb ja on nüüd paremini põhjendatud.

**Osakaal:**

| Näitaja | Kirjeid | Osakaal |
|---|---|---|
| Kontrollitud | 62 | 100% |
| Parandatud (fakt või tekst) | 3 | 4,8% |
| Muudetud staatus, järjepidevus või roll | 0 | 0% |
| Lahtine | 1 (SDE-134) | 1,6% |

Erakonniti: E200 1/49 (2%), SDE 2/13 (15%).

**Üldhinnang:**

- **Faktiline alus on väga tugev.**
  - Kõik 27 hääletust ja kõik eelnõuviited vastasid Riigikogu andmetele.
  - 14 seaduse lõpptekstis olid viidatud paragrahvid ja jõustumiskuupäevad õiged.
  - Kõik avatud veebiallikad toetasid väidet; kõrvalekalded on üksikud arvud ja ajamärked, mis on eespool parandatud või märgitud.
- **Hinnangud on konservatiivsed ja sidusad.**
  - Ainus VASTUPIDISELT/VASTUOLUS kirje (SDE-129) järgib FK2-s kinnitatud SDE-015 ja E200-042 loogikat.
  - Neli OSALISELT KOOSKÕLAS kirjet järgivad FK2 reeglit (osaline vastuolu või põhjendatud hääl).
- **Nõrgim koht** on TÕENDAMATA kasutamine juhtudel, kus erakonna enda minister muutis just lubadust puudutavat sätet, kuid lubatut ei teinud (E200-160, osaliselt E200-142). See on tõlgendusküsimus, mitte viga.
- **Avaldamiseks sobivus:** need 62 kirjet sobivad pärast Zy-patši rakendamist avaldamiseks.

**Toimetaja otsused (ei ole vead):**

1. **E200-126.**
   - Allikad näitavad, et Ühendkuningriigi 4. brigaad on määratud Eesti kaitseks, kuid seda hoitakse Ühendkuningriigis. Eestis paiknev lahingugrupp on olnud siin 2017. aastast ja kasvab 2027. aastal.
   - Seega sobiks staatuse definitsioonidega paremini ELLUVIIMISEL kui OSALISELT TÄIDETUD (sarnane ISA-046 ja KESK-105 hinnanguga).
   - Jätsin hinnangu muutmata, sest viga ei ole üheselt tõendatud.
2. **E200-160.**
   - Eesti 200 ministri juhitud ministeerium sõnastas 688 SE-ga uuesti just KOKS § 47 lõike 1. Seletuskirja järgi jäeti volikoguväliste liikmete reeglid teadlikult kehtestamata (KOV-i enesekorraldus).
   - See on erakonna enda dokumenteeritud otsus mitte teha lubatut. Rangema lugemise korral oleks hinnang OSALISELT KOOSKÕLAS, mitte TÕENDAMATA.
3. **KESK-115 ja E200-169** ühtlustamine, vt (c).
4. **Väikesed ajavormid.** Kirjetes E200-129 ja E200-169 („668 SE jõustub 1.10.2026“) ning E200-171 („jõustub 1.09.2026“) on seadused 14.12.2026 seisuga juba jõustunud. Neid ma ei patšinud.
