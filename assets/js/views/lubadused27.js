// Leht "Lubadused 2027": erakondade ülevaade, arvutuse selgitus, lubaduste tabel ja detailvaade.
import { $, esc, safeUrl, fmt } from "../util.js";
import { statusBadge } from "./charts.js";
import { isEn, partyName, domainName, dateFmt, summaryOf } from "../i18n.js";

const T27 = {
  et: {
    party: "Erakond", all: "Kõik", domain: "Valdkond", before: "Kas varem lubatud?", chance: "Tõenäosus", search: "Otsing",
    searchPh: "Otsi lubadustest ja varasematest lubadustest", reset: "Lähtesta", csv: "Ekspordi CSV",
    prevOpts: { sama: "Sama lubadus varem", sarnane: "Ainult sarnane varem", vastu: "Varem vastupidine", uus: "Varasemat ei leidnud" },
    probOpts: { 20: "20% või rohkem", 10: "10–19%", 0: "Alla 10%" },
    hWarn: "Loe enne tõlgendamist.",
    warn: "Protsent näitab, kui tõenäoliselt saab lubadus täielikult tehtud järgmise Riigikogu ajal (märts 2027 kuni märts 2031). See on arvutuslik hinnang, mitte ennustus ühe lubaduse kohta ega valimissoovitus. Erakondade nimekirjad ei ole võrdselt valmis: vaata tabelis veergu „Allika seis”.",
    hParties: "Erakonnad enne 2027. aasta valimisi",
    cols: { n: "Lubadusi", state: "Allika seis", poll: "Toetus %", seats: "Kohti (hinnang)", gov: "Valitsuses %", avg: "Keskmine tõenäosus %", same: "Varem sama lubanud" },
    notRun: "Ei kandideeri.",
    partiesNote: (d) => `Seis ${d}. Toetus on kolme küsitlusfirma viimase küsitluse keskmine. „Valitsuses” on arvutuslik võimalus, et erakond pääseb pärast valimisi valitsusse. Keskmine tõenäosus sõltub kõige rohkem sellest, mitte lubaduste headusest.`,
    scope: "Loeme lubaduseks selle, mida erakond ütleb oma valimismaterjalis: programmis, volikogu avalduses, teemalehel või juhi valimiskõnes. Eelnõu või nõue praegusele valitsusele üksi ei loe. Kogusime nende erakondade lubadused, kelle toetus küsitlustes ulatub künnise lähedale või üle selle. Teine tehisintellekti agent kontrollis algallikast 62 kirjet. Neljas oli viga ja need on parandatud. Ülejäänud kirjeid ei ole teist korda kontrollitud.",
    hMethod: "Kuidas protsent arvutatakse?",
    hList: "Lubadused 2027", id: "ID", promise: "Lubadus", prev: "Varem lubatud", p: "Tehtud %", p2: "Vähemalt osaliselt %",
    none: "Ühtegi lubadust ei leitud. Muuda filtreid.", copy: "Kopeeri link",
    same: "sama lubadus", similar: "sarnane lubadus", opposite: "vastupidine seisukoht", noPrev: "Me ei leidnud, et erakond oleks seda varem lubanud. See ei tõesta, et ta ei ole.",
    dPrev: "Kus on sellest varem räägitud?", dCalc: "Kuidas see protsent tuli?", open23: "Ava 2023. aasta lubadus",
    src: "Allikas", srcDate: "Allika kuupäev", more: "Veel allikaid", target: "Sihtväärtus", deadline: "Tähtaeg", note: "Märkus", where: "Viide allikas",
    c1: "Erakond, kes seda lubab, pääseb valitsusse", c1s: (l) => `Erakond ise või sama lubaduse andnud partner (${l}) pääseb valitsusse`,
    c2: "Tõenäosus, et lubadus saab siis tehtud", c3: "Tõenäosus, kui ta jääb valitsusest välja", c4: "Kokku", c5: "Usutav vahemik", c6: "Vähemalt osaliselt tehtud",
    late: "Lubaduse tähtaeg on pärast 2031. aasta märtsi. Protsent näitab, kas see saab valmis juba enne seda.",
    against: (l) => `Samas küsimuses lubab vastupidist: ${l}. Valitsust, kus mõlemad koos on, loeme lubadusele takistuseks.`,
    constit: "See lubadus vajab põhiseaduse muutmist. Selleks on ühe Riigikogu ajal vaja vähemalt 61 häält. Seepärast loeme ainult valitsusi, millel on vähemalt 61 kohta.",
    past: "Erakond lubas sama 2023. aastal ja oli siis valitsuses. Tolle lubaduse tulemus on arvutuses sees.",
    type: { programm: "programm või selle eelnõu", kampaania: "kampaanialubadus" }, tp: "Tüüp",
  },
  en: {
    party: "Party", all: "All", domain: "Area", before: "Promised before?", chance: "Probability", search: "Search",
    searchPh: "Search promises and earlier promises", reset: "Reset", csv: "Export CSV",
    prevOpts: { sama: "Same promise before", sarnane: "Only a similar one before", vastu: "Opposite before", uus: "No earlier one found" },
    probOpts: { 20: "20% or more", 10: "10–19%", 0: "Below 10%" },
    hWarn: "Read this first.",
    warn: "The percentage shows how likely it is that a promise is fully done during the next Riigikogu (March 2027 to March 2031). It is a calculated estimate. It is not a forecast for one promise and not voting advice. The parties' lists are not equally complete: see the column “Source status”.",
    hParties: "Parties before the 2027 election",
    cols: { n: "Promises", state: "Source status", poll: "Support %", seats: "Seats (estimate)", gov: "In government %", avg: "Mean probability %", same: "Same promise before" },
    notRun: "Does not run.",
    partiesNote: (d) => `As of ${d}. Support is the mean of the latest poll from three pollsters. “In government” is the calculated chance that the party joins the government after the election. The mean probability depends mostly on this, not on how good the promises are.`,
    scope: "We count what a party says in its election material: programme, council statement, topic page or election speech of its leader. A bill or a demand to the current government alone does not count. We collected the promises of the parties whose poll support is near or above the threshold. A second AI agent checked 62 entries against the sources. Four had an error, now corrected. The other entries have not had a second check.",
    hMethod: "How is the percentage calculated?",
    hList: "Promises 2027", id: "ID", promise: "Promise", prev: "Promised before", p: "Done %", p2: "At least partly %",
    none: "No promises found. Change the filters.", copy: "Copy link",
    same: "same promise", similar: "similar promise", opposite: "opposite position", noPrev: "We did not find that the party promised this before. This does not prove that it did not.",
    dPrev: "Where was this said before?", dCalc: "Where does this percentage come from?", open23: "Open the 2023 promise",
    src: "Source", srcDate: "Date of source", more: "More sources", target: "Target", deadline: "Deadline", note: "Note", where: "Reference in source",
    c1: "The party that makes the promise joins the government", c1s: (l) => `The party, or a partner with the same promise (${l}), joins the government`,
    c2: "Probability that the promise is then done", c3: "Probability if it stays out of government", c4: "Total", c5: "Plausible range", c6: "At least partly done",
    late: "The deadline of this promise is after March 2031. The percentage shows whether it is done before that date.",
    against: (l) => `Promises the opposite on this question: ${l}. We treat a government that includes both as a block on the promise.`,
    constit: "This promise needs a change of the constitution. Within one Riigikogu this takes at least 61 votes. So we count only governments with at least 61 seats.",
    past: "The party made the same promise in 2023 and was then in government. The result of that promise is part of the calculation.",
    type: { programm: "programme or its draft", kampaania: "campaign promise" }, tp: "Type",
  },
}[isEn ? "en" : "et"];

