// Andmete laadimine. Võrguversioon loeb JSON-failid; võrguühenduseta versioonis on andmed lehe sees.

const FILES = ["lubadused", "meta", "failid"];

export async function loadData() {
  if (window.__AUDIT_DATA__) return window.__AUDIT_DATA__;
  const [rows, meta, files] = await Promise.all(
    FILES.map(async (name) => {
      const res = await fetch(`assets/data/${name}.json`, { cache: "no-cache" });
      if (!res.ok) throw new Error(`${name}.json: HTTP ${res.status}`);
      return res.json();
    }),
  );
  return { rows, meta, files, filesBase: "failid/" };
}
