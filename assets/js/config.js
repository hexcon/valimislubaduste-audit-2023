// Püsiväärtused: erakonnad, staatused, valdkonnarühmad ja värvid.

export const PARTIES = ["Reformierakond", "EKRE", "Keskerakond", "Eesti 200", "Isamaa", "SDE"];

// Positsioon analüüsiperioodil: g = valitsuses enamiku ajast, m = osa ajast, o = opositsioonis.
export const POSITION = {
  "Reformierakond": "g", "Eesti 200": "g", "SDE": "m",
  "EKRE": "o", "Keskerakond": "o", "Isamaa": "o",
};

export const STATUSES = [
  "TÄIDETUD", "OSALISELT TÄIDETUD", "ELLUVIIMISEL", "TÄITMATA",
  "VASTUPIDISELT TEGUTSETUD", "TÄHTAEG POLE SAABUNUD", "KONTROLLIMATU", "ENNE VALIMISI TÄIDETUD",
];
export const STATUS_LABELS = [
  "Täidetud", "Osaliselt", "Elluviimisel", "Täitmata",
  "Vastupidiselt", "Tähtaeg ees", "Kontrollimatu", "Enne valimisi",
];

// Hinnatavad staatused (lähevad protsentide nimetajasse) ja nende kaalud.
export const ASSESSABLE = STATUSES.slice(0, 5);
export const WEIGHTS = { "TÄIDETUD": 1, "OSALISELT TÄIDETUD": 0.5, "ELLUVIIMISEL": 0.25 };

export const CONSISTENCY = ["KOOSKÕLAS", "OSALISELT KOOSKÕLAS", "VASTUOLUS", "TÕENDAMATA"];

export const HEAT_GROUPS = {
  "Maksud": ["Maksupoliitika"],
  "Majandus": ["Majandus ja ettevõtlus", "Tööhõive ja palgad"],
  "Pensionid": ["Pensionid"],
  "Pered": ["Peretoetused ja sündimus"],
  "Haridus": ["Haridus", "Kõrgharidus ja teadus", "Eesti keel ja eestikeelne haridus"],
  "Tervishoid": ["Tervishoid", "Sotsiaalhoolekanne"],
  "Kaitse": ["Riigikaitse", "Siseturvalisus", "Elanikkonnakaitse"],
  "Energeetika": ["Energeetika", "Elektrihinnad"],
  "Regionaalpoliitika": ["Regionaalpoliitika", "Transport ja taristu", "Põllumajandus"],
  "Riigirahandus": ["Riigieelarve ja riigivõlg"],
};

export const partyColor = (p) => `var(--p${PARTIES.indexOf(p) + 1})`;
export const statusColor = (s) => `var(--s${STATUSES.indexOf(s) + 1})`;
export const statusLabel = (s) => STATUS_LABELS[STATUSES.indexOf(s)] || s;
