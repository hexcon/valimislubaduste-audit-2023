#!/usr/bin/env python3
"""Koostab eraldiseisva interaktiivse HTML-töölaua (andmed faili sees, serverit pole vaja)."""
import json, os, sys
BASE = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(BASE, "out")
rows = json.load(open(os.path.join(OUT, "lubadused.json"), encoding="utf-8"))["lubadused"]
koond = json.load(open(os.path.join(OUT, "koond.json"), encoding="utf-8"))
koal = json.load(open(os.path.join(BASE, "data", "koalitsioonid.json"), encoding="utf-8"))
keep = ["id", "erakond", "tyyp", "valdkond", "alamvaldkond", "kokkuvote", "originaalsonastus_viide", "allika_url",
        "algvaartus", "sihtvaartus", "mootuhik", "tahtaeg", "tegelik_vaartus", "staatus", "taitmise_protsent",
        "hilinemine", "erakonna_roll", "jarjepidevus", "vastuolu_liik", "toendusmaterjal", "allikate_urlid",
        "pohjendus", "usaldusvaarsus", "viimase_kontrolli_kuupaev"]
slim = [{k: r.get(k) for k in keep} for r in rows]
gov = {e["erakond"]: e for e in koal.get("erakonnad", [])}
meta = {m["erakond"]: {"katvus": (m.get("katvus") or {}).get("hinnanguline_katvus_protsent"),
                       "valitsuses": (gov.get(m["erakond"]) or {}).get("osakaal_valitsuses_protsent")}
        for m in koond["meta"].values()}
FILES = [
 ("Erakondade_valimislubaduste_audit.pdf", "Täielik raport (PDF)", "Kõige parem lugemiseks. Kokkuvõte, metoodika, iga erakonna lubadused, vastuolud, hääletused ja kõik allikad. Umbes 120 lehekülge."),
 ("Erakondade_valimislubaduste_audit.xlsx", "Exceli tabel", "Kõik lubadused, filtrid ja valemid. Hea, kui tahad ise sorteerida või arvutada. Avaneb Excelis, LibreOffice'is ja Google Sheetsis."),
 ("Riigikogu_loppaaletused.csv", "Riigikogu hääletused (CSV)", "Kõik 598 lõpphääletust aastatel 2023–2026: kuidas iga fraktsioon hääletas. Avaneb Excelis."),
 ("Erakondade_valimislubaduste_audit.csv", "Lubadused tabelina (CSV)", "Samad lubadused lihtsa tabelina. Avaneb Excelis."),
 ("Erakondade_valimislubaduste_audit.json", "Masinloetavad andmed (JSON)", "Programmeerijatele ja andmeanalüütikutele: kõik lubadused, koondtulemused ja metoodika."),
 ("Faktikontrolli_aruanne.md", "Faktikontrolli aruanne", "Mida sõltumatu kontroll üle vaatas ja mida parandas. Tekstifail."),
]
def _size(fn):
    fp = os.path.join(OUT, fn)
    if not os.path.exists(fp): return ""
    b = os.path.getsize(fp)
    return f"{b/1048576:.1f} MB".replace(".", ",") if b > 1048576 else f"{max(1, round(b/1024))} kB"
DL = "".join(f'<li><a href="failid/{fn}" download><b>{t}</b></a> <span class="muted">· {fn.rsplit(".",1)[1].upper()} · {_size(fn)}</span><br><span>{d}</span></li>' for fn, t, d in FILES)
payload = json.dumps({"rows": slim, "meta": meta}, ensure_ascii=False).replace("</", "<\\/")