const NAMES = { REF: "Reformierakond", EKRE: "EKRE", KESK: "Keskerakond", ISA: "Isamaa", SDE: "SDE", PAR: "Parempoolsed", E200: "Eesti 200" };
const COLORS = { REF: 1, EKRE: 2, KESK: 3, E200: 4, ISA: 5, SDE: 6, PAR: 7 };
const codeName = (k) => partyName(NAMES[k]);
const names = (l) => l.map(codeName).join(", ");
const L = (o, k) => (isEn && o[k + "_en"] ? o[k + "_en"] : o[k]);
const KUS_EN = { programm: "election programme", koalitsioonileping: "coalition agreement", "eelnõu": "bill", avaldus: "statement", "KOV programm": "local election programme", "Euroopa programm": "European election programme" };
const where = (k) => (isEn ? KUS_EN[k] || k : k);
const dot = (k) => `<span class="dot" style="background:var(--p${COLORS[k]})"></span>`;
const link = (u, text) => {
  const s = safeUrl(u);
  return s ? `<a href="${esc(s)}" target="_blank" rel="noopener">${esc(text || s)}</a>` : "";
};

export const is2027 = (id) => /27-\d+$/.test(id);

// Varasemate lubaduste kokkuvõte: tugevaim seos otsustab.
const rel = (r, s) => r.varem.filter((v) => v.seos === s);
export const prevKind = (r) => (rel(r, "SAMA").length ? "sama" : rel(r, "SARNANE").length ? "sarnane" : rel(r, "VASTUPIDINE").length ? "vastu" : "uus");
const years = (l) => [...new Set(l.map((v) => String(v.aasta)))].sort().reverse().join(", ");
function prevCell(r) {
  const out = [];
  if (rel(r, "SAMA").length) out.push(`<b>${esc(years(rel(r, "SAMA")))}</b>`);
  if (rel(r, "SARNANE").length) out.push(`<span class="muted">${T27.similar}: ${esc(years(rel(r, "SARNANE")))}</span>`);
  if (rel(r, "VASTUPIDINE").length) out.push(`<span class="opp">${T27.opposite}: ${esc(years(rel(r, "VASTUPIDINE")))}</span>`);
  return out.join("<br>") || "–";
}

