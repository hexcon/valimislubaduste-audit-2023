#!/usr/bin/env python3
import os
"""Juhtkonna kokkuvõte ja erakondade tekstid. Arvud tulevad koond.json-ist; tekstid viitavad kirjete ID-dele."""
import json, collections

BASE = os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
K = json.load(open(f"{BASE}/out/koond.json", encoding="utf-8"))
rows = json.load(open(f"{BASE}/out/lubadused.json", encoding="utf-8"))["lubadused"]
L = json.load(open(f"{BASE}/out/leibkonnad.json", encoding="utf-8"))
T = json.load(open(f"{BASE}/out/top20.json", encoding="utf-8"))
k = K["koond"]; P = list(k.keys())
f = lambda v: "–" if v is None else f"{v:.1f}".replace(".", ",")
byid = {r["id"]: r for r in rows}

prog = [r for r in rows if r["tyyp"] == "programm"]
tot = len(prog)
c = collections.Counter(r["staatus"] for r in prog)
vague = sum(1 for r in prog if r["staatus"] == "KONTROLLIMATU" and (r.get("pohjendus") or "").startswith("Ebamäärane"))
ass = sum(k[p]["hinnatavaid"] for p in P)

def rank(key, rev=True, minn=20, nkey="hinnatavaid"):
    xs = [(k[p][key], p) for p in P if k[p][key] is not None and k[p][nkey] >= minn]
    return sorted(xs, reverse=rev)

wr = rank("kaalutud_maar"); jr = rank("jarjepidevuse_indeks", nkey="hinnatava_tegevusega", minn=10)
vr = sorted([(k[p]["VASTUPIDISELT TEGUTSETUD"], p) for p in P], reverse=True)
hh = {h["leibkond"]: h for h in L["leibkonnad"]}

