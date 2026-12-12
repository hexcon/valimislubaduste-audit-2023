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

export function renderRates(el, noteEl, byParty, metric) {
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