const band = (p) => (p >= 20 ? "20" : p >= 10 ? "10" : "0");

export function filter27(rows, s) {
  const q = s.q27.trim().toLowerCase();
  return rows.filter((r) =>
    (!s.party27 || r.erakond === s.party27) && (!s.dom27 || r.valdkond === s.dom27) &&
    (!s.prev27 || prevKind(r) === s.prev27) && (!s.prob27 || band(r.p) === s.prob27) &&
    (!q || [r.id, r.kokkuvote, r.kokkuvote_en, r.viide, ...r.varem.flatMap((v) => [v.kirjeldus, v.kirjeldus_en, v.kus])].some((x) => x && x.toLowerCase().includes(q))));
}

function options(values, labels, any = T27.all) {
  return `<option value="">${any}</option>` + values.map((v, i) => `<option value="${esc(v)}">${esc(labels[i])}</option>`).join("");
}

// Lehe raam. Joonistatakse üks kord.
export function render27Shell(el, data) {
  const parties = data.meta.erakonnad.filter((e) => e.toetus != null);
  const doms = [...new Set(data.read.map((r) => r.valdkond))].sort((a, b) => domainName(a).localeCompare(domainName(b), isEn ? "en" : "et"));
  const c = T27.cols;
  const num = (h) => `<th class="num">${h}</th>`;
  el.innerHTML = `<div class="warn" id="warn27"><b>${T27.hWarn}</b> ${T27.warn}</div>
<section class="card gap" id="secParties27"><h2>${T27.hParties}</h2><div class="xwrap"><table class="plain"><thead><tr><th>${T27.party}</th>${num(c.n)}<th>${c.state}</th>${num(c.poll)}${num(c.seats)}${num(c.gov)}${num(c.avg)}${num(c.same)}</tr></thead><tbody>${data.meta.erakonnad.map((e) => partyRow(e, data.read)).join("")}</tbody></table></div>
<p class="muted">${T27.partiesNote(data.meta.seis)}</p>
<p class="muted">${T27.scope}</p></section>
<section class="card gap" id="secMethod27"><h2>${T27.hMethod}</h2>${method(data)}</section>
<div class="filters" id="filters27">
<label>${T27.party}<select id="f27Party">${options(parties.map((e) => e.nimi), parties.map((e) => partyName(e.nimi)))}</select></label>
<label>${T27.domain}<select id="f27Dom">${options(doms, doms.map(domainName))}</select></label>
<label>${T27.before}<select id="f27Prev">${options(Object.keys(T27.prevOpts), Object.values(T27.prevOpts))}</select></label>
<label>${T27.chance}<select id="f27Prob">${options(["20", "10", "0"], [T27.probOpts[20], T27.probOpts[10], T27.probOpts[0]])}</select></label>
<label>${T27.search}<input type="search" id="q27" placeholder="${T27.searchPh}"></label>
<button id="reset27" type="button">${T27.reset}</button><button id="csv27" type="button">${T27.csv}</button></div>
<section class="card" id="secTable27"><h2>${T27.hList} <span class="muted" id="count27"></span></h2>
<div class="tablewrap"><table id="tbl27"><thead><tr><th data-k="id">${T27.id}</th><th data-k="erakond">${T27.party}</th><th data-k="valdkond">${T27.domain}</th><th data-k="kokkuvote">${T27.promise}</th><th data-k="prev">${T27.prev}</th><th data-k="p" class="num">${T27.p}</th><th data-k="p2" class="num">${T27.p2}</th></tr></thead><tbody></tbody></table></div></section>`;
}

