// Lubaduste tabel ja detailvaade.
import { esc, safeUrl, $ } from "../util.js";
import { statusBadge } from "./charts.js";
import { T, isEn, partyName, domainName, consistencyName, roleName, conflictName, reliabilityName, typeName, summaryOf } from "../i18n.js";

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
    <td>${esc(r.id)}</td><td>${esc(partyName(r.erakond))}</td><td>${esc(domainName(r.valdkond))}</td><td>${esc(summaryOf(r))}</td>
    <td>${statusBadge(r.staatus)}</td><td>${esc(consistencyName(r.jarjepidevus))}</td>
    <td class="num">${r.taitmise_protsent == null ? "" : Math.round(r.taitmise_protsent)}</td><td>${esc(reliabilityName(r.usaldusvaarsus))}</td></tr>`).join("");
}

const link = (u) => {
  const s = safeUrl(u);
  return s ? `<a href="${esc(s)}" target="_blank" rel="noopener">${esc(s)}</a>` : "";
};

export function renderDetail(r) {
  const row = (k, v) => (v == null || v === "" ? "" : `<dt>${k}</dt><dd>${v}</dd>`);
  // Ingliskeelsel lehel tõlge, kui see on olemas; muidu eestikeelne tekst lang="et" märkega.
  let missing = false;
  const tx = (k) => {
    const v = r[k];
    if (!isEn || v == null || v === "") return esc(v);
    if (r[k + "_en"]) return esc(r[k + "_en"]);
    missing = true;
    return `<span lang="et">${esc(v)}</span>`;
  };
  const html = `<h2>${esc(r.id)} · ${esc(partyName(r.erakond))}<button class="copylink" id="copyLink" type="button">${T.copyLink}</button></h2>
    <p>${esc(summaryOf(r))}</p>@@NOTE@@<dl>` +
    row(T.status, statusBadge(r.staatus)) +
    row(T.type, esc(typeName(r.tyyp))) +
    row(T.domain, esc(domainName(r.valdkond)) + (r.alamvaldkond ? " · " + tx("alamvaldkond") : "")) +
    row(T.origRef, isEn ? `<span lang="et">${esc(r.originaalsonastus_viide)}</span>` : esc(r.originaalsonastus_viide)) +
    row(T.programme, link(r.allika_url)) +
    row(T.baseline, esc(r.algvaartus)) +
    row(T.target, r.sihtvaartus == null ? "" : esc(r.sihtvaartus) + " " + (r.mootuhik ? tx("mootuhik") : "")) +
    row(T.actual, esc(r.tegelik_vaartus)) +
    row(T.fulfilPct, r.taitmise_protsent == null ? "" : Math.round(r.taitmise_protsent)) +
    row(T.deadline, tx("tahtaeg")) +
    row(T.delay, tx("hilinemine")) +
    row(T.role, esc(roleName(r.erakonna_roll))) +
    row(T.consistency, esc(consistencyName(r.jarjepidevus))) +
    row(T.conflict, esc(conflictName(r.vastuolu_liik))) +
    row(T.evidence, tx("toendusmaterjal")) +
    row(T.reasoning, tx("pohjendus")) +
    row(T.reliability, esc(reliabilityName(r.usaldusvaarsus))) +
    row(T.lastCheck, esc(r.viimase_kontrolli_kuupaev)) +
    row(T.sources, (r.allikate_urlid || []).map(link).filter(Boolean).join("<br>")) +
    "</dl>";
  return html.replace("@@NOTE@@", isEn && missing ? `<p class="muted">${T.estNote}</p>` : "");
}

export function renderDownloads(listEl, files, base) {
  listEl.innerHTML = files.map((f) => `<li><a href="${esc(base + f.fail)}" download><b>${esc(isEn ? f.pealkiri_en || f.pealkiri : f.pealkiri)}</b></a>
    <span class="muted">· ${esc(f.vorming)} · ${esc(isEn ? String(f.suurus).replace(",", ".") : f.suurus)}</span><br><span>${esc(isEn ? f.kirjeldus_en || f.kirjeldus : f.kirjeldus)}</span></li>`).join("");
  $("#downloads").hidden = false;
}
