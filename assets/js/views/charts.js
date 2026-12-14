// Staatuste jaotus ja määrad erakonniti.
import { STATUSES, statusColor, statusLabel, partyColor } from "../config.js";
import { esc, fmt, tooltip } from "../util.js";
import { isEn, T, partyName } from "../i18n.js";

export function statusBadge(s) {
  return `<span class="badge"><span class="dot" style="background:${statusColor(s)}"></span>${esc(statusLabel(s))}</span>`;
}

export function renderStatusChart(el, legendEl, byParty) {
  el.innerHTML = "";
  for (const [party, s] of byParty) {
    if (!s.n) continue;
    const row = document.createElement("div");
    row.className = "brow";
    row.innerHTML = `<span>${esc(partyName(party))}</span><div class="bar" role="img" aria-label="${esc(partyName(party))}: ${
      STATUSES.filter((x) => s.c[x]).map((x) => `${statusLabel(x)} ${s.c[x]}`).join(", ")
    }"></div><span class="num muted">${s.n}</span>`;
    const bar = row.children[1];
    for (const x of STATUSES) {
      if (!s.c[x]) continue;
      const seg = document.createElement("span");
      seg.style.cssText = `flex:${s.c[x]};background:${statusColor(x)}`;
      tooltip(seg, `<b>${esc(partyName(party))}</b><br>${esc(statusLabel(x))}: ${s.c[x]} (${fmt((100 * s.c[x]) / s.n)}%)`);
      bar.appendChild(seg);
    }
    el.appendChild(row);
  }
  legendEl.innerHTML = STATUSES.map(statusBadge).join("");
}

const NOTE_ACT = isEn ? "Denominator: only promises with evidence of the party's own action." : "Nimetajas ainult tõendatud tegevusega lubadused.";
const NOTE_ASS = isEn ? "Denominator: only assessable promises (fulfilled, partly, in progress, not fulfilled, opposite action)." : "Nimetajas ainult hinnatavad lubadused (täidetud, osaliselt, elluviimisel, täitmata, vastupidiselt).";
const METRIC_NOTES = { jarjep: NOTE_ACT, vastup: NOTE_ACT, kaalutud: NOTE_ASS, range: NOTE_ASS };

const INFO_ET = {
  kaalutud: {
    mis: "Kui suure osa oma lubadustest erakond on täitnud, kui arvestada ka poolikut tööd.",
    kuidas: "Iga hinnatav lubadus annab punkte: täidetud 1, osaliselt täidetud 0,5, elluviimisel 0,25, täitmata ja vastupidiselt tehtud 0. Punktide summa jagatakse hinnatavate lubaduste arvuga.",
    loe: "50% tähendab näiteks, et pooled lubadused said täielikult täidetud või et kõik said täidetud poolenisti. See on lehe põhinäitaja.",
    legend: "Arvutus: (täidetud + 0,5 × osaliselt täidetud + 0,25 × elluviimisel) / hinnatavate lubaduste arv.",
    calc: (s) => `(${s.c["TÄIDETUD"]} + 0,5 × ${s.c["OSALISELT TÄIDETUD"]} + 0,25 × ${s.c["ELLUVIIMISEL"]}) / ${s.ass}`,
  },
  range: {
    mis: "Ainult täielikult täidetud lubaduste osa.",
    kuidas: "Täidetud lubaduste arv jagatakse hinnatavate lubaduste arvuga. Osaliselt tehtu ja pooleli olev töö ei loe.",
    loe: "Kõige karmim mõõt. Kui see on palju väiksem kui kaalutud määr, on erakonnal palju poolikuid või pooleli olevaid lubadusi.",
    legend: "Arvutus: täidetud / hinnatavate lubaduste arv.",
    calc: (s) => `${s.c["TÄIDETUD"]} / ${s.ass}`,
  },
  jarjep: {
    mis: "Kas erakond ise tegutses oma lubaduse järgi, sõltumata sellest, kas lubadus lõpuks täitus. Tegevus on erakonna enda eelnõu, fraktsiooni hääletus, eelarve muudatusettepanek või erakonna ministri otsus.",
    kuidas: "Iga lubadus, mille kohta erakonna tegevus on leitud, annab punkte: kooskõlas 1, osaliselt kooskõlas 0,5, vastuolus 0. Punktide summa jagatakse nende lubaduste arvuga.",
    loe: "Opositsioonierakonna puhul on see olulisem kui täitmine, sest opositsioon ei saa üksi seadusi vastu võtta. Vaata arvutuses kaldkriipsu järel olevat arvu. See näitab, mitme lubaduse kohta erakonna tegevus leiti. Kui see arv on väike, põhineb protsent vähestel juhtumitel.",
    legend: "Arvutus: (kooskõlas + 0,5 × osaliselt kooskõlas) / lubadused, mille kohta erakonna tegevus on leitud.",
    calc: (s) => `(${s.j["KOOSKÕLAS"]} + 0,5 × ${s.j["OSALISELT KOOSKÕLAS"]}) / ${s.act}`,
  },
  vastup: {
    mis: "Kui sageli erakond tegutses oma lubadusele vastupidi, näiteks hääletas lubatu vastu.",
    kuidas: "Vastuolus lubaduste arv jagatakse nende lubaduste arvuga, mille kohta erakonna tegevus on leitud.",
    loe: "Mida väiksem, seda parem. Vastuolu põhjus on iga lubaduse juures kirjas, sageli on see koalitsioonikompromiss.",
    legend: "Arvutus: vastuolus / lubadused, mille kohta erakonna tegevus on leitud.",
    calc: (s) => `${s.j["VASTUOLUS"]} / ${s.act}`,
  },
};