function partyRow(e, all) {
  const name = `<td class="nw">${dot(e.kood)} ${link(e.url, partyName(e.nimi)) || esc(partyName(e.nimi))}</td>`;
  if (e.toetus == null) return `<tr>${name}<td class="num">–</td><td colspan="6">${T27.notRun} ${esc(L(e, "seis"))}</td></tr>`;
  const rows = all.filter((r) => r.erakond === e.nimi);
  const avg = rows.reduce((s, r) => s + r.p, 0) / rows.length;
  return `<tr>${name}<td class="num">${rows.length}</td><td>${esc(L(e, "seis"))}</td><td class="num">${fmt(e.toetus)}</td><td class="num">${e.kohad}</td><td class="num">${e.voim}</td><td class="num">${Math.round(avg)}</td><td class="num">${rows.filter((r) => prevKind(r) === "sama").length}</td></tr>`;
}

function method({ meta, read }) {
  const k = meta.kontroll, prm = meta.parameetrid;
  const ex = read.filter((r) => !r.varasem && !r.samad && !r.vastu && !r.pohiseadus).sort((a, b) => b.pv - a.pv)[0] || read[0];
  const pct = (x) => Math.round(x * 100);
  const cal = (o) => o.ruhmad.map((g) => `<td class="num">${g.ennustus} / ${g.tegelik}</td>`).join("");
  const gov = meta.valitsused.slice(0, 8).map((v) => `<li>${esc(names(v.liikmed))}: ${fmt(v.kaal)}%</li>`).join("");
  const excl = meta.valistused.map((v) => `${link(v.url, `${codeName(v.kes)} → ${codeName(v.keda)}`)}`).join(", ");
  const sens = meta.erakonnad.filter((e) => e.tundlikkus).map((e) => `<tr><td>${esc(partyName(e.nimi))}</td>${Object.keys(e.tundlikkus).sort().map((s) => `<td class="num">${e.tundlikkus[s]}</td>`).join("")}</tr>`).join("");
  const polls = meta.kysitlused.map((q) => `${esc(q.firma)} (${esc(q.aeg)})`).join(", ");
  const calc = `${ex.pv}% × ${ex.pg}% + ${100 - ex.pv}% × ${ex.po}% ≈ <b>${ex.p}%</b>`;
  if (isEn) return `<p>The formula is the same for every party:</p>
<p class="formula">probability = chance to govern × rate in government + chance to stay out × rate in opposition</p>
<p>Example ${esc(ex.id)} (${esc(partyName(ex.erakond))}): ${calc}</p>
<details class="explain"><summary>Details: data, assumptions and check</summary>
<p><b>1. Who governs?</b> We take the mean of three polls: ${polls} (${link(meta.kysitlused_allikas, "table of polls")}). We add a random polling error (${prm.vea_sd} points at 25% support) and repeat the election ${prm.simu.toLocaleString("en")} times on the computer. Each time we apply the 5% threshold and divide 101 seats. With the 2023 votes, this seat formula gives the real 2023 result exactly. Then we list every government with at least 51 seats in which each party is needed.</p>
<p>Some parties exclude each other: ${excl}. Each broken exclusion divides the weight of that government by ${1 / prm.valistuse_kaal}. We do not use zero, because the government also changed in the middle of the last three terms. The most likely governments:</p><ul>${gov}</ul>
<p><b>2. How often are such promises kept?</b> A statistical model learned from ${k.taidetud.n} promises of 2023 on the first tab. It uses: government or opposition, type of promise (law, money, construction, social result and so on), cost, how concrete it is, whether it depends on other countries or the market, and a deadline after the term. An AI coded these features without the party name. We checked this with 60 promises that two coders rated separately: the type matched in 72% and concreteness in 95% of them.</p>
<p><b>3. Same promise elsewhere.</b> If another party promises the same, the promise can also be done when that party governs. If a partner promises the opposite, we use the opposition rate. If a promise needs a change of the constitution, we count only governments with at least 61 seats.</p>
<p><b>4. Earlier result.</b> If the party was in government in 2023–2026 and made the same promise, the result of that promise moves the rate in government. It counts as one observation against ${prm.m} from the model.</p>
<p><b>Does it work?</b> We hid one tenth of the 2023 promises at a time and predicted them. Predicted % / real %, from the least to the most likely fifth:</p>
<div class="xwrap"><table class="plain"><tbody><tr><td>Fully done</td>${cal(k.taidetud)}</tr><tr><td>At least partly</td>${cal(k.osaliselt)}</tr></tbody></table></div>
<p>The general level is right. The model separates single promises only moderately: it ranks a kept promise above a broken one in ${pct(k.taidetud.auc)}% of pairs (50% is chance). Its error (Brier score) is ${k.taidetud.brier}. If every promise got the same mean, the error would be ${k.taidetud.brier_keskmine}. When a whole party is hidden, the gain almost disappears (${k.taidetud.brier_erakond_valjas} against ${k.taidetud.brier_erakond_valjas_keskmine}).</p>
<p><b>What if exclusions are strict, or weaker?</b> Mean probability of a party's promises when a broken exclusion has the weight 0, 0.25 or 0.5:</p>
<div class="xwrap"><table class="plain"><thead><tr><th>Party</th><th class="num">0</th><th class="num">0.25 (used)</th><th class="num">0.5</th></tr></thead><tbody>${sens}</tbody></table></div>
<p><b>Limits.</b> Promises that were in progress or not yet due in December 2026 count as not done. So the percentage is more likely too low, most of all for promises to keep something (for example pension indexation). The 2023 data come from one term only. The model does not know the state budget, a crisis or the skill of a minister. A low percentage does not mean that a promise is bad or that the party lies.</p></details>`;
  return `<p>Valem on kõigil erakondadel sama:</p>
<p class="formula">tõenäosus = võimalus valitseda × täitmise määr valitsuses + võimalus välja jääda × täitmise määr opositsioonis</p>
<p>Näide ${esc(ex.id)} (${esc(partyName(ex.erakond))}): ${calc}</p>
<details class="explain"><summary>Täpsemalt: andmed, eeldused ja kontroll</summary>
<p><b>1. Kes valitseb?</b> Võtame kolme küsitluse keskmise: ${polls} (${link(meta.kysitlused_allikas, "küsitluste tabel")}). Lisame juhusliku küsitlusvea (${prm.vea_sd} protsendipunkti 25% toetuse juures) ja kordame valimisi arvutis ${prm.simu.toLocaleString("et")} korda. Iga kord rakendame 5% künnist ja jagame 101 kohta. 2023. aasta häältega annab see kohtade valem täpselt 2023. aasta tegeliku tulemuse. Siis loetleme kõik vähemalt 51 kohaga valitsused, kus iga erakond on vajalik.</p>
<p>Mõned erakonnad välistavad üksteist: ${excl}. Iga rikutud välistus jagab selle valitsuse kaalu ${1 / prm.valistuse_kaal}-ga. Nulli me ei kasuta, sest valitsus vahetus ka kolme viimase Riigikogu ajal keset perioodi. Kõige tõenäolisemad valitsused:</p><ul>${gov}</ul>
<p><b>2. Kui tihti selliseid lubadusi täidetakse?</b> Statistiline mudel õppis esimese lehe ${k.taidetud.n} lubadusest, mis anti 2023. aastal. Mudel arvestab: kas valitsus või opositsioon, lubaduse liik (seadus, raha, ehitis, ühiskonna näitaja jne), maksumus, konkreetsus, sõltuvus välisriikidest või turust ja tähtaeg pärast perioodi lõppu. Need tunnused määras tehisintellekt ilma erakonna nimeta. Kontrollisime seda 60 kirjega, mille kaks kodeerijat hindasid eraldi: liik langes kokku 72% ja konkreetsus 95% kirjetest.</p>
<p><b>3. Sama lubadus mujal.</b> Kui sama lubab ka teine erakond, saab lubadus tehtud ka siis, kui valitseb tema. Kui partner lubab vastupidist, kasutame opositsiooni määra. Kui lubadus vajab põhiseaduse muutmist, loeme ainult valitsusi, millel on vähemalt 61 kohta.</p>
<p><b>4. Varasem tulemus.</b> Kui erakond oli 2023.–2026. aastal valitsuses ja lubas sama, muudab tolle lubaduse tulemus valitsuse määra. See loeb ühe vaatlusena mudeli ${prm.m} vastu.</p>
<p><b>Kas see töötab?</b> Peitsime korraga kümnendiku 2023. aasta lubadustest ja ennustasime neid. Ennustatud % / tegelik %, kõige vähem tõenäolisest viiendikust kõige tõenäolisemani:</p>
<div class="xwrap"><table class="plain"><tbody><tr><td>Täielikult tehtud</td>${cal(k.taidetud)}</tr><tr><td>Vähemalt osaliselt</td>${cal(k.osaliselt)}</tr></tbody></table></div>
<p>Üldine tase on õige. Üksikuid lubadusi eristab mudel mõõdukalt: ta paneb täidetud lubaduse täitmata omast ettepoole ${pct(k.taidetud.auc)}% paaridest (50% oleks juhus). Viga (Brieri skoor) on ${fmt4(k.taidetud.brier)}. Kui kõik lubadused saaksid sama keskmise, oleks viga ${fmt4(k.taidetud.brier_keskmine)}. Kui peita terve erakond, kaob võit peaaegu ära (${fmt4(k.taidetud.brier_erakond_valjas)} ja ${fmt4(k.taidetud.brier_erakond_valjas_keskmine)}).</p>
<p><b>Mis siis, kui välistused kehtivad täielikult või nõrgemalt?</b> Erakonna lubaduste keskmine tõenäosus, kui rikutud välistuse kaal on 0, 0,25 või 0,5:</p>
<div class="xwrap"><table class="plain"><thead><tr><th>Erakond</th><th class="num">0</th><th class="num">0,25 (kasutusel)</th><th class="num">0,5</th></tr></thead><tbody>${sens}</tbody></table></div>
<p><b>Piirangud.</b> Lubadused, mis olid 2026. aasta detsembris töös või mille tähtaeg oli ees, loeme tegemata lubadusteks. Seepärast on protsent pigem liiga väike, eriti lubadustel midagi alles hoida (näiteks pensionide indekseerimine). Andmed on ainult ühest Riigikogu perioodist. Mudel ei tea riigieelarve seisu, kriise ega ministri oskusi. Väike protsent ei tähenda, et lubadus on halb või et erakond valetab.</p></details>`;
}
const fmt4 = (v) => String(v).replace(".", ",");

