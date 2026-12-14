// Rakenduse käivitus: laeb andmed, seob juhtelemendid olekuga ja joonistab vaated.
import { PARTIES, STATUSES, STATUS_LABELS } from "./config.js";
import { $, esc } from "./util.js";
import { loadData } from "./data.js";
import { stats, filterRows } from "./stats.js";
import { state, readHash, writeHash, resetFilters, setDefault } from "./state.js";
import { renderStatusChart, renderRates } from "./views/charts.js";
import { renderSummary, renderHeatmap, renderCompare } from "./views/tables.js";
import { renderPromiseTable, renderDetail, renderDownloads } from "./views/promises.js";
import { exportCsv } from "./csv.js";
import { initTheme } from "./theme.js";
import { initTour } from "./tour.js";
import { T, isEn, partyName, domainName, dateFmt } from "./i18n.js";

let DATA = null;
const CONTROLS = { fParty: "party", fDom: "dom", fStatus: "status", fGov: "gov", fType: "type", q: "q", metric: "metric", cA: "cmpA", cB: "cmpB" };

function addOptions(select, values, labels) {
  values.forEach((v, i) => select.append(new Option(labels ? labels[i] : v, v)));
}

function syncControls() {
  for (const [id, key] of Object.entries(CONTROLS)) {
    const el = $("#" + id);
    if (el.value !== state[key]) el.value = state[key];
  }
}

function render() {
  const rows = filterRows(DATA.rows, state);
  const present = PARTIES.filter((p) => DATA.rows.some((r) => r.erakond === p));
  const byParty = present.map((p) => [p, stats(rows.filter((r) => r.erakond === p))]);
  renderStatusChart($("#stack"), $("#stackLegend"), byParty);
  renderRates($("#rates"), $("#ratesNote"), byParty, state.metric);
  renderSummary($("#summary"), byParty, DATA.meta);
  renderHeatmap($("#heat"), rows, byParty.filter(([, s]) => s.n).map(([p]) => p));
  renderCompare($("#cmp"), new Map(byParty), DATA.meta, state.cmpA, state.cmpB);
  renderPromiseTable($("#tbl tbody"), $("#count"), rows, DATA.rows.length, state.sortK, state.sortDir);
  writeHash();
}

// Muudatuste logi ja päise kuupäev (viimase uuenduse kuupäev).
function renderLog(log) {
  if (!log.length) return;
  const last = log[0].kuupaev;
  $("#seis").textContent = T.seis(dateFmt(last), `${dateFmt("2023-03-05")}–${dateFmt(last)}`);
  $("#logList").innerHTML = log.map((e) => {
    const x = e[isEn ? "en" : "et"] || e.et;
    return `<li><time datetime="${esc(e.kuupaev)}">${esc(dateFmt(e.kuupaev))}</time> <b>${esc(x.pealkiri)}</b><ul>${x.punktid.map((p) => `<li>${esc(p)}</li>`).join("")}</ul></li>`;
  }).join("");
  $("#changelog").hidden = false;
}

function openDetail(id) {
  const r = DATA.rows.find((x) => x.id === id);
  if (!r) return null;
  const dlg = $("#dlg");
  $("#dlgBody").innerHTML = renderDetail(r);
  $("#copyLink").addEventListener("click", async (e) => {
    try { await navigator.clipboard.writeText(location.href); e.target.textContent = T.linkCopied; }
    catch { e.target.textContent = T.copyFromBar; }
  });
  state.id = id;
  writeHash();
  if (!dlg.open) dlg.showModal();
  return dlg;
}

const app = {
  setFilters(patch) { Object.assign(state, patch); syncControls(); render(); },
  openFirstPromise() {
    const tr = $("#tbl tbody tr.row");
    return tr ? openDetail(tr.dataset.id) : null;
  },
};

function wire() {
  for (const [id, key] of Object.entries(CONTROLS)) {
    const el = $("#" + id);
    el.addEventListener(el.tagName === "INPUT" ? "input" : "change", () => { state[key] = el.value; render(); });
  }
  $("#reset").addEventListener("click", () => { resetFilters(); syncControls(); render(); });
  $("#csv").addEventListener("click", () => exportCsv(filterRows(DATA.rows, state)));
  $("#tbl thead").addEventListener("click", (e) => {
    const k = e.target.dataset.k;
    if (!k) return;
    state.sortDir = state.sortK === k ? -state.sortDir : 1;
    state.sortK = k;
    render();
  });
  const tbody = $("#tbl tbody");
  tbody.addEventListener("click", (e) => { const tr = e.target.closest("tr.row"); if (tr) openDetail(tr.dataset.id); });
  tbody.addEventListener("keydown", (e) => {
    const tr = e.target.closest("tr.row");
    if (tr && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); openDetail(tr.dataset.id); }
  });
  $("#dlgClose").addEventListener("click", () => $("#dlg").close());
  $("#dlg").addEventListener("close", () => { state.id = ""; writeHash(); });
  $("#glossBtn").addEventListener("click", () => $("#gloss").showModal());
  $("#glossClose").addEventListener("click", () => $("#gloss").close());
  addEventListener("hashchange", () => {
    readHash(); syncControls(); render();
    if (state.id && !$("#dlg").open) openDetail(state.id);
  });
}

async function main() {
  initTheme($("#theme"));
  try {
    DATA = await loadData();
  } catch (err) {
    $("#loading").outerHTML = `<div class="error" role="alert"><b>${T.loadFail}</b> ${esc(err.message)}<br>
      ${T.retry} <a href="https://hexcon.github.io/valimislubaduste-audit-2023/failid/Erakondade_valimislubaduste_audit.pdf">${T.fullReport}</a>.</div>`;
    return;
  }
  const present = PARTIES.filter((p) => DATA.rows.some((r) => r.erakond === p));
  const pNames = present.map(partyName);
  addOptions($("#fParty"), present, pNames);
  const doms = [...new Set(DATA.rows.map((r) => r.valdkond))].sort((a, b) => domainName(a).localeCompare(domainName(b), isEn ? "en" : "et"));
  addOptions($("#fDom"), doms, doms.map(domainName));
  addOptions($("#fStatus"), STATUSES, STATUS_LABELS);
  addOptions($("#cA"), present, pNames);
  addOptions($("#cB"), present, pNames);
  readHash();
  setDefault("cmpA", present[0]);
  setDefault("cmpB", present[Math.min(1, present.length - 1)]);
  syncControls();
  wire();
  render();
  renderDownloads($("#dlList"), DATA.files, DATA.filesBase);
  renderLog(DATA.log || []);
  $("#loading").remove();
  $("#app").hidden = false;
  initTour(app);
  if (state.id) openDetail(state.id);
}

main();
