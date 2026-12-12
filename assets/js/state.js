// Rakenduse olek. Filtrid ja avatud lubadus on aadressiriba #-osas, et linki saaks jagada.
// Näide: #erakond=Isamaa&valdkond=Pensionid&id=ISA-060

const KEYS = {
  party: "erakond", dom: "valdkond", status: "staatus", gov: "positsioon", type: "tyyp",
  q: "otsing", metric: "naitaja", cmpA: "vordle1", cmpB: "vordle2", id: "id",
};
const DEFAULTS = {
  party: "", dom: "", status: "", gov: "", type: "programm", q: "",
  metric: "kaalutud", cmpA: "", cmpB: "", id: "", sortK: "id", sortDir: 1,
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
