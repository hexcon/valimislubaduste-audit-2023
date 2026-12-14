// Staatuste jaotus ja määrad erakonniti.
import { STATUSES, statusColor, statusLabel, partyColor } from "../config.js";
import { esc, fmt, tooltip } from "../util.js";

export function statusBadge(s) {
  return `<span class="badge"><span class="dot" style="background:${statusColor(s)}"></span>${esc(statusLabel(s))}</span>`;
}

export function renderStatusChart(el, legendEl, byParty) {
  el.innerHTML = "";
  for (const [party, s] of byParty) {
    if (!s.n) continue;
    const row = document.createElement("div");
    row.className = "brow";
    row.innerHTML = `<span>${esc(party)}</span><div class="bar" role="img" aria-label="${esc(party)}: ${
      STATUSES.filter((x) => s.c[x]).map((x) => `${statusLabel(x)} ${s.c[x]}`).join(", ")
    }"></div><span class="num muted">${s.n}</span>`;
    const bar = row.children[1];
    for (const x of STATUSES) {
      if (!s.c[x]) continue;
      const seg = document.createElement("span");
      seg.style.cssText = `flex:${s.c[x]};background:${statusColor(x)}`;
      tooltip(seg, `<b>${esc(party)}</b><br>${esc(statusLabel(x))}: ${s.c[x]} (${fmt((100 * s.c[x]) / s.n)}%)`);
      bar.appendChild(seg);
    }
    el.appendChild(row);
  }
  legendEl.innerHTML = STATUSES.map(statusBadge).join("");
}

const METRIC_NOTES = {
  jarjep: "Nimetajas ainult tõendatud tegevusega lubadused.",
  vastup: "Nimetajas ainult tõendatud tegevusega lubadused.",
  kaalutud: "Nimetajas ainult hinnatavad lubadused (täidetud, osaliselt, elluviimisel, täitmata, vastupidiselt).",
  range: "Nimetajas ainult hinnatavad lubadused (täidetud, osaliselt, elluviimisel, täitmata, vastupidiselt).",
};

const INFO = {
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

function renderExplain(body, byParty, metric) {
  const m = INFO[metric];
  if (!body || !m) return;
  const rows = byParty.filter(([, s]) => s.n).map(([p, s]) => {
    const v = s[metric];
    return `<tr><td class="pn"><span class="dot" style="background:${partyColor(p)}"></span> ${esc(p)}</td><td class="calc">${v == null ? "–" : m.calc(s)}</td><td class="num"><b>${fmt(v)}%</b></td></tr>`;
  }).join("");
  body.innerHTML = `<p><b>Mida see näitab.</b> ${m.mis}</p>
    <p><b>Kuidas arvutatud.</b> ${m.kuidas}</p>
    <p class="sub">${m.legend}</p><div class="tblwrap"><table><thead><tr><th>Erakond</th><th>Arvutus</th><th class="num">Tulemus</th></tr></thead><tbody>${rows}</tbody></table></div>
    <p><b>Kuidas lugeda.</b> ${m.loe}</p>
    <p><b>Pea meeles.</b></p>
    <ul><li>Lubadused, mille tähtaeg pole saabunud või mida ei saanud kontrollida, ei lähe arvesse. Need ei tõsta ega langeta tulemust.</li>
    <li>Valitsuses olnud erakonnad said lubadusi ise ellu viia. Opositsioonierakonna täitmise määr näitab peamiselt seda, kas valitsus tegi sama asja.</li>
    <li>Erakondi ei saa nende protsentide järgi pingeritta panna, sest programmid on eri pikkusega ja eri määral konkreetsed.</li>
    <li>Arvud arvestavad ülal valitud filtreid. Vali näiteks valdkond, et näha ainult selle valdkonna tulemust.</li></ul>`;
}

export function renderRates(el, noteEl, byParty, metric) {
  renderExplain(document.getElementById("ratesExplainBody"), byParty, metric);
  el.innerHTML = "";
  for (const [party, s] of byParty) {
    if (!s.n) continue;
    const v = s[metric];
    const row = document.createElement("div");
    row.className = "brow";
    row.innerHTML = `<span><span class="dot" style="background:${partyColor(party)}"></span> ${esc(party)}</span>
      <div><div class="hbar" style="width:${v == null ? 0 : Math.max(v, 0.5)}%;background:${partyColor(party)}"></div></div>
      <span class="num">${fmt(v)}</span>`;
    tooltip(row, `<b>${esc(party)}</b><br>${fmt(v)}% · hinnatavaid lubadusi ${s.ass} / ${s.n}, hinnatava tegevusega ${s.act}`);
    el.appendChild(row);
  }
  noteEl.textContent = METRIC_NOTES[metric] || "";
}
