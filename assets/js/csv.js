// CSV eksport (semikoolon eraldajaks, UTF-8 BOM, et Excel avaks täpitähed õigesti).

export function exportCsv(rows, filename = "valimislubadused_filtreeritud.csv") {
  if (!rows.length) return;
  const cols = Object.keys(rows[0]);
  const q = (v) => '"' + String(Array.isArray(v) ? v.join(" | ") : v ?? "").replace(/"/g, '""') + '"';
  const text = "﻿" + [cols.join(";"), ...rows.map((r) => cols.map((c) => q(r[c])).join(";"))].join("\r\n");
  const url = URL.createObjectURL(new Blob([text], { type: "text/csv;charset=utf-8" }));
  const a = Object.assign(document.createElement("a"), { href: url, download: filename });
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