kokku = [
 {"pealkiri": "Peamised leiud", "punktid": [
   f"Andmestikus on {len(rows)} kirjet: {tot} ametliku programmi lubadust ja {len(rows) - tot} kampaanialubadust. "
   f"Hinnatavaid (täidetud, osaliselt, elluviimisel, täitmata, vastupidiselt) on {ass}; saabumata tähtajaga {c['TÄHTAEG POLE SAABUNUD']}, "
   f"kontrollimatuid {c['KONTROLLIMATU']} (neist {vague} liiga ebamäärased mõõtmiseks).",
   "Koosseisu volitused lõpevad märtsis 2027. Seetõttu on suur osa lubadustest veel „tähtaeg pole saabunud” staatuses, kuigi paljude puhul on tulemus selgelt saavutamata. "
   "Tundlikkusanalüüs näitab, kuidas järjestus muutub, kui need lugeda täitmata lubadusteks.",
   "Kõige laiemalt realiseerunud valdkond on riigikaitse: kaitsekulud tõusid NATO andmetel 2,98%-lt (2023) 3,31%-ni SKP-st (2024) ja kõigi kuue erakonna 3% lubadus on täidetud. "
   "Samuti realiseerusid laialt toetatud otsused tuumaenergia ettevalmistamise, Ottawa konventsioonist lahkumise ja Venemaa elektrivõrgust eraldumise kohta.",
   "Maksupoliitikas liikus tulemus enamiku erakondade lubadustele vastupidises suunas: käibemaks tõusis 20%-lt 24%-le, tulumaks 20%-lt 22%-le ja kehtestati mootorsõidukimaks. "
   "Samal ajal kaotati maksuküür ja maksuvaba tulu ühtlustati 700 eurole kuus (2026).",
 ]},
 {"pealkiri": "Kõige rohkem realiseerunud lubadusi", "punktid": [
   "Kaalutud täitmise määr (vähemalt 20 hinnatava lubadusega erakonnad): " + "; ".join(f"{p} {f(v)}%" for v, p in wr) + ".",
   "Valitsuserakondade lubadused realiseerusid sagedamini, sest neil oli otsustusõigus. Opositsioonierakondade realiseerunud lubadused langevad enamasti kokku valitsuse samasisuliste otsustega (näiteks kaitsekulud); seda ei ole loetud opositsioonierakonna panuseks.",
 ]},
 {"pealkiri": "Kõige vähem realiseerunud lubadusi", "punktid": [
   f"Kõige madalam kaalutud määr on erakonnal {wr[-1][1]} ({f(wr[-1][0])}%). Opositsioonierakondade madalam määr peegeldab peamiselt parlamendienamuse puudumist, mitte tegevust lubaduste vastu.",
   "Mitmel erakonnal on hinnatavaid lubadusi alla 30, seega muudab üks hinnang protsenti mitu punkti.",
 ]},
 {"pealkiri": "Kõige suurem poliitiline järjepidevus", "punktid": [
   "Järjepidevuse indeks (vähemalt 10 tõendatud tegevusega lubadust): " + "; ".join(f"{p} {f(v)}%" for v, p in jr) + ".",
   "Opositsioonierakondade kõrge indeks on ootuspärane: neil ei tulnud sõlmida koalitsioonikompromisse ja nende tõendatud tegevus koosneb peamiselt eelnõudest ja vastuhäältest. Indeks ei mõõda mõju.",
 ]},
 {"pealkiri": "Kõige rohkem tõendatud vastuolusid", "punktid": [
   "Vastupidiselt tegutsetud lubadusi: " + "; ".join(f"{p} {v}" for v, p in vr) + ".",
   "Kõik vastupidise tegevuse juhtumid on valitsuserakondadel või tulenevad erakonna enda nimelisest hääletusest. Suurem osa on liigitatud koalitsioonikompromissiks või teadlikuks poliitikamuutuseks, mille põhjenduseks toodi kaitsekulude kasv ja eelarvepuudujääk.",
   "Selgeimad vastuolud (järjestus osas E): " + "; ".join(f"{x['id']} ({x['erakond']})" for x in T[:5]) + ".",
 ]},
 {"pealkiri": "Kõige suuremad rahalised mõjud", "punktid": [
   "Näidisleibkondade arvutus võrdleb 2023. ja 2026. aasta maksu- ja toetusreegleid sama brutopalga juures. Käibemaksu mõju on hinnang (55% netosissetulekust maksustatavatele kaupadele, täielik hinnaülekanne).",
 ] + [f"{n}: otsene mõju {f(h['otsene_moju_kuus'])} € kuus, koos käibemaksu hinnanguga {f(h['kokku_kuus'])} € kuus ({f(h['kokku_aastas'])} € aastas)."
      for n, h in hh.items()] + [
   f"Keskmise pensioni saaja: 2026. aastal peetakse pensionilt tulumaksu {f(L['pensionar']['tulumaks_2026_kuus'])} € kuus (2023 ei peetud). Nominaalne netopension kasvas indekseerimise tõttu {f(L['pensionar']['nominaalne_netomuutus_kuus'])} € kuus.",
   "Kolme lapsega pere kaotab kõige rohkem: lasterikka pere toetus vähenes 650 eurolt 450 eurole ja laste täiendav maksuvaba tulu kaotati 2024. aastal.",
 ]},
 {"pealkiri": "Kõige olulisemad metodoloogilised piirangud", "punktid": [
   "Programmide katvus on osaline: andmestikus on hinnanguliselt 60–63% iga erakonna konkreetsetest lubadustest (EKRE lühem programm peaaegu täielikult). Protsendid ei ole erakondade vahel täpselt võrreldavad.",
   f"{c['KONTROLLIMATU']} programmilubadust jäi kontrollimatuks; „kontrollimatu” ei tähenda „täitmata”.",
   "Wayback Machine oli blokeeritud, mistõttu programmide hilisemat muutmist ei saanud kontrollida. Osa programme loeti Sõna ja Tegu registri kaudu.",
   "Riigi Teataja lehti ei õnnestunud avada; mitme seaduse jõustumiskuupäev põhineb Riigikogu ja ERR-i andmetel.",
   "Vastuolude järjestuse punktid on koostaja kaalutlus selgitatud reeglite järgi, mitte mõõtmistulemus.",
 ]},
]