const INFO_EN = {
  kaalutud: {
    mis: "How much of its programme a party has fulfilled, counting partly done work too.",
    kuidas: "Each assessable promise scores points: fulfilled 1, partly fulfilled 0.5, in progress 0.25, not fulfilled and opposite action 0. The sum is divided by the number of assessable promises.",
    loe: "50% means, for example, that half of the promises were fully kept, or that all were kept halfway. This is the main measure on the page.",
    legend: "Calculation: (fulfilled + 0.5 × partly + 0.25 × in progress) / assessable promises.",
    calc: (s) => `(${s.c["TÄIDETUD"]} + 0.5 × ${s.c["OSALISELT TÄIDETUD"]} + 0.25 × ${s.c["ELLUVIIMISEL"]}) / ${s.ass}`,
  },
  range: {
    mis: "The share of promises that were fully fulfilled.",
    kuidas: "Fulfilled promises divided by assessable promises. Partly done or ongoing work does not count.",
    loe: "The strictest measure. If it is much lower than the weighted rate, the party has many partly kept or ongoing promises.",
    legend: "Calculation: fulfilled / assessable promises.",
    calc: (s) => `${s.c["TÄIDETUD"]} / ${s.ass}`,
  },
  jarjep: {
    mis: "Whether the party itself acted in line with its promise, whether or not the promise was eventually kept. Action means the party's own bill, its faction's vote, a budget amendment or a decision by its minister.",
    kuidas: "Each promise with evidence of the party's action scores points: consistent 1, partly consistent 0.5, contradicts 0. The sum is divided by the number of such promises.",
    loe: "For an opposition party this matters more than fulfilment, because the opposition cannot pass laws alone. Look at the number after the slash: it shows for how many promises the party's action was found. If it is small, the percentage rests on few cases.",
    legend: "Calculation: (consistent + 0.5 × partly consistent) / promises with evidence of the party's action.",
    calc: (s) => `(${s.j["KOOSKÕLAS"]} + 0.5 × ${s.j["OSALISELT KOOSKÕLAS"]}) / ${s.act}`,
  },
  vastup: {
    mis: "How often the party acted against its own promise, for example by voting against what it promised.",
    kuidas: "Promises where the party's action contradicts the promise, divided by promises with evidence of the party's action.",
    loe: "Lower is better. The reason for each contradiction is given with the promise; often it is a coalition compromise.",
    legend: "Calculation: contradicts / promises with evidence of the party's action.",
    calc: (s) => `${s.j["VASTUOLUS"]} / ${s.act}`,
  },
};
const INFO = isEn ? INFO_EN : INFO_ET;
const REMEMBER = isEn ? [
  "Promises that are not yet due or could not be verified are left out. They neither raise nor lower the result.",
  "Parties in government could carry out their promises themselves. For an opposition party the fulfilment rate mainly shows whether the government did the same thing.",
  "Do not rank parties by these percentages: the programmes differ in length and in how concrete they are.",
  "The numbers follow the filters above. Choose an area, for example, to see the result for that area only.",
] : [
  "Lubadused, mille tähtaeg pole saabunud või mida ei saanud kontrollida, ei lähe arvesse. Need ei tõsta ega langeta tulemust.",
  "Valitsuses olnud erakonnad said lubadusi ise ellu viia. Opositsioonierakonna täitmise määr näitab peamiselt seda, kas valitsus tegi sama asja.",
  "Erakondi ei saa nende protsentide järgi pingeritta panna, sest programmid on eri pikkusega ja eri määral konkreetsed.",
  "Arvud arvestavad ülal valitud filtreid. Vali näiteks valdkond, et näha ainult selle valdkonna tulemust.",
];

function renderExplain(body, byParty, metric) {
  const m = INFO[metric];
  if (!body || !m) return;
  const rows = byParty.filter(([, s]) => s.n).map(([p, s]) => {
    const v = s[metric];
    return `<tr><td class="pn"><span class="dot" style="background:${partyColor(p)}"></span> ${esc(partyName(p))}</td><td class="calc">${v == null ? "–" : m.calc(s)}</td><td class="num"><b>${fmt(v)}%</b></td></tr>`;
  }).join("");
  body.innerHTML = `<p><b>${T.what}</b> ${m.mis}</p>
    <p><b>${T.how}</b> ${m.kuidas}</p>
    <p class="sub">${m.legend}</p><div class="tblwrap"><table><thead><tr><th>${T.party}</th><th>${T.calc}</th><th class="num">${T.result}</th></tr></thead><tbody>${rows}</tbody></table></div>
    <p><b>${T.read}</b> ${m.loe}</p>
    <p><b>${T.remember}</b></p>
    <ul>${REMEMBER.map((x) => `<li>${x}</li>`).join("")}</ul>`;
}

export function renderRates(el, noteEl, byParty, metric) {
  renderExplain(document.getElementById("ratesExplainBody"), byParty, metric);
  el.innerHTML = "";
  for (const [party, s] of byParty) {
    if (!s.n) continue;
    const v = s[metric];
    const row = document.createElement("div");
    row.className = "brow";
    row.innerHTML = `<span><span class="dot" style="background:${partyColor(party)}"></span> ${esc(partyName(party))}</span>
      <div><div class="hbar" style="width:${v == null ? 0 : Math.max(v, 0.5)}%;background:${partyColor(party)}"></div></div>
      <span class="num">${fmt(v)}</span>`;
    tooltip(row, `<b>${esc(partyName(party))}</b><br>${fmt(v)}% · ${T.assessable} ${s.ass} / ${s.n}, ${T.withAction} ${s.act}`);
    el.appendChild(row);
  }
  noteEl.textContent = METRIC_NOTES[metric] || "";
}
