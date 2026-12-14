// Andmete laadimine. Võrguversioon loeb JSON-failid; võrguühenduseta versioonis on andmed lehe sees.

const FILES = ["lubadused", "meta", "failid", "muudatused"];

export async function loadData() {
  if (window.__AUDIT_DATA__) return window.__AUDIT_DATA__;
  // Aadressid mooduli asukoha järgi, et sama kood töötaks ka alamkaustas (en/).
  const assets = new URL("../", import.meta.url);
  const [rows, meta, files, log] = await Promise.all(
    FILES.map(async (name) => {
      const res = await fetch(new URL(`data/${name}.json`, assets), { cache: "no-cache" });
      if (!res.ok) throw new Error(`${name}.json: HTTP ${res.status}`);
      return res.json();
    }),
  );
  return { rows, meta, files, log, filesBase: new URL("../failid/", assets).href };
}