ER = {
 "Reformierakond": {
  "saavutused": "Peaministrierakonnana viis Reformierakond ellu oma riigikaitse- ja maksureformi põhilubadused: kaitsekulud ületavad 3% SKP-st (REF-001), maksuküür kaotati ja maksuvaba tulu ühtlustati 700 eurole 2026. aastast (REF-027, REF-028). Tartu–Riia rongiühendus avati (REF-039) ja alusharidus muutus eestikeelseks (REF-042).",
  "ebaonnestumised": "Lubadus tõsta tulusid maksukoormust tõstmata ja hoida keskmine pension tulumaksuvaba läks vastuollu erakonna enda otsustega: käibemaks ja tulumaks tõusid, kehtestati mootorsõidukimaks ning keskmiselt pensionilt peetakse 2026. aastal tulumaksu (REF-025, REF-053). Eelarve ei jõudnud tasakaalu (REF-024) ja 2030. aasta taastuvenergia eesmärk muudeti (REF-014).",
  "positsioon": "Erakond oli valitsuses kogu perioodi ja juhtis rahandus- ja kaitseministeeriumi. Seetõttu on tema otsustusõigus ja vastutus nii täidetud kui ka murtud lubaduste eest suurim.",
 },
 "EKRE": {
  "saavutused": "EKRE lubadustest realiseerusid peamiselt riigikaitse eesmärgid, mida toetas ka valitsus: kaitsekulud vähemalt 3% SKP-st (EKRE-070), Ottawa konventsioonist lahkumine (EKRE-056) ja tuumaenergia ettevalmistus (EKRE-100). Neid ei ole loetud EKRE panuseks, sest erakond oli opositsioonis.",
  "ebaonnestumised": "EKRE majanduslubadused (toidu- ja ravimite käibemaksu langetamine, aktsiiside langetamine, miinimumpalk 60% keskmisest, keskmine pension 1200 eurot) ei realiseerunud ja tulemus liikus mitmel juhul vastupidises suunas. Rail Baltica jätkus ja abieluvõrdsus kehtestati (EKRE-034).",
  "positsioon": "EKRE oli kogu perioodi opositsioonis ja tema fraktsioon kahanes 17 liikmelt 9 liikmeni (mai 2026). Tõendatud tegevus koosneb peamiselt vastuhäältest ja obstruktsioonist maksutõusude vastu. Riigikogu lõpphääletuste andmetes ei leitud EKRE fraktsiooni häält, mis oleks lubadusega vastuolus.",
 },
 "Keskerakond": {
  "saavutused": "Realiseerunud Keskerakonna lubadused (kaitsekulud, riigikaitseõpetus, põllumajandusdiisli aktsiis ELi miinimumis) langevad kokku valitsuse otsustega. Üksikvanema lapse toetus tõusis 100 eurole (KESK-024, osaliselt täidetud).",
  "ebaonnestumised": "Keskerakonna eelnõud toiduainete käibemaksu langetamiseks, astmelise tulumaksu ja pangamaksu kehtestamiseks lükati tagasi. Keskmise pensioni tulumaksuvabastus kadus (KESK-018) ja lastetoetus jäi 80 eurole (KESK-023). Erakond hääletas Euroopa Parlamendi valimiste vanusepiiri muudatuse vastu, kuigi lubas kandideerimisea langetamist (KESK-069). Fraktsioon hääletas ka seaduse 849 SE poolt, mis lubab ülikoolidel võtta tasu üheaastastes eestikeelsetes magistriõppekavades, kuigi programm lubas tasuta eestikeelset kõrgharidust (KESK-055).",
  "positsioon": "Keskerakond oli kogu perioodi opositsioonis ja tema fraktsioon kahanes 16 liikmelt 7 liikmeni. Kuuendas voorus loeti programm erakonna enda PDF-ist ja lisati 55 lubadust; paljud kohalikud lubadused (rajatised, spordiobjektid) jäid tõenditeta.",
 },
 "Eesti 200": {
  "saavutused": "Haridusministeeriumi juhtinud Eesti 200 viis ellu mitu hariduslubadust: õpetajate karjäärimudel (E200-003), koolikohustus 18. eluaastani (E200-004) ja eestikeelse õppe algus lasteaias ja 1. klassis (E200-006). Kehtestati abieluvõrdsus (E200-073) ja lõpetati katuserahade jagamine (E200-052).",
  "ebaonnestumised": "Hea õpetaja 3000-eurone palk ei realiseerunud (E200-001) ja lastetoetus jäi 80 eurole (E200-078). Erakond toetas maksutõuse ja peretoetuste indekseerimise tühistamist, mis on vastuolus tema programmiga (E200-036, E200-080), ning eelarve ei püsinud tasakaalus (E200-050).",
  "positsioon": "Eesti 200 oli valitsuses alates 17.04.2023 ehk 96,9% perioodist. Koalitsioonikompromissid selgitavad suuremat osa tema vastuoludest.",
 },
 "Isamaa": {
  "saavutused": "Isamaa lubadustest realiseerusid Venemaa ja Valgevene kodanike hääleõiguse kaotamine kohalikel valimistel (ISA-042; 2025. aasta põhiseaduse muudatus kaotas hääleõiguse kõigil kolmandate riikide kodanikel), jalaväemiinide kasutamise võimaldamine (ISA-049) ja kaitsekulude tõus (ISA-038). Need otsused tegi valitsuskoalitsioon laia parlamenditoetusega; Isamaa panust on hinnatud iga kirje juures eraldi.",
  "ebaonnestumised": "Isamaa lubas olla vastu maksutõusudele ja hoida krediidireitingut (ISA-060, ISA-067). Mõlemad tulemused jäid saavutamata, kuigi Isamaa ise hääletas maksutõusude vastu.",
  "positsioon": "Isamaa oli valitsuses ainult 43 päeva (ametist lahkunud Kallase II valitsus) ja ülejäänud perioodi opositsioonis. Tema tõendatud tegevus on suures osas kooskõlas programmiga.",
 },
 "SDE": {
  "saavutused": "Valitsuses olles toetas SDE maksuküüru kaotamist (SDE-017), abieluvõrdsust (SDE-109) ja koolikohustuse pikendamist (SDE-037). Miinimumpension jõudis üle 400 euro (SDE-067).",
  "ebaonnestumised": "Miinimumpalga 1200 euro eesmärk ei realiseerunud (SDE-001). Valitsuses olles hääletas SDE peretoetuste indekseerimise tühistamise ja kodulaenu intresside mahaarvamise kaotamise poolt (SDE-023, SDE-029). Opositsioonis hääletas SDE põhiseaduse muudatuse poolt, millega kaotati kolmandate riikide kodanike hääleõigus kohalikel valimistel, kuigi programm lubas pikaajalise elamisloaga elanike hääleõiguse säilitada (SDE-112).",
  "positsioon": "SDE oli valitsuses 17.04.2023–10.03.2025 ehk umbes poole perioodist ja seejärel opositsioonis. Tema vastuolud tekkisid peamiselt valitsusperioodi koalitsioonikompromissides.",
 },
}

