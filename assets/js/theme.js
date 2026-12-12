// Tume ja hele režiim. Valik jääb meelde; vaikimisi järgib operatsioonisüsteemi seadet.
import { storage } from "./util.js";

const KEY = "teema";

export function initTheme(button) {
  const saved = storage.get(KEY);
  if (saved === "dark" || saved === "light") document.documentElement.dataset.theme = saved;
  button.addEventListener("click", () => {
    const root = document.documentElement;
    const current = root.dataset.theme || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    const next = current === "dark" ? "light" : "dark";
    root.dataset.theme = next;
    storage.set(KEY, next);
  });
}
