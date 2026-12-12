// Koondtabel, valdkondlik võrdlus ja erakondade kõrvutamine.
import { STATUSES, STATUS_LABELS, HEAT_GROUPS, partyColor } from "../config.js";
import { stats } from "../stats.js";
import { esc, fmt } from "../util.js";

export function renderSummary(el, byParty, meta) {
  const head = `<tr><th>Erakond</th><th class="num">Kokku</th>${STATUS_LABELS.map((s) => `<th class="num">${s}</th>`).join("")}
    <th class="num">Range %</th><th class="num">Kaalutud %</th><th class="num">Järjep. %</th><th class="num">Katvus %</th></tr>`;
  const body = byParty.filter(([, s]) => s.n).map(([p, s]) => `<tr><td>${esc(p)}</td><td class="num">${s.n}</td>
    ${STATUSES.map((x) => `<td class="num">${s.c[x]}</td>`).join("")}
    <td class="num">${fmt(s.range)}</td><td class="num">${fmt(s.kaalutud)}</td><td class="num">${fmt(s.jarjep)}</td>
    <td class="num">${(meta[p] || {}).katvus ?? "–"}</td></tr>`).join("");
  el.innerHTML = `<table><thead>${head}</thead><tbody>${body}</tbody></table>`;
}

export function renderHeatmap(el, rows, parties) {
  const groups = Object.keys(HEAT_GROUPS);
  const cell = (p, g) => {
    const s = stats(rows.filter((r) => r.erakond === p && HEAT_GROUPS[g].includes(r.valdkond)));
    if (s.kaalutud == null) return `<td class="muted">– (0)</td>`;
    const a = Math.round((s.kaalutud / 100) * 85);
    return `<td class="h" style="background:color-mix(in srgb,#257de0 ${a}%,#efefef)">${Math.round(s.kaalutud)}% (${s.ass})</td>`;
  };
  el.innerHTML = `<table class="heat"><thead><tr><th>Erakond</th>${groups.map((g) => `<th>${g}</th>`).join("")}</tr></thead><tbody>${
    parties.map((p) => `<tr><td style="text-align:left">${esc(p)}</td>${groups.map((g) => cell(p, g)).join("")}</tr>`).join("")
  }</tbody></table>`;
}

export function renderCompare(el, byPartyMap, meta, a, b) {
  el.innerHTML = [a, b].map((p) => {
    const s = byPartyMap.get(p) || stats([]);
    const kpi = (v, label) => `<div><div class="kpi">${v}</div><div class="kpil">${label}</div></div>`;
    return `<div><h2><span class="dot" style="background:${partyColor(p)}"></span> ${esc(p)}</h2><div class="cmp">
      ${kpi(fmt(s.kaalutud) + "%", "kaalutud täitmine")}${kpi(fmt(s.jarjep) + "%", "järjepidevus")}
      ${kpi(`${s.c["TÄIDETUD"]} / ${s.ass}`, "täidetud / hinnatavad")}${kpi(s.c["VASTUPIDISELT TEGUTSETUD"], "vastupidiselt tegutsetud")}
      ${kpi(s.c["KONTROLLIMATU"], "kontrollimatu")}${kpi(((meta[p] || {}).valitsuses ?? "–") + "%", "perioodist valitsuses")}
    </div></div>`;
  }).join("");
}
