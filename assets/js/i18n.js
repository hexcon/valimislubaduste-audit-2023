// Keel ja tõlked. Leht on eesti keeles (index.html) või inglise keeles (en/index.html); keel tuleb <html lang>-ist.
// Andmed jäävad eestikeelseteks võtmeteks (erakond, staatus, valdkond); siin on ainult kuvatavad nimed.

export const LANG = document.documentElement.lang === "en" ? "en" : "et";
export const isEn = LANG === "en";

const PARTY_EN = {
  "Reformierakond": "Reform Party", "EKRE": "EKRE", "Keskerakond": "Centre Party",
  "Eesti 200": "Eesti 200", "Isamaa": "Isamaa", "SDE": "Social Democrats (SDE)",
  "Parempoolsed": "Parempoolsed",
};
const STATUS_SHORT = {
  et: ["Täidetud", "Osaliselt", "Elluviimisel", "Täitmata", "Vastupidiselt", "Tähtaeg ees", "Kontrollimatu", "Enne valimisi"],
  en: ["Fulfilled", "Partly", "In progress", "Not fulfilled", "Opposite action", "Not yet due", "Unverifiable", "Before election"],
};
const CONSISTENCY_EN = {
  "KOOSKÕLAS": "Consistent", "OSALISELT KOOSKÕLAS": "Partly consistent", "VASTUOLUS": "Contradicts", "TÕENDAMATA": "No evidence",
};
const ROLE_EN = {
  "PEAMINE ALGATAJA": "Main initiator", "KAASALGATAJA": "Co-initiator", "TOETAJA": "Supporter",
  "PASSIIVNE OSALEJA": "Passive participant", "VASTANE": "Opponent", "BLOKEERIJA": "Blocker",
  "OTSUSTUSPROTSESSIST KÕRVAL": "Outside decision-making", "ROLLI EI SAA TÕENDADA": "Role cannot be shown",
};
const CONFLICT_EN = {
  "koalitsioonikompromiss": "coalition compromise", "väliste asjaolude muutumine": "changed external circumstances",
  "objektiivne suutmatus": "objective inability", "teadlik poliitikamuutus": "deliberate policy change",
};
const RELIAB_EN = { "kõrge": "high", "keskmine": "medium", "madal": "low" };
const TYPE = { et: { programm: "programm", kampaania: "kampaania" }, en: { programm: "programme", kampaania: "campaign" } };
const DOMAIN_EN = {
  "Digitaliseerimine ja e-riik": "Digitalisation and e-state", "Eesti keel ja eestikeelne haridus": "Estonian language and education",
  "Elamumajandus": "Housing", "Elanikkonnakaitse": "Civil protection", "Elektrihinnad": "Electricity prices",
  "Energeetika": "Energy", "Euroopa Liit ja NATO": "EU and NATO", "Haridus": "Education",
  "Keskkond ja kliimapoliitika": "Environment and climate", "Kodakondsus ja immigratsioon": "Citizenship and immigration",
  "Kultuur ja sport": "Culture and sport", "Kõrgharidus ja teadus": "Higher education and research",
  "Majandus ja ettevõtlus": "Economy and business", "Maksupoliitika": "Tax policy", "Metsandus": "Forestry",
  "Muud valdkonnad": "Other", "Pensionid": "Pensions", "Peretoetused ja sündimus": "Family benefits and birth rate",
  "Põllumajandus": "Agriculture", "Regionaalpoliitika": "Regional policy", "Riigieelarve ja riigivõlg": "State budget and debt",
  "Riigikaitse": "National defence", "Riigireform ja bürokraatia": "State reform and bureaucracy",
  "Siseturvalisus": "Internal security", "Sotsiaalhoolekanne": "Social welfare", "Tervishoid": "Health care",
  "Transport ja taristu": "Transport and infrastructure", "Tööhõive ja palgad": "Employment and wages",
  "Ukraina toetamine": "Support for Ukraine", "Valimissüsteem": "Electoral system", "Välispoliitika": "Foreign policy",
  "Õigusriik ja demokraatia": "Rule of law and democracy",
};
const HEAT_EN = {
  "Maksud": "Taxes", "Majandus": "Economy", "Pensionid": "Pensions", "Pered": "Families", "Haridus": "Education",
  "Tervishoid": "Health", "Kaitse": "Defence", "Energeetika": "Energy", "Regionaalpoliitika": "Regions", "Riigirahandus": "Public finance",
};