HTML = r"""<!DOCTYPE html>
<html lang="et"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Valimislubaduste audit 2023–2026</title>
<style>
:root{color-scheme:light;--bg:#f6f6f4;--surface:#ffffff;--text:#191919;--text2:#666666;--line:#dddddd;--accent:#257de0;
--p1:#257de0;--p2:#f47230;--p3:#00b894;--p4:#f2a600;--p5:#ee7fac;--p6:#008a17;
--s1:#008a17;--s2:#f2a600;--s3:#257de0;--s4:#ec4647;--s5:#2b2b2b;--s6:#f47230;--s7:#b5b5b5;--s8:#6a4ce2;--heat0:#efefef}
:root[data-theme="dark"]{color-scheme:dark;--bg:#101010;--surface:#191919;--text:#efefef;--text2:#9c9c9c;--line:#383838;--accent:#338ced;
--p1:#338ced;--p2:#e76624;--p3:#00a888;--p4:#d28e05;--p5:#e24d8b;--p6:#0aac23;
--s1:#0aac23;--s2:#d28e05;--s3:#338ced;--s4:#eb6263;--s5:#d9d9d9;--s6:#e76624;--s7:#6b6b6b;--s8:#9887ef;--heat0:#383838}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])){color-scheme:dark;--bg:#101010;--surface:#191919;--text:#efefef;--text2:#9c9c9c;--line:#383838;--accent:#338ced;
--p1:#338ced;--p2:#e76624;--p3:#00a888;--p4:#d28e05;--p5:#e24d8b;--p6:#0aac23;
--s1:#0aac23;--s2:#d28e05;--s3:#338ced;--s4:#eb6263;--s5:#d9d9d9;--s6:#e76624;--s7:#6b6b6b;--s8:#9887ef;--heat0:#383838}}
*{box-sizing:border-box}body{margin:0;font:14px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;background:var(--bg);color:var(--text)}
header{padding:16px 24px;display:flex;gap:16px;align-items:baseline;flex-wrap:wrap;border-bottom:1px solid var(--line);background:var(--surface)}
h1{font-size:20px;margin:0}h2{font-size:15px;margin:0 0 10px}.sub{color:var(--text2);font-size:13px}
main{padding:16px 24px;max-width:1500px;margin:0 auto}
.filters{display:flex;gap:10px;flex-wrap:wrap;align-items:end;margin-bottom:14px}
.filters label{display:flex;flex-direction:column;font-size:12px;color:var(--text2);gap:3px}
select,input,button{font:inherit;color:var(--text);background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:6px 9px}
button{cursor:pointer}button:hover{border-color:var(--accent)}input[type=search]{min-width:240px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:14px;margin-bottom:14px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:14px;overflow:auto}
.warn{border-left:4px solid var(--s2);padding:8px 12px;background:var(--surface);margin-bottom:14px;font-size:13px}
table{border-collapse:collapse;width:100%}th,td{padding:6px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{font-size:12px;color:var(--text2);font-weight:600;position:sticky;top:0;background:var(--surface);cursor:pointer;white-space:nowrap}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
tr.row{cursor:pointer}tr.row:hover{background:color-mix(in srgb,var(--accent) 8%,transparent)}
.badge{display:inline-flex;align-items:center;gap:6px;white-space:nowrap;font-size:12px}
.dot{width:10px;height:10px;border-radius:50%;display:inline-block;flex:none;border:1px solid var(--line)}
.legend{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:8px;font-size:12px;color:var(--text2)}
.bar{display:flex;height:22px;gap:2px;border-radius:4px;overflow:hidden}.bar>span{display:block;min-width:0}
.brow{display:grid;grid-template-columns:120px 1fr 46px;gap:8px;align-items:center;margin:6px 0;font-size:13px}
.hbar{height:14px;border-radius:0 4px 4px 0}
.heat td{text-align:center;font-variant-numeric:tabular-nums}.heat td.h{color:#191919}
#tip{position:fixed;pointer-events:none;background:var(--text);color:var(--surface);padding:5px 8px;border-radius:6px;font-size:12px;display:none;z-index:20;max-width:320px}
dialog{border:1px solid var(--line);border-radius:12px;background:var(--surface);color:var(--text);max-width:820px;width:92vw;padding:20px}
dialog::backdrop{background:rgba(0,0,0,.45)}dl{display:grid;grid-template-columns:170px 1fr;gap:6px 12px;margin:10px 0}dt{color:var(--text2);font-size:12px}dd{margin:0}
a{color:var(--accent)}.muted{color:var(--text2)}.tablewrap{max-height:640px;overflow:auto}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:12px}.kpi{font-size:22px;font-weight:650}.kpil{font-size:12px;color:var(--text2)}

button.primary{background:var(--accent);color:#fff;border-color:var(--accent);font-weight:600}
button.primary:hover{filter:brightness(1.08)}
#tourHi{position:fixed;z-index:50;border-radius:10px;box-shadow:0 0 0 4px var(--accent),0 0 0 9999px rgba(0,0,0,.55);pointer-events:none;transition:all .25s ease;display:none}
#tourCard{position:fixed;z-index:51;background:var(--surface);color:var(--text);border:1px solid var(--line);border-radius:12px;padding:16px 18px;width:min(420px,calc(100vw - 24px));box-shadow:0 10px 30px rgba(0,0,0,.35);display:none;font-size:15px;line-height:1.5}
#tourCard h3{margin:0 0 8px;font-size:17px}#tourCard p{margin:0 0 8px}
#tourCard .tnav{display:flex;gap:8px;align-items:center;margin-top:12px}#tourCard .tstep{color:var(--text2);font-size:12px;flex:1}
#tourCard .tdo{margin-top:4px}
.tdots{display:flex;gap:4px;margin-top:10px}.tdots span{width:7px;height:7px;border-radius:50%;background:var(--line)}.tdots span.on{background:var(--accent)}
.swatches{display:grid;grid-template-columns:14px 1fr;gap:4px 8px;align-items:center;margin:6px 0;font-size:14px}
.swatches .dot{width:12px;height:12px}
#welcome{position:fixed;right:16px;bottom:16px;z-index:40;background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:10px;padding:14px 16px;max-width:340px;box-shadow:0 8px 24px rgba(0,0,0,.25);display:none;font-size:15px}
#welcome .row{display:flex;gap:8px;margin-top:10px}
#gloss dl{grid-template-columns:200px 1fr}#gloss dd{font-size:14.5px}
@media (max-width:640px){#tourCard{left:12px!important;right:12px;bottom:12px;top:auto!important;width:auto}#gloss dl{grid-template-columns:1fr}}
.disclaimer{flex-basis:100%;order:10;font-size:13px;color:var(--text);background:color-mix(in srgb,var(--s2) 18%,var(--surface));border:1px solid color-mix(in srgb,var(--s2) 55%,var(--line));border-radius:6px;padding:6px 10px;margin-top:2px}
.btnlink{font:inherit;color:var(--text);background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:6px 9px;text-decoration:none}.btnlink:hover{border-color:var(--accent)}
ul.dl{list-style:none;padding:0;margin:10px 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:10px}ul.dl li{border:1px solid var(--line);border-radius:8px;padding:10px 12px;font-size:14px}ul.dl a{font-size:15px}
</style></head><body>
<header><h1>Eesti erakondade 2023. aasta valimislubaduste audit</h1>
<span class="sub">Seis 12.12.2026 · periood 05.03.2023–12.12.2026</span>
<div class="disclaimer" role="note">Audit on koostatud tehisintellekti uurimisagentide abil ja seda on kontrollitud pistelise faktikontrolliga. See ei ole ametlik hinnang ega valimissoovitus.</div>
<span style="flex:1"></span><button id="tourBtn" class="primary">Kuidas lehte kasutada?</button><button id="glossBtn">Sõnastik</button><a class="btnlink" id="dlBtn" href="#downloads">Lae alla</a><button id="theme" aria-label="Vaheta tume ja hele režiim">Tume / hele</button></header>
<main>
<div class="warn" id="warn"><b>Loe enne tõlgendamist.</b> Erakondade protsendid ei ole otse võrreldavad: programmide katvus on osaline ja erinev,
kontrollimatute lubaduste osakaal on suur ning opositsioonierakond ei saa lubadust üksi ellu viia. Staatus näitab, kas tulemus Eestis saabus;
järjepidevus näitab, kas erakond tegutses lubadusega kooskõlas.</div>
<div class="filters" id="filters">
<label>Erakond<select id="fParty"><option value="">Kõik</option></select></label>
<label>Valdkond<select id="fDom"><option value="">Kõik</option></select></label>
<label>Staatus<select id="fStatus"><option value="">Kõik</option></select></label>
<label>Positsioon<select id="fGov"><option value="">Kõik</option><option value="g">Valitsuses (enamiku perioodist)</option><option value="m">Osa ajast valitsuses</option><option value="o">Opositsioonis</option></select></label>
<label>Tüüp<select id="fType"><option value="programm">Ametlik programm</option><option value="kampaania">Kampaanialubadus</option><option value="">Mõlemad</option></select></label>
<label>Otsing<input type="search" id="q" placeholder="Otsi lubadustest, tõenditest, ID-st"></label>
<button id="reset">Lähtesta</button><button id="csv">Ekspordi CSV</button>
</div>
<div class="grid">
<section class="card" id="secStack"><h2>Staatuste jaotus erakonniti</h2><div id="stack"></div><div class="legend" id="stackLegend"></div></section>
<section class="card" id="secRates"><h2>Määrad erakonniti (%)</h2>
<label class="sub">Näitaja <select id="metric"><option value="kaalutud">Kaalutud täitmise määr</option><option value="range">Range täitmise määr</option><option value="jarjep">Järjepidevuse indeks</option><option value="vastup">Vastupidise tegevuse määr</option></select></label>
<div id="rates"></div><div class="sub" id="ratesNote"></div></section>
</div>
<div class="grid" style="grid-template-columns:1fr">
<section class="card" id="secSummary"><h2>Koondtabel</h2><div id="summary"></div></section>
<section class="card" id="secHeat"><h2>Valdkondlik võrdlus (kaalutud määr, sulgudes hinnatavate arv)</h2><div id="heat"></div></section>
</div>
<section class="card" id="secCmp" style="margin-bottom:14px"><h2>Erakondade kõrvutamine</h2>
<div class="filters"><label>Esimene<select id="cA"></select></label><label>Teine<select id="cB"></select></label></div><div class="cmp" id="cmp"></div></section>
<section class="card" id="secTable"><h2>Lubadused <span class="muted" id="count"></span></h2>
<div class="tablewrap"><table id="tbl"><thead><tr>
<th data-k="id">ID</th><th data-k="erakond">Erakond</th><th data-k="valdkond">Valdkond</th><th data-k="kokkuvote">Lubadus</th>
<th data-k="staatus">Staatus</th><th data-k="jarjepidevus">Järjepidevus</th><th data-k="taitmise_protsent" class="num">Täitmine %</th><th data-k="usaldusvaarsus">Usaldus</th>
</tr></thead><tbody></tbody></table></div></section>
</main>
<section class="card" id="downloads" style="margin:14px auto 30px;max-width:1500px"><h2>Loe rohkem ja lae alla</h2>
<p>Kui tahad rohkem teada, siis siit saad kõik auditi failid. Kõige lihtsam on alustada täielikust raportist (PDF).</p>
<ul class="dl">__DL__</ul>
<p class="muted">Kõik failid ja lähtekood on ka GitHubis: <a href="https://github.com/hexcon/valimislubaduste-audit-2023" target="_blank" rel="noopener">github.com/hexcon/valimislubaduste-audit-2023</a>.
Hääletuste algandmed: <a href="https://api.riigikogu.ee/" target="_blank" rel="noopener">Riigikogu avaandmete API</a>. Iga lubaduse allikad leiad, kui klõpsad tabelis lubaduse real.</p></section>
<div id="tip"></div>

<div id="tourHi"></div>
<div id="tourCard" role="dialog" aria-live="polite" aria-labelledby="tourTitle"><h3 id="tourTitle"></h3><div id="tourText"></div><div class="tdots" id="tourDots"></div>
<div class="tnav"><span class="tstep" id="tourStep"></span><button id="tourPrev">Tagasi</button><button id="tourNext" class="primary">Edasi</button></div>
<div style="text-align:right;margin-top:6px"><button id="tourClose" style="border:none;background:none;color:var(--text2);padding:2px 0;font-size:13px;text-decoration:underline">Sulge õpetus</button></div></div>
<div id="welcome" role="dialog" aria-labelledby="welT"><b id="welT">Esimest korda siin?</b><div>Vaata lühikest õpetust. See võtab umbes kaks minutit ja näitab, kuidas lehte lugeda.</div>
<div class="row"><button id="welYes" class="primary">Näita õpetust</button><button id="welNo">Ei, aitäh</button></div></div>
<dialog id="gloss"><h2>Sõnastik: mida need sõnad tähendavad?</h2><p class="muted">Lihtsad selgitused lehel kasutatud sõnadele.</p><dl>
<dt>Lubadus</dt><dd>Midagi, mida erakond kirjutas oma 2023. aasta valimisprogrammi, näiteks „tõstame pensioni”.</dd>
<dt>Kampaanialubadus</dt><dd>Lubadus, mille erakonna juht ütles enne valimisi näiteks telesaates. Neid näidatakse eraldi ja need ei mõjuta protsente.</dd>
<dt><span class="dot" style="background:var(--s1)"></span> Täidetud</dt><dd>Lubatud asi on tehtud. Seda kinnitab mõni usaldusväärne allikas.</dd>
<dt><span class="dot" style="background:var(--s2)"></span> Osaliselt täidetud</dt><dd>Osa on tehtud, aga mitte kõik. Näiteks lubati 100 eurot, tegelikult tuli 80.</dd>
<dt><span class="dot" style="background:var(--s3)"></span> Elluviimisel</dt><dd>Asi on töös: seadus on vastu võetud või raha eraldatud, aga tulemust veel pole.</dd>
<dt><span class="dot" style="background:var(--s4)"></span> Täitmata</dt><dd>Lubatut ei tehtud ja aeg on läbi või lubadusest loobuti.</dd>
<dt><span class="dot" style="background:var(--s5)"></span> Vastupidiselt tegutsetud</dt><dd>Erakond ise tegi lubadusele vastupidist. Näiteks lubas makse mitte tõsta, aga hääletas maksutõusu poolt.</dd>
<dt><span class="dot" style="background:var(--s6)"></span> Tähtaeg pole saabunud</dt><dd>Aega on veel. Kui tähtaega polnud öeldud, loeme tähtajaks märtsi 2027, mil praeguse Riigikogu aeg lõpeb.</dd>
<dt><span class="dot" style="background:var(--s7)"></span> Kontrollimatu</dt><dd>Me ei saanud kontrollida. Kas lubadus oli liiga üldine („teeme Eesti paremaks”) või ei leidnud me piisavalt infot. See EI tähenda, et lubadus jäi täitmata.</dd>
<dt><span class="dot" style="background:var(--s8)"></span> Enne valimisi täidetud</dt><dd>See asi oli juba enne 2023. aasta valimisi tehtud.</dd>
<dt>Valitsus ja opositsioon</dt><dd>Valitsuses olevad erakonnad saavad seadusi vastu võtta. Opositsioonis olevatel ei ole Riigikogus häälteenamust, nii et nad ei saa oma lubadusi üksi ellu viia.</dd>
<dt>Range täitmise määr</dt><dd>Mitu protsenti hinnatud lubadustest on täielikult täidetud.</dd>
<dt>Kaalutud täitmise määr</dt><dd>Nagu hinne. Täidetud lubadus annab 1 punkti, osaliselt täidetud pool punkti ja töös olev veerand punkti. Punktid jagatakse hinnatud lubaduste arvuga.</dd>
<dt>Järjepidevus</dt><dd>Kas erakond ise käitus nii, nagu lubas, näiteks kuidas ta Riigikogus hääletas. See on eraldi sellest, kas lubadus lõpuks täitus.</dd>
<dt>Hinnatav lubadus</dt><dd>Lubadus, mille kohta saab juba öelda, kas see täitus. Siia ei kuulu need, mille aeg pole veel käes, ega need, mida ei saanud kontrollida.</dd>
<dt>Usaldusväärsus</dt><dd>Kui kindlad me hinnangus oleme: kõrge, keskmine või madal. Madal tähendab, et allikaid oli vähe.</dd>
<dt>Allikas</dt><dd>Koht, kust info pärineb, näiteks Riigikogu koduleht või ERR-i uudis. Iga lubaduse juures on lingid.</dd>
</dl><div style="text-align:right"><button id="glossClose" class="primary">Sulge</button></div></dialog>
<dialog id="dlg"><div id="dlgBody"></div><div style="text-align:right;margin-top:12px"><button id="dlgClose">Sulge</button></div></dialog>
<script>
const DATA=__PAYLOAD__;
const PARTIES=["Reformierakond","EKRE","Keskerakond","Eesti 200","Isamaa","SDE"];
const GOV={"Reformierakond":"g","Eesti 200":"g","SDE":"m","EKRE":"o","Keskerakond":"o","Isamaa":"o"};
const ST=["TÄIDETUD","OSALISELT TÄIDETUD","ELLUVIIMISEL","TÄITMATA","VASTUPIDISELT TEGUTSETUD","TÄHTAEG POLE SAABUNUD","KONTROLLIMATU","ENNE VALIMISI TÄIDETUD"];
const STS=["Täidetud","Osaliselt","Elluviimisel","Täitmata","Vastupidiselt","Tähtaeg ees","Kontrollimatu","Enne valimisi"];
const ASS=ST.slice(0,5), W={"TÄIDETUD":1,"OSALISELT TÄIDETUD":.5,"ELLUVIIMISEL":.25};
const HEAT={"Maksud":["Maksupoliitika"],"Majandus":["Majandus ja ettevõtlus","Tööhõive ja palgad"],"Pensionid":["Pensionid"],"Pered":["Peretoetused ja sündimus"],
"Haridus":["Haridus","Kõrgharidus ja teadus","Eesti keel ja eestikeelne haridus"],"Tervishoid":["Tervishoid","Sotsiaalhoolekanne"],"Kaitse":["Riigikaitse","Siseturvalisus","Elanikkonnakaitse"],
"Energeetika":["Energeetika","Elektrihinnad"],"Regionaalpoliitika":["Regionaalpoliitika","Transport ja taristu","Põllumajandus"],"Riigirahandus":["Riigieelarve ja riigivõlg"]};
const $=s=>document.querySelector(s), esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const pcol=p=>`var(--p${PARTIES.indexOf(p)+1})`, scol=s=>`var(--s${ST.indexOf(s)+1})`;
const fmt=v=>v==null?"–":v.toFixed(1).replace(".",",");
let sortK="id",sortDir=1;
function stats(rs){const c={};ST.forEach(s=>c[s]=0);const j={"KOOSKÕLAS":0,"OSALISELT KOOSKÕLAS":0,"VASTUOLUS":0,"TÕENDAMATA":0};
 rs.forEach(r=>{c[r.staatus]++;j[r.jarjepidevus]=(j[r.jarjepidevus]||0)+1});
 const n=ASS.reduce((a,s)=>a+c[s],0), act=j["KOOSKÕLAS"]+j["OSALISELT KOOSKÕLAS"]+j["VASTUOLUS"];
 return {n:rs.length,c,j,ass:n,act,range:n?100*c["TÄIDETUD"]/n:null,kaalutud:n?100*(c["TÄIDETUD"]+.5*c["OSALISELT TÄIDETUD"]+.25*c["ELLUVIIMISEL"])/n:null,
 jarjep:act?100*(j["KOOSKÕLAS"]+.5*j["OSALISELT KOOSKÕLAS"])/act:null,vastup:act?100*j["VASTUOLUS"]/act:null}}
function filtered(){const p=$("#fParty").value,d=$("#fDom").value,s=$("#fStatus").value,g=$("#fGov").value,t=$("#fType").value,q=$("#q").value.trim().toLowerCase();
 return DATA.rows.filter(r=>(!p||r.erakond===p)&&(!d||r.valdkond===d)&&(!s||r.staatus===s)&&(!g||GOV[r.erakond]===g)&&(!t||r.tyyp===t)&&
 (!q||[r.id,r.kokkuvote,r.toendusmaterjal,r.pohjendus,r.alamvaldkond,r.valdkond].join(" ").toLowerCase().includes(q)))}
function tip(el,html){el.addEventListener("mousemove",e=>{const t=$("#tip");t.innerHTML=html;t.style.display="block";t.style.left=Math.min(e.clientX+12,innerWidth-330)+"px";t.style.top=(e.clientY+14)+"px"});
 el.addEventListener("mouseleave",()=>$("#tip").style.display="none")}
function badge(s){return `<span class="badge"><span class="dot" style="background:${scol(s)}"></span>${esc(STS[ST.indexOf(s)]||s)}</span>`}
function render(){const rs=filtered(), by={};PARTIES.forEach(p=>by[p]=stats(rs.filter(r=>r.erakond===p)));
 // stacked
 const st=$("#stack");st.innerHTML="";PARTIES.forEach(p=>{const s=by[p];if(!s.n)return;const row=document.createElement("div");row.className="brow";
  row.innerHTML=`<span>${esc(p)}</span><div class="bar"></div><span class="num muted">${s.n}</span>`;const bar=row.children[1];
  ST.forEach(x=>{if(!s.c[x])return;const sp=document.createElement("span");sp.style.cssText=`flex:${s.c[x]};background:${scol(x)}`;tip(sp,`<b>${esc(p)}</b><br>${esc(STS[ST.indexOf(x)])}: ${s.c[x]} (${fmt(100*s.c[x]/s.n)}%)`);bar.appendChild(sp)});st.appendChild(row)});
 $("#stackLegend").innerHTML=ST.map(s=>badge(s)).join("");
 // rates
 const m=$("#metric").value, rt=$("#rates");rt.innerHTML="";PARTIES.forEach(p=>{const s=by[p];if(!s.n)return;const v=s[m];const row=document.createElement("div");row.className="brow";
  row.innerHTML=`<span><span class="dot" style="background:${pcol(p)}"></span> ${esc(p)}</span><div><div class="hbar" style="width:${v==null?0:Math.max(v,0.5)}%;background:${pcol(p)}"></div></div><span class="num">${fmt(v)}</span>`;
  tip(row,`<b>${esc(p)}</b><br>${fmt(v)}% · hinnatavaid lubadusi ${s.ass} / ${s.n}, hinnatava tegevusega ${s.act}`);rt.appendChild(row)});
 $("#ratesNote").textContent=(m==="jarjep"||m==="vastup")?"Nimetajas ainult tõendatud tegevusega lubadused.":"Nimetajas ainult hinnatavad lubadused (täidetud, osaliselt, elluviimisel, täitmata, vastupidiselt).";
 // summary
 $("#summary").innerHTML=`<table><thead><tr><th>Erakond</th><th class="num">Kokku</th>${STS.map(s=>`<th class="num">${s}</th>`).join("")}<th class="num">Range %</th><th class="num">Kaalutud %</th><th class="num">Järjep. %</th><th class="num">Katvus %</th></tr></thead><tbody>`+
 PARTIES.filter(p=>by[p].n).map(p=>{const s=by[p];return `<tr><td>${esc(p)}</td><td class="num">${s.n}</td>${ST.map(x=>`<td class="num">${s.c[x]}</td>`).join("")}<td class="num">${fmt(s.range)}</td><td class="num">${fmt(s.kaalutud)}</td><td class="num">${fmt(s.jarjep)}</td><td class="num">${(DATA.meta[p]||{}).katvus??"–"}</td></tr>`}).join("")+"</tbody></table>";
 // heat
 const hk=Object.keys(HEAT);$("#heat").innerHTML=`<table class="heat"><thead><tr><th>Erakond</th>${hk.map(h=>`<th>${h}</th>`).join("")}</tr></thead><tbody>`+
 PARTIES.filter(p=>by[p].n).map(p=>`<tr><td style="text-align:left">${esc(p)}</td>`+hk.map(h=>{const s=stats(rs.filter(r=>r.erakond===p&&HEAT[h].includes(r.valdkond)));
  if(s.kaalutud==null)return `<td class="muted">– (0)</td>`;const a=s.kaalutud/100;return `<td class="h" style="background:color-mix(in srgb,#257de0 ${Math.round(a*85)}%,#efefef)">${Math.round(s.kaalutud)}% (${s.ass})</td>`}).join("")+"</tr>").join("")+"</tbody></table>";
 // compare
 const cmp=$("#cmp");cmp.innerHTML=[$("#cA").value,$("#cB").value].map(p=>{const s=by[p]||stats([]);return `<div><h2><span class="dot" style="background:${pcol(p)}"></span> ${esc(p)}</h2>
  <div class="cmp"><div><div class="kpi">${fmt(s.kaalutud)}%</div><div class="kpil">kaalutud täitmine</div></div><div><div class="kpi">${fmt(s.jarjep)}%</div><div class="kpil">järjepidevus</div></div>
  <div><div class="kpi">${s.c["TÄIDETUD"]} / ${s.ass}</div><div class="kpil">täidetud / hinnatavad</div></div><div><div class="kpi">${s.c["VASTUPIDISELT TEGUTSETUD"]}</div><div class="kpil">vastupidiselt tegutsetud</div></div>
  <div><div class="kpi">${s.c["KONTROLLIMATU"]}</div><div class="kpil">kontrollimatu</div></div><div><div class="kpi">${(DATA.meta[p]||{}).valitsuses??"–"}%</div><div class="kpil">perioodist valitsuses</div></div></div></div>`}).join("");
 // table
 const srt=[...rs].sort((a,b)=>{const x=a[sortK],y=b[sortK];if(x==null&&y==null)return 0;if(x==null)return 1;if(y==null)return -1;return (typeof x==="number"?x-y:String(x).localeCompare(String(y),"et",{numeric:true}))*sortDir});
 $("#count").textContent=`(${rs.length} / ${DATA.rows.length})`;
 $("#tbl tbody").innerHTML=srt.map(r=>`<tr class="row" data-id="${esc(r.id)}"><td>${esc(r.id)}</td><td>${esc(r.erakond)}</td><td>${esc(r.valdkond)}</td><td>${esc(r.kokkuvote)}</td><td>${badge(r.staatus)}</td><td>${esc(r.jarjepidevus)}</td><td class="num">${r.taitmise_protsent==null?"":Math.round(r.taitmise_protsent)}</td><td>${esc(r.usaldusvaarsus)}</td></tr>`).join("");
}
function detail(id){const r=DATA.rows.find(x=>x.id===id);if(!r)return;const row=(k,v)=>v==null||v===""?"":`<dt>${k}</dt><dd>${v}</dd>`;
 $("#dlgBody").innerHTML=`<h2>${esc(r.id)} · ${esc(r.erakond)}</h2><p>${esc(r.kokkuvote)}</p><dl>`+
 row("Staatus",badge(r.staatus))+row("Tüüp",esc(r.tyyp))+row("Valdkond",esc(r.valdkond)+(r.alamvaldkond?" · "+esc(r.alamvaldkond):""))+
 row("Viide originaalile",esc(r.originaalsonastus_viide))+row("Programm",r.allika_url?`<a href="${esc(r.allika_url)}" target="_blank" rel="noopener">${esc(r.allika_url)}</a>`:"")+
 row("Algväärtus",esc(r.algvaartus))+row("Sihtväärtus",r.sihtvaartus==null?"":esc(r.sihtvaartus)+" "+esc(r.mootuhik||""))+row("Tegelik väärtus",esc(r.tegelik_vaartus))+
 row("Täitmine %",r.taitmise_protsent==null?"":Math.round(r.taitmise_protsent))+row("Tähtaeg",esc(r.tahtaeg))+row("Hilinemine",esc(r.hilinemine))+
 row("Erakonna roll",esc(r.erakonna_roll))+row("Järjepidevus",esc(r.jarjepidevus))+row("Vastuolu liik",esc(r.vastuolu_liik))+
 row("Tõendusmaterjal",esc(r.toendusmaterjal))+row("Põhjendus",esc(r.pohjendus))+row("Usaldusväärsus",esc(r.usaldusvaarsus))+row("Viimane kontroll",esc(r.viimase_kontrolli_kuupaev))+
 row("Allikad",(r.allikate_urlid||[]).map(u=>`<a href="${esc(u)}" target="_blank" rel="noopener">${esc(u)}</a>`).join("<br>"))+"</dl>";$("#dlg").showModal()}
function csv(){const rs=filtered(),cols=Object.keys(DATA.rows[0]);const q=v=>'"'+String(Array.isArray(v)?v.join(" | "):v??"").replace(/"/g,'""')+'"';
 const blob=new Blob(["﻿"+[cols.join(";"),...rs.map(r=>cols.map(c=>q(r[c])).join(";"))].join("\r\n")],{type:"text/csv;charset=utf-8"});
 const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download="valimislubadused_filtreeritud.csv";a.click();URL.revokeObjectURL(a.href)}
function init(){const add=(sel,vals,lab)=>vals.forEach((v,i)=>{const o=document.createElement("option");o.value=v;o.textContent=lab?lab[i]:v;$(sel).appendChild(o)});
 const present=PARTIES.filter(p=>DATA.rows.some(r=>r.erakond===p));add("#fParty",present);add("#fDom",[...new Set(DATA.rows.map(r=>r.valdkond))].sort((a,b)=>a.localeCompare(b,"et")));add("#fStatus",ST,STS);
 add("#cA",present);add("#cB",present);$("#cB").selectedIndex=Math.min(1,present.length-1);
 ["#fParty","#fDom","#fStatus","#fGov","#fType","#metric","#cA","#cB"].forEach(s=>$(s).addEventListener("change",render));$("#q").addEventListener("input",render);
 $("#reset").onclick=()=>{["#fParty","#fDom","#fStatus","#fGov"].forEach(s=>$(s).value="");$("#fType").value="programm";$("#q").value="";render()};
 $("#csv").onclick=csv;$("#dlgClose").onclick=()=>$("#dlg").close();
 $("#tbl thead").addEventListener("click",e=>{const k=e.target.dataset.k;if(!k)return;sortDir=sortK===k?-sortDir:1;sortK=k;render()});
 $("#tbl tbody").addEventListener("click",e=>{const tr=e.target.closest("tr.row");if(tr)detail(tr.dataset.id)});
 $("#theme").onclick=()=>{const r=document.documentElement,cur=r.dataset.theme||(matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light");r.dataset.theme=cur==="dark"?"light":"dark"};
 render()}
init();

// ---------- Õpetus ----------
const SW=(i,t)=>`<span class="dot" style="background:var(--s${i})"></span><span>${t}</span>`;
const TOUR=[
 {sel:null,t:"Tere tulemast!",x:"<p>See leht näitab, kas erakonnad tegid seda, mida nad 2023. aasta Riigikogu valimistel lubasid.</p><p>Vaatasime läbi 715 lubadust kuuelt erakonnalt. Iga lubaduse juures on kirjas, mis juhtus ja kust see info pärit on.</p><p>Vajuta <b>Edasi</b>. Õpetuse saad iga hetk kinni panna.</p>"},
 {sel:"#warn",t:"Loe seda kõigepealt",x:"<p>Erakondi ei saa lihtsalt protsentide järgi pingeritta panna.</p><p>Valitsuses olnud erakond saab oma lubadusi ise ellu viia. Opositsioonis olev erakond ei saa, sest tal pole Riigikogus piisavalt hääli.</p>"},
 {sel:"#filters",t:"Vali, mida näha tahad",x:"<p>Siin saad valida ühe erakonna, ühe teema (näiteks pensionid) või ühe tulemuse. Kõik graafikud ja tabelid muutuvad kohe.</p><p>Vajuta <b>Näita mulle</b>, ja ma valin teemaks „Pensionid”.</p>",
  act:"Näita mulle",do:()=>{$("#fDom").value="Pensionid";render()}},
 {sel:"#q",t:"Otsi sõna järgi",x:"<p>Kirjuta siia sõna, näiteks <b>käibemaks</b> või <b>lastetoetus</b>. Alles jäävad ainult need lubadused, kus see sõna on.</p>",
  act:"Näita mulle",do:()=>{$("#fDom").value="";$("#q").value="käibemaks";render()}},
 {sel:"#secStack",t:"Mis lubadustest sai?",x:"<p>Iga rida on üks erakond. Mida pikem värviline tükk, seda rohkem selliseid lubadusi.</p><div class='swatches'>"+SW(1,"Roheline: tehtud")+SW(2,"Kollane: osaliselt tehtud")+SW(3,"Sinine: töös")+SW(4,"Punane: ei tehtud, aeg läbi")+SW(5,"Must: erakond tegi ise vastupidist")+SW(6,"Oranž: aega on veel")+SW(7,"Hall: ei saanud kontrollida")+"</div><p>Vii hiir värvilise tüki peale, et näha täpset arvu.</p>",
  pre:()=>{$("#q").value="";render()}},
 {sel:"#secRates",t:"Erakondade tulemus protsentides",x:"<p>Mida pikem tulp, seda rohkem lubadusi täitus.</p><p>Ülevalt saad valida, mida mõõta. <b>Järjepidevus</b> näitab, kas erakond ise käitus lubaduse järgi, näiteks kuidas ta hääletas.</p>"},
 {sel:"#secSummary",t:"Sama info numbritena",x:"<p>Siin on iga erakonna kohta täpsed arvud: mitu lubadust täideti, mitu jäi täitmata ja nii edasi.</p><p>Viimane veerg <b>Katvus</b> näitab, kui suure osa erakonna lubadustest me läbi vaatasime.</p>"},
 {sel:"#secHeat",t:"Teemade kaupa",x:"<p>Mida tumedam sinine, seda rohkem lubadusi selles teemas täitus.</p><p>Sulgudes on, mitu lubadust selles teemas hinnata sai. Kui see arv on väike (1 või 2), ära tee sellest suuri järeldusi.</p>"},
 {sel:"#secCmp",t:"Pane kaks erakonda kõrvuti",x:"<p>Vali kaks erakonda ja vaata nende tulemusi kõrvuti.</p><p>All on ka kirjas, kui suure osa ajast erakond oli valitsuses.</p>"},
 {sel:"#secTable",t:"Kõik lubadused ükshaaval",x:"<p>Siin on iga lubadus eraldi. Klõpsa real, et näha täpsemalt: mida lubati, mis juhtus ja kust info pärit on.</p><p>Vajuta <b>Näita mulle</b>, ja ma avan ühe lubaduse.</p>",
  act:"Näita mulle",do:()=>{const tr=document.querySelector("#tbl tbody tr.row");if(tr){endTour(true);detail(tr.dataset.id);$("#dlg").addEventListener("close",()=>{if(resumeAt!=null){const i=resumeAt;resumeAt=null;startTour(i)}},{once:true});resumeAt=TI+1}}},
 {sel:"#csv",t:"Laadi andmed alla",x:"<p>See nupp laadib praegu nähtavad lubadused alla failina, mille saad avada Excelis.</p>"},
 {sel:"#downloads",t:"Tahad rohkem lugeda?",x:"<p>Lehe lõpus saad alla laadida täieliku raporti (PDF), Exceli tabeli ja Riigikogu hääletused.</p><p>Kõige lihtsam on alustada PDF-raportist. Selle nupu leiad ka lehe ülaosast: <b>Lae alla</b>.</p>"},
 {sel:"#glossBtn",t:"Ei tea, mida mõni sõna tähendab?",x:"<p>Vajuta <b>Sõnastik</b>. Seal on kõik lehe sõnad lihtsalt lahti seletatud.</p>"},
 {sel:"#tourBtn",t:"Valmis!",x:"<p>Nüüd oskad lehte kasutada.</p><p>Õpetuse saad alati uuesti avada nupust <b>Kuidas lehte kasutada?</b></p>"},
];
let TI=0,resumeAt=null;
function placeTour(){const st=TOUR[TI],hi=$("#tourHi"),card=$("#tourCard");
 const el=st.sel&&document.querySelector(st.sel);const vw=innerWidth,vh=innerHeight;
 if(!el){hi.style.display="block";hi.style.cssText+=`;left:${vw/2}px;top:${vh/2}px;width:0;height:0`;card.style.left=Math.max(12,(vw-card.offsetWidth)/2)+"px";card.style.top=Math.max(12,(vh-card.offsetHeight)/2)+"px";return}
 const r=el.getBoundingClientRect(),pad=6;hi.style.display="block";
 hi.style.left=(r.left-pad)+"px";hi.style.top=(r.top-pad)+"px";hi.style.width=(r.width+2*pad)+"px";hi.style.height=(Math.min(r.height,vh-20)+2*pad)+"px";
 const ch=card.offsetHeight,cw=card.offsetWidth,vt=Math.max(r.top,8);let top,left;
 if(r.bottom+14+ch<=vh-8){top=r.bottom+14;left=Math.min(Math.max(12,r.left),vw-cw-12)}
 else if(r.top-ch-14>=8){top=r.top-ch-14;left=Math.min(Math.max(12,r.left),vw-cw-12)}
 else if(r.right+14+cw<=vw-8){left=r.right+14;top=Math.min(Math.max(8,vt),vh-ch-8)}
 else if(r.left-cw-14>=8){left=r.left-cw-14;top=Math.min(Math.max(8,vt),vh-ch-8)}
 else{left=Math.max(12,vw-cw-16);top=Math.max(8,vh-ch-12)}
 card.style.left=left+"px";card.style.top=top+"px"}
function showStep(){const st=TOUR[TI];if(st.pre)st.pre();
 $("#tourTitle").textContent=st.t;$("#tourText").innerHTML=st.x+(st.act?`<button class="tdo" id="tourDo">${st.act}</button>`:"");
 $("#tourStep").textContent=`Samm ${TI+1} / ${TOUR.length}`;$("#tourDots").innerHTML=TOUR.map((_,i)=>`<span class="${i===TI?"on":""}"></span>`).join("");
 $("#tourPrev").disabled=TI===0;$("#tourNext").textContent=TI===TOUR.length-1?"Lõpeta":"Edasi";
 if(st.act)$("#tourDo").onclick=()=>{st.do();setTimeout(placeTour,60)};
 const el=st.sel&&document.querySelector(st.sel);if(el)el.scrollIntoView({block:"center",behavior:"auto"});
 $("#tourCard").style.display="block";requestAnimationFrame(placeTour);$("#tourNext").focus()}
function startTour(i=0){$("#welcome").style.display="none";TI=i;showStep();try{localStorage.setItem("tourSeen","1")}catch(e){}}
function endTour(keep){$("#tourCard").style.display="none";$("#tourHi").style.display="none";if(!keep){}}
$("#tourBtn").onclick=()=>startTour(0);
$("#tourNext").onclick=()=>{if(TI<TOUR.length-1){TI++;showStep()}else endTour()};
$("#tourPrev").onclick=()=>{if(TI>0){TI--;showStep()}};
$("#tourClose").onclick=()=>endTour();
addEventListener("resize",()=>{if($("#tourCard").style.display==="block")placeTour()});
addEventListener("scroll",()=>{if($("#tourCard").style.display==="block")placeTour()},{passive:true});
addEventListener("keydown",e=>{if($("#tourCard").style.display!=="block")return;if(e.key==="Escape")endTour();else if(e.key==="ArrowRight")$("#tourNext").click();else if(e.key==="ArrowLeft")$("#tourPrev").click()});
$("#glossBtn").onclick=()=>$("#gloss").showModal();$("#glossClose").onclick=()=>$("#gloss").close();
$("#welYes").onclick=()=>startTour(0);$("#welNo").onclick=()=>{$("#welcome").style.display="none";try{localStorage.setItem("tourSeen","1")}catch(e){}};
let seen=false;try{seen=localStorage.getItem("tourSeen")==="1"}catch(e){}
if(!seen)setTimeout(()=>{$("#welcome").style.display="block"},600);
</script></body></html>"""
out = os.path.join(OUT, "Erakondade_valimislubaduste_dashboard.html")
open(out, "w", encoding="utf-8").write(HTML.replace("__PAYLOAD__", payload).replace("__DL__", DL))
print("salvestatud", out, os.path.getsize(out), "baiti")
