// Andmete laadimine. Võrguversioon loeb JSON-failid; võrguühenduseta versioonis on andmed lehe sees.

const FILES = ["lubadused", "meta", "failid", "muudatused", "lubadused2027"];

export async function loadData() {
  if (window.__AUDIT_DATA__) return window.__AUDIT_DATA__;
  // Aadressid mooduli asukoha järgi, et sama kood töötaks ka alamkaustas (en/).
  const assets = new URL("../", import.meta.url);
  const [rows, meta, files, log, l27] = await Promise.all(
    FILES.map(async (name) => {
      const res = await fetch(new URL(`data/${name}.json`, assets), { cache: "no-cache" });
      if (!res.ok) throw new Error(`${name}.json: HTTP ${res.status}`);
      return res.json();
    }),
  );
  // Ingliskeelsel lehel lisame põhjenduse ja tõendite tõlked (eraldi fail, eestikeelne leht seda ei lae).
  if (document.documentElement.lang === "en") {
    try {
      const res = await fetch(new URL("data/detail_en.json", assets), { cache: "no-cache" });
      if (res.ok) {
        const det = await res.json();
        for (const r of rows) {
          const d = det[r.id];
          if (d) for (const [k, v] of Object.entries(d)) r[k + "_en"] = v;
        }
      }
    } catch { /* tõlked puuduvad: näitame eesti keeles */ }
  }
  return { rows, meta, files, log, l27, filesBase: new URL("../failid/", assets).href };
}