tund = ["Järjestus tundlikkusanalüüsi veergudes: " + " | ".join(f"{k_}: {' > '.join(v)}" for k_, v in K["jarjestused"].items()) + "."]
kaane = ["Raport hindab valimislubaduste täitmist, mitte erakondade poliitika õigsust ega head valitsemist. Lubaduse täitmine ei tähenda, et otsus oli hea, ega täitmata jätmine, et see oli halb.",
         "Protsendid ei ole erakondade vahel otse võrreldavad: katvus, hinnatavate lubaduste arv ja valitsuses oldud aeg erinevad."]
vast = ["Peatükk hõlmab juhtumeid, kus erakond on tõendatud tegevusega (hääletus, ministri otsus, koalitsioonilepe) toiminud oma valimislubadusele vastupidiselt, ja juhtumeid, kus erakonna tegevus oli lubadusega vastuolus, kuid lõpptulemus kujunes muul põhjusel.",
        "Opositsioonierakonnale ei ole vastuolu omistatud valitsuse otsuste põhjal. Lubaduse rikkumist ei ole nimetatud valetamiseks: tahtlikku eksitamist ei ole võimalik tõendada. Iga juhtumi juures on vastuolu liik."]
json.dump({"kokkuvote": kokku, "erakonnad": ER, "tundlikkus": tund, "kaanehoiatus": kaane, "vastuolud_sissejuhatus": vast},
          open(f"{BASE}/out/narratiiv.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
missing = [i for t in ER.values() for s in t.values() for i in __import__("re").findall(r"[A-Z0-9]+-K?\d{2,3}", s) if i not in byid]
print("narratiiv salvestatud; tundmatud ID-d:", missing)
