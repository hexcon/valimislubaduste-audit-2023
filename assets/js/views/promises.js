// Lubaduste tabel ja detailvaade.
import { esc, safeUrl, $ } from "../util.js";
import { statusBadge } from "./charts.js";

function compare(a, b, key, dir) {
  const x = a[key], y = b[key];
  if (x == null && y == null) return 0;
  if (x == null) return 1;
  if (y == null) return -1;
  return (typeof x === "number" ? x - y : String(x).localeCompare(String(y), "et", { numeric: true })) * dir;
}

export function renderPromiseTable(tbody, countEl, rows, total, sortK, sortDir) {
  const sorted = [...rows].sort((a, b) => compare(a, b, sortK, sortDir));
  countEl.textContent = `(${rows.length} / ${total})`;
  tbody.innerHTML = sorted.map((r) => `<tr class="row" tabindex="0" data-id="${esc(r.id)}">
    <td>${esc(r.id)}</td><td>${esc(r.erakond)}</td><td>${esc(r.valdkond)}</td><td>${esc(r.kokkuvote)}</td>
    <td>${statusBadge(r.staatus)}</td><td>${esc(r.jarjepidevus)}</td>
    <td class="num">${r.taitmise_protsent == null ? "" : Math.round(r.taitmise_protsent)}</td><td>${esc(r.usaldusvaarsus)}</td></tr>`).join("");
}

const link = (u) => {
  const s = safeUrl(u);
  return s ? `<a href="${esc(s)}" target="_blank" rel="noopener">${esc(s)}</a>` : "";
};

export function renderDetail(r) {
  const row = (k, v) => (v == null || v === "" ? "" : `<dt>${k}</dt><dd>${v}</dd>`);
  return `<h2>${esc(r.id)} · ${esc(r.erakond)}<button class="copylink" id="copyLink" type="button">Kopeeri link</button></h2>
    <p>${esc(r.kokkuvote)}</p><dl>` +
    row("Staatus", statusBadge(r.staatus)) +
    row("Tüüp", esc(r.tyyp)) +
    row("Valdkond", esc(r.valdkond) + (r.alamvaldkond ? " · " + esc(r.alamvaldkond) : "")) +
    row("Viide originaalile", esc(r.originaalsonastus_viide)) +
    row("Programm", link(r.allika_url)) +
    row("Algväärtus", esc(r.algvaartus)) +
    row("Sihtväärtus", r.sihtvaartus == null ? "" : esc(r.sihtvaartus) + " " + esc(r.mootuhik || "")) +
    row("Tegelik väärtus", esc(r.tegelik_vaartus)) +
    row("Täitmine %", r.taitmise_protsent == null ? "" : Math.round(r.taitmise_protsent)) +
    row("Tähtaeg", esc(r.tahtaeg)) +
    row("Hilinemine", esc(r.hilinemine)) +
    row("Erakonna roll", esc(r.erakonna_roll)) +
    row("Järjepidevus", esc(r.jarjepidevus)) +
    row("Vastuolu liik", esc(r.vastuolu_liik)) +
    row("Tõendusmaterjal", esc(r.toendusmaterjal)) +
    row("Põhjendus", esc(r.pohjendus)) +
    row("Usaldusväärsus", esc(r.usaldusvaarsus)) +
    row("Viimane kontroll", esc(r.viimase_kontrolli_kuupaev)) +
    row("Allikad", (r.allikate_urlid || []).map(link).filter(Boolean).join("<br>")) +
    "</dl>";
}

export function renderDownloads(listEl, files, base) {
  listEl.innerHTML = files.map((f) => `<li><a href="${esc(base + f.fail)}" download><b>${esc(f.pealkiri)}</b></a>
    <span class="muted">· ${esc(f.vorming)} · ${esc(f.suurus)}</span><br><span>${esc(f.kirjeldus)}</span></li>`).join("");
  $("#downloads").hidden = false;
}
