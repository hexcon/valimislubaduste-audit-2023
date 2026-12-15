// Koondnäitajad. Sama metoodika nagu raportis (vt analuus/scripts/compute.py).
import { STATUSES, ASSESSABLE, WEIGHTS, CONSISTENCY, POSITION } from "./config.js";
import { isEn } from "./i18n.js";

export function stats(rows) {
  const c = Object.fromEntries(STATUSES.map((s) => [s, 0]));
  const j = Object.fromEntries(CONSISTENCY.map((s) => [s, 0]));
  for (const r of rows) {
    c[r.staatus] = (c[r.staatus] || 0) + 1;
    j[r.jarjepidevus] = (j[r.jarjepidevus] || 0) + 1;
  }
  const ass = ASSESSABLE.reduce((a, s) => a + c[s], 0);
  const act = j["KOOSKÕLAS"] + j["OSALISELT KOOSKÕLAS"] + j["VASTUOLUS"];
  const weighted = Object.entries(WEIGHTS).reduce((a, [s, w]) => a + w * c[s], 0);
  return {
    n: rows.length, c, j, ass, act,
    range: ass ? (100 * c["TÄIDETUD"]) / ass : null,
    kaalutud: ass ? (100 * weighted) / ass : null,
    jarjep: act ? (100 * (j["KOOSKÕLAS"] + 0.5 * j["OSALISELT KOOSKÕLAS"])) / act : null,
    vastup: act ? (100 * j["VASTUOLUS"]) / act : null,
  };
}

export function filterRows(rows, f) {
  const q = (f.q || "").trim().toLowerCase();
  // Inglise keeles otsime sõna algusest (muidu leiaks „vat” ka eestikeelsete sõnade seest), eesti keeles kõikjalt.
  const re = isEn && q ? new RegExp("(^|[^\\p{L}\\p{N}])" + q.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "u") : null;
  const hit = (text) => (re ? re.test(text) : text.includes(q));
  return rows.filter((r) =>
    (!f.party || r.erakond === f.party) &&
    (!f.dom || r.valdkond === f.dom) &&
    (!f.status || r.staatus === f.status) &&
    (!f.gov || POSITION[r.erakond] === f.gov) &&
    (!f.type || r.tyyp === f.type) &&
    (!q || hit([r.id, r.kokkuvote, r.kokkuvote_en, r.toendusmaterjal_en, r.pohjendus_en, r.toendusmaterjal, r.pohjendus, r.alamvaldkond, r.valdkond]
      .join(" ").toLowerCase())));
}