const map = (m) => (v) => (isEn ? m[v] ?? v : v);
export const partyName = map(PARTY_EN);
export const statusShort = (i) => STATUS_SHORT[LANG][i];
export const consistencyName = map(CONSISTENCY_EN);
export const roleName = map(ROLE_EN);
export const conflictName = map(CONFLICT_EN);
export const reliabilityName = map(RELIAB_EN);
export const typeName = (v) => TYPE[LANG][v] ?? v;
export const domainName = map(DOMAIN_EN);
export const heatName = map(HEAT_EN);
export const summaryOf = (r) => (isEn && r.kokkuvote_en ? r.kokkuvote_en : r.kokkuvote);
export const dateFmt = (iso) => {
  const [y, m, d] = iso.split("-");
  return isEn ? new Date(Date.UTC(+y, +m - 1, +d)).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }) : `${d}.${m}.${y}`;
};

const DICT = {
  et: {
    loadFail: "Andmete laadimine ebaõnnestus.", retry: "Proovi lehte uuesti laadida või lae alla", fullReport: "täielik raport (PDF)",
    linkCopied: "Link kopeeritud", copyFromBar: "Kopeeri aadressiribalt", copyLink: "Kopeeri link",
    status: "Staatus", type: "Tüüp", domain: "Valdkond", origRef: "Viide originaalile", programme: "Programm",
    baseline: "Algväärtus", target: "Sihtväärtus", actual: "Tegelik väärtus", fulfilPct: "Täitmine %", deadline: "Tähtaeg",
    delay: "Hilinemine", role: "Erakonna roll", consistency: "Järjepidevus", conflict: "Vastuolu liik", evidence: "Tõendusmaterjal",
    reasoning: "Põhjendus", reliability: "Usaldusväärsus", lastCheck: "Viimane kontroll", sources: "Allikad", estNote: "",
    party: "Erakond", total: "Kokku", rangeP: "Range %", weightedP: "Kaalutud %", consP: "Järjep. %", coverP: "Katvus %",
    kWeighted: "kaalutud täitmine", kCons: "järjepidevus", kFulAss: "täidetud / hinnatavad", kOpp: "vastupidiselt tegutsetud",
    kUnver: "kontrollimatu", kGov: "perioodist valitsuses", assessable: "hinnatavaid lubadusi", withAction: "hinnatava tegevusega",
    seis: (d, p) => `Seis ${d} · periood ${p}`, seis27: (d) => `Seis ${d} · valimised 07.03.2027`, tourStep: (a, b) => `Samm ${a} / ${b}`, tourNext: "Edasi", tourEnd: "Lõpeta",
    calc: "Arvutus", result: "Tulemus", what: "Mida see näitab.", how: "Kuidas arvutatud.", read: "Kuidas lugeda.", remember: "Pea meeles.",
  },
  en: {
    loadFail: "Loading the data failed.", retry: "Try reloading the page or download the", fullReport: "full report (PDF, in Estonian)",
    linkCopied: "Link copied", copyFromBar: "Copy from the address bar", copyLink: "Copy link",
    status: "Status", type: "Type", domain: "Area", origRef: "Reference to original", programme: "Programme",
    baseline: "Baseline", target: "Target", actual: "Actual value", fulfilPct: "Fulfilment %", deadline: "Deadline",
    delay: "Delay", role: "Party's role", consistency: "Consistency", conflict: "Type of conflict", evidence: "Evidence",
    reasoning: "Reasoning", reliability: "Reliability", lastCheck: "Last checked", sources: "Sources",
    estNote: "Some fields of this promise are not translated yet and are shown in Estonian; your browser can translate them.",
    party: "Party", total: "Total", rangeP: "Strict %", weightedP: "Weighted %", consP: "Consist. %", coverP: "Coverage %",
    kWeighted: "weighted fulfilment", kCons: "consistency", kFulAss: "fulfilled / assessable", kOpp: "opposite action",
    kUnver: "unverifiable", kGov: "of the period in government", assessable: "assessable promises", withAction: "with evidence of the party's action",
    seis: (d, p) => `As of ${d} · period ${p}`, seis27: (d) => `As of ${d} · election 07.03.2027`, tourStep: (a, b) => `Step ${a} / ${b}`, tourNext: "Next", tourEnd: "Finish",
    calc: "Calculation", result: "Result", what: "What it shows.", how: "How it is calculated.", read: "How to read it.", remember: "Keep in mind.",
  },
};
export const T = DICT[LANG];
