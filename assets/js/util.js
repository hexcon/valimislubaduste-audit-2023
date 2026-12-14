// Väikesed abifunktsioonid.
import { isEn } from "./i18n.js";

export const $ = (sel, root = document) => root.querySelector(sel);
export const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

const ESC = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
export const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ESC[c]);

// Arv eesti kujul ühe komakohaga; puuduv väärtus kriipsuna.
// Pool üles ühe komakohani, samade tehetega nagu analuus/scripts/compute.py r1().
export const fmt = (v) => (v == null ? "–" : (Math.floor(v * 10 + 1e-9 + 0.5) / 10).toFixed(1).replace(".", isEn ? "." : ","));

// Lubame ainult http(s) linke, et andmetes olev tekst ei saaks käivitada skripti.
export const safeUrl = (u) => (typeof u === "string" && /^https?:\/\//i.test(u) ? u : null);

export function tooltip(el, html) {
  const tip = $("#tip");
  el.addEventListener("mousemove", (e) => {
    tip.innerHTML = html;
    tip.style.display = "block";
    tip.style.left = Math.min(e.clientX + 12, innerWidth - 330) + "px";
    tip.style.top = e.clientY + 14 + "px";
  });
  el.addEventListener("mouseleave", () => { tip.style.display = "none"; });
}

// Brauseri salvestus võib puududa või olla keelatud: vead neelatakse.
export const storage = {
  get(key) { try { return localStorage.getItem(key); } catch { return null; } },
  set(key, value) { try { localStorage.setItem(key, value); } catch { /* ignoreeri */ } },
};