const bar = (r) => `<span class="pbar" title="${r.vahemik[0]}–${r.vahemik[1]}%"><span style="width:${r.p}%"></span></span>${r.p}`;

export function render27Table(rows, total, sortK, dir) {
  const ord = { sama: 0, sarnane: 1, vastu: 2, uus: 3 };
  const val = { prev: (r) => ord[prevKind(r)], p: (r) => r.p + r.p2 / 1000, kokkuvote: summaryOf }[sortK] || ((r) => r[sortK]);
  const sorted = [...rows].sort((a, b) => {
    const x = val(a), y = val(b);
    return ((typeof x === "number" ? x - y : String(x).localeCompare(String(y), "et", { numeric: true })) || a.id.localeCompare(b.id, "et", { numeric: true })) * dir;
  });
  $("#count27").textContent = `(${rows.length} / ${total})`;
  $("#tbl27 tbody").innerHTML = sorted.map((r) => `<tr class="row" tabindex="0" data-id="${esc(r.id)}"><td class="nw">${esc(r.id)}</td><td>${esc(partyName(r.erakond))}</td><td>${esc(domainName(r.valdkond))}</td><td class="txt">${esc(summaryOf(r))}</td><td data-l="${T27.prev}">${prevCell(r)}</td><td class="num nw" data-l="${T27.p}">${bar(r)}</td><td class="num" data-l="${T27.p2}">${r.p2}</td></tr>`).join("") ||
    `<tr><td colspan="7" class="muted">${T27.none}</td></tr>`;
}

