// Rakenduse olek. Filtrid ja avatud lubadus on aadressiriba #-osas, et linki saaks jagada.
// Näide: #erakond=Isamaa&valdkond=Pensionid&id=ISA-060

const KEYS = {
  party: "erakond", dom: "valdkond", status: "staatus", gov: "positsioon", type: "tyyp",
  q: "otsing", metric: "naitaja", cmpA: "vordle1", cmpB: "vordle2", id: "id",
  // Leht "Lubadused 2027": vaade=2027 ja selle lehe filtrid.
  tab: "vaade", party27: "erakond27", dom27: "valdkond27", prev27: "varem27", prob27: "toenaosus27", q27: "otsing27",
};
const DEFAULTS = {
  party: "", dom: "", status: "", gov: "", type: "programm", q: "",
  metric: "kaalutud", cmpA: "", cmpB: "", id: "", sortK: "id", sortDir: 1,
  tab: "", party27: "", dom27: "", prev27: "", prob27: "", q27: "", sortK27: "p", sortDir27: -1,
};

export const state = { ...DEFAULTS };

export function readHash() {
  const p = new URLSearchParams(location.hash.slice(1));
  for (const [k, name] of Object.entries(KEYS)) {
    state[k] = p.has(name) ? p.get(name) : DEFAULTS[k];
  }
  if (state.type === "koik") state.type = "";
}

export function writeHash() {
  const p = new URLSearchParams();
  for (const [k, name] of Object.entries(KEYS)) {
    if (k === "type") {
      if (state.type === "") p.set(name, "koik");
      else if (state.type !== DEFAULTS.type) p.set(name, state.type);
    } else if (state[k] && state[k] !== DEFAULTS[k]) {
      p.set(name, state[k]);
    }
  }
  const h = p.toString();
  const url = location.pathname + location.search + (h ? "#" + h : "");
  history.replaceState(null, "", url);
}

// Sätib vaikeväärtuse, mida pole vaja lingis kirjas hoida (nt võrdluse erakonnad).
export function setDefault(key, value) {
  DEFAULTS[key] = value;
  if (!state[key]) state[key] = value;
}

export function resetFilters() {
  Object.assign(state, { party: "", dom: "", status: "", gov: "", type: "programm", q: "" });
}

export function resetFilters27() {
  Object.assign(state, { party27: "", dom27: "", prev27: "", prob27: "", q27: "" });
}
