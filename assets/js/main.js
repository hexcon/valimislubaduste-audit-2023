// Rakenduse käivitus: laeb andmed, seob juhtelemendid olekuga ja joonistab vaated.
import { PARTIES, STATUSES, STATUS_LABELS } from "./config.js";
import { $, $$, esc } from "./util.js";
import { loadData } from "./data.js";
import { stats, filterRows } from "./stats.js";
import { state, readHash, writeHash, resetFilters, resetFilters27, setDefault } from "./state.js";
import { renderStatusChart, renderRates } from "./views/charts.js";
import { renderSummary, renderHeatmap, renderCompare } from "./views/tables.js";
import { renderPromiseTable, renderDetail, renderDownloads } from "./views/promises.js";
import { is2027, filter27, render27Shell, render27Table, render27Detail, csv27 } from "./views/lubadused27.js";
import { exportCsv } from "./csv.js";
import { initTheme } from "./theme.js";
import { initTour } from "./tour.js";
import { T, isEn, partyName, domainName, dateFmt } from "./i18n.js";

let DATA = null;
const CONTROLS = { fParty: "party", fDom: "dom", fStatus: "status", fGov: "gov", fType: "type", q: "q", metric: "metric", cA: "cmpA", cB: "cmpB",
  f27Party: "party27", f27Dom: "dom27", f27Prev: "prev27", f27Prob: "prob27", q27: "q27" };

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

const render27 = () => {
  render27Table(filter27(DATA.l27.read, state), DATA.l27.read.length, state.sortK27, state.sortDir27);
  writeHash();
};
const renderFor = (key) => (key.endsWith("27") ? render27() : render());

// Kaks lehte: "" on 2023. aasta audit, "2027" on uued lubadused.
function showTab(tab) {
  state.tab = tab === "2027" ? tab : "";
  $("#app").hidden = state.tab !== "";
  $("#app27").hidden = state.tab !== "2027";
  renderSeis();
  for (const b of $$("#tabs [data-tab]")) b.setAttribute("aria-selected", String(b.dataset.tab === state.tab));
  writeHash();
}

// Päise kuupäev: 2023. aasta auditil logi viimane auditi kirje, 2027. aasta lehel selle andmete seis.
function renderSeis() {
  const last = (DATA.log || []).find((e) => e.leht !== "2027");
  if (state.tab === "2027") $("#seis").textContent = T.seis27(DATA.l27.meta.seis);
  else if (last) $("#seis").textContent = T.seis(dateFmt(last.kuupaev), `${dateFmt("2023-03-05")}–${dateFmt(last.kuupaev)}`);
}

// Muudatuste logi.
function renderLog(log) {
  if (!log.length) return;
  $("#logList").innerHTML = log.map((e) => {
    const x = e[isEn ? "en" : "et"] || e.et;
    return `<li><time datetime="${esc(e.kuupaev)}">${esc(dateFmt(e.kuupaev))}</time> <b>${esc(x.pealkiri)}</b><ul>${x.punktid.map((p) => `<li>${esc(p)}</li>`).join("")}</ul></li>`;
  }).join("");
  $("#changelog").hidden = false;
}

function openDetail(id) {
  const r27 = is2027(id);
  const r = (r27 ? DATA.l27.read : DATA.rows).find((x) => x.id === id);
  if (!r) return null;
  const dlg = $("#dlg");
  $("#dlgBody").innerHTML = r27 ? render27Detail(r, DATA.l27.meta) : renderDetail(r);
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
  showTab,
  setFilters(patch) { Object.assign(state, patch); syncControls(); render(); },
  openFirstPromise() {
    const tr = $("#tbl tbody tr.row");
    return tr ? openDetail(tr.dataset.id) : null;
  },
};

function wire() {
  for (const [id, key] of Object.entries(CONTROLS)) {
    const el = $("#" + id);
    el.addEventListener(el.tagName === "INPUT" ? "input" : "change", () => { state[key] = el.value; renderFor(key); });
  }
  $("#tabs").addEventListener("click", (e) => { const b = e.target.closest("[data-tab]"); if (b) showTab(b.dataset.tab); });
  $("#tabs").addEventListener("keydown", (e) => {
    if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
    const other = $$("#tabs [data-tab]").find((b) => b.dataset.tab !== state.tab);
    showTab(other.dataset.tab);
    other.focus();
  });
  $("#reset27").addEventListener("click", () => { resetFilters27(); syncControls(); render27(); });
  $("#csv27").addEventListener("click", () => exportCsv(csv27(filter27(DATA.l27.read, state)), "lubadused_2027.csv"));
  $("#reset").addEventListener("click", () => { resetFilters(); syncControls(); render(); });
  $("#csv").addEventListener("click", () => exportCsv(filterRows(DATA.rows, state)));
  for (const n of ["", "27"]) {
    $(`#tbl${n} thead`).addEventListener("click", (e) => {
      const k = e.target.dataset.k;
      if (!k) return;
      const first = k === "p" || k === "p2" ? -1 : 1;
      state["sortDir" + n] = state["sortK" + n] === k ? -state["sortDir" + n] : first;
      state["sortK" + n] = k;
      renderFor(n);
    });
    const tbody = $(`#tbl${n} tbody`);
    tbody.addEventListener("click", (e) => { const tr = e.target.closest("tr.row"); if (tr) openDetail(tr.dataset.id); });
    tbody.addEventListener("keydown", (e) => {
      const tr = e.target.closest("tr.row");
      if (tr && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); openDetail(tr.dataset.id); }
    });
  }
  $("#dlgBody").addEventListener("click", (e) => {
    const a = e.target.closest("[data-open]");
    if (a) { e.preventDefault(); openDetail(a.dataset.open); $("#dlg").scrollTop = 0; }
  });
  $("#dlgClose").addEventListener("click", () => $("#dlg").close());
  $("#dlg").addEventListener("close", () => { state.id = ""; writeHash(); });
  $("#glossBtn").addEventListener("click", () => $("#gloss").showModal());
  $("#glossClose").addEventListener("click", () => $("#gloss").close());
  addEventListener("hashchange", () => {
    readHash(); syncControls(); render(); render27(); showTab(state.tab);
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
  render27Shell($("#app27"), DATA.l27);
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
  render27();
  renderDownloads($("#dlList"), DATA.files, DATA.filesBase);
  renderLog(DATA.log || []);
  $("#loading").remove();
  $("#tabs").hidden = false;
  showTab(state.tab || (is2027(state.id) ? "2027" : ""));
  initTour(app);
  if (state.id) openDetail(state.id);
}

main();