export function render27Detail(r, meta) {
  const row = (k, v) => (v == null || v === "" ? "" : `<dt>${k}</dt><dd>${v}</dd>`);
  const relName = { SAMA: T27.same, SARNANE: T27.similar, VASTUPIDINE: T27.opposite };
  const state = meta.erakonnad.find((e) => e.nimi === r.erakond);
  const prev = r.varem.length
    ? `<ul class="prev">${r.varem.map((v) => `<li><b>${esc(v.aasta)}</b> · ${esc(where(v.kus))} · <span class="${v.seos === "VASTUPIDINE" ? "opp" : "muted"}">${relName[v.seos] || ""}</span>${v.staatus ? ` · ${statusBadge(v.staatus)}` : ""}<br>${esc(L(v, "kirjeldus"))}<br>${[link(v.url), v.staatus ? `<a href="#id=${esc(v.id2023)}" data-open="${esc(v.id2023)}">${T27.open23} ${esc(v.id2023)}</a>` : ""].filter(Boolean).join("<br>")}</li>`).join("")}</ul>`
    : `<p class="muted">${T27.noPrev}</p>`;
  const notes = [r.varasem != null && T27.past, r.vastu && T27.against(names(r.vastu)), r.pohiseadus && T27.constit, r.hiline && T27.late].filter(Boolean);
  return `<h2>${esc(r.id)} · ${esc(partyName(r.erakond))}<button class="copylink" id="copyLink" type="button">${T27.copy}</button></h2>
<p>${esc(summaryOf(r))}</p>
<div class="big27"><span class="kpi">${r.p}%</span> <span class="kpil">${T27.p.replace(" %", "").toLowerCase()} · ${T27.c5.toLowerCase()} ${r.vahemik[0]}–${r.vahemik[1]}%</span></div>
<h3>${T27.dCalc}</h3>
<table class="plain calc27"><tbody>
<tr><td>${r.samad ? T27.c1s(esc(names(r.samad))) : T27.c1}</td><td class="num">${r.pv}%</td></tr>
<tr><td>${T27.c2}</td><td class="num">${r.pg}%</td></tr>
<tr><td>${T27.c3}</td><td class="num">${r.po}%</td></tr>
<tr><td><b>${T27.c4}</b>: ${r.pv}% × ${r.pg}% + ${100 - r.pv}% × ${r.po}%</td><td class="num"><b>${r.p}%</b></td></tr>
<tr><td>${T27.c6}</td><td class="num">${r.p2}%</td></tr></tbody></table>
${notes.map((n) => `<p class="muted">${n}</p>`).join("")}
<h3>${T27.dPrev}</h3>${prev}
<dl>${row(T27.domain, esc(domainName(r.valdkond)))}${row(T27.tp, esc(T27.type[r.tyyp] || r.tyyp))}${row(T27.cols.state, esc(L(state, "seis")))}${row(T27.where, `<span lang="et">${esc(r.viide)}</span>`)}${row(T27.src, link(r.allika_url))}${row(T27.srcDate, r.allika_kuupaev ? esc(/^\d{4}-\d\d-\d\d$/.test(r.allika_kuupaev) ? dateFmt(r.allika_kuupaev) : r.allika_kuupaev) : "")}${row(T27.more, (r.lisaallikad || []).map((u) => link(u)).filter(Boolean).join("<br>"))}${row(T27.target, esc(r.sihtvaartus))}${row(T27.deadline, esc(r.tahtaeg))}${row(T27.note, r.markus ? `<span lang="et">${esc(r.markus)}</span>` : "")}</dl>`;
}

// Tabeli read CSV jaoks: varasemad lubadused ühe tekstina.
export const csv27 = (rows) => rows.map((r) => ({
  id: r.id, erakond: r.erakond, valdkond: r.valdkond, kokkuvote: r.kokkuvote, kokkuvote_en: r.kokkuvote_en, tyyp: r.tyyp, viide: r.viide,
  allika_url: r.allika_url, tahtaeg: r.tahtaeg || "", toenaosus_tehtud: r.p, vahemik: r.vahemik.join("-"), toenaosus_osaliselt: r.p2, voimalus_valitseda: r.pv,
  maar_valitsuses: r.pg, maar_opositsioonis: r.po,
  varem: r.varem.map((v) => `${v.aasta} ${v.kus} (${v.seos}): ${v.kirjeldus}${v.url ? " " + v.url : ""}`),
}));
