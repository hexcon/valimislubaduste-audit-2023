// Koostab võrguühenduseta versiooni: üks HTML-fail, milles on stiilid, kood ja andmed.
// Käivitus: npm run build:offline  ->  failid/valimislubadused_offline.html
import { build } from "esbuild";
import { readFile, writeFile } from "node:fs/promises";

const PAGES = "https://hexcon.github.io/valimislubaduste-audit-2023/";
const read = (p) => readFile(new URL("../" + p, import.meta.url), "utf8");

const bundle = await build({
  entryPoints: [new URL("../assets/js/main.js", import.meta.url).pathname],
  bundle: true, format: "iife", target: "es2020", minify: true, write: false, legalComments: "none",
});
const js = bundle.outputFiles[0].text;
const css = await read("assets/css/app.css");
const data = {
  rows: JSON.parse(await read("assets/data/lubadused.json")),
  meta: JSON.parse(await read("assets/data/meta.json")),
  files: JSON.parse(await read("assets/data/failid.json")).filter((f) => !f.fail.endsWith("offline.html")),
  log: JSON.parse(await read("assets/data/muudatused.json")),
  l27: JSON.parse(await read("assets/data/lubadused2027.json")),
  filesBase: PAGES + "failid/",
};
// "</" peab olema skripti sees varjestatud, muidu lõpetaks see <script>-ploki.
const safe = (s) => s.replace(/<\/(script)/gi, "<\\/$1").replace(/<!--/g, "<\\!--");

let html = await read("index.html");
html = html
  .replace(/<link rel="icon"[^>]*>\n?/, "")
  .replace(/<link rel="stylesheet" href="assets\/css\/app.css">/, () => `<style>\n${css}</style>`)
  .replace(/<script type="module" src="assets\/js\/main.js"><\/script>\n?/, "")
  .replace(/href="failid\//g, `href="${PAGES}failid/`)
  .replace(/href="en\/"/g, `href="${PAGES}en/"`)
  .replace("</body>", () => `<script>window.__AUDIT_DATA__=${safe(JSON.stringify(data))};</script>\n<script>${safe(js)}</script>\n</body>`);
await writeFile(new URL("../failid/valimislubadused_offline.html", import.meta.url), html);
console.log("valmis: failid/valimislubadused_offline.html", (html.length / 1048576).toFixed(2), "MB");
