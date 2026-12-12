# Shared brief: audit of Estonian parties' 2023 Riigikogu election promises

Read this whole file before you start. Every agent uses the same method and schema.

## Context

- Election date: 2023-03-05. Analysis period: 2023-03-05 to 2026-12-12 (today).
- Parties: Reformierakond (REF), EKRE (EKRE), Keskerakond (KESK), Eesti 200 (E200), Isamaa (ISA), SDE (SDE).
- All output text (summaries, reasoning, evidence) must be in Estonian. JSON keys stay as given below.
- Your model knowledge ends mid-2026 and may be wrong. Verify every fact by web research. Search for events up to December 2026.
- Core rule: evidence first. If you cannot verify a claim, mark it "KONTROLLIMATU" or leave the field null. Never invent URLs, bill numbers, statistics, vote counts, dates or quotes. Only record a URL you actually opened or that a search returned.
- Strict political neutrality. Apply identical criteria to every party. Do not call a broken promise a lie.

## Tools

- Use WebSearch and WebFetch for the web. Shell curl/wget cannot reach these sites.
- If an original programme page is gone, try WebFetch on `https://web.archive.org/web/2023/<original-url>`.
- If WebFetch declines a site, do not go around it. Use another source and note the gap.
- Save intermediate results to your output file often, so work survives a context limit.

## Source tiers

1. Primary: riigiteataja.ee, riigikogu.ee, api.riigikogu.ee, valitsus.ee, fin.ee, stat.ee, andmed.stat.ee, emta.ee, riigikontroll.ee, eestipank.ee, sotsiaalkindlustusamet.ee, tervisekassa.ee, hm.ee, sm.ee, kaitseministeerium.ee, valimised.ee, Eurostat, OECD, European Commission.
2. Independent: ERR, Eelarvenõukogu, Arenguseire Keskus, Praxis, universities.
3. Supplementary: Delfi, Postimees, Äripäev, Eesti Ekspress, Õhtuleht, party press releases.

A party's own claim of fulfilment is not sufficient evidence. Aim for two independent sources for each important rating.

## Quoting rule (strict)

Do not copy programme text or article text verbatim into the data. In `originaalsonastus_viide` give a precise locator (chapter, section heading, page) so a reader can find the original. Write `kokkuvote` in your own words.

## Promise extraction (party agents)

- Read the whole 2023 Riigikogu programme, all chapters and subpages. Confirm it is the 2023 Riigikogu programme, not a general, local or EP programme.
- Extract concrete, verifiable promises. Do not stop at the 10 to 20 headline promises.
- Split compound promises into separate measurable ones (food VAT and medicine VAT are two promises). Do not double count. Keep granularity equal across parties: one promise is one measurable outcome or one concrete decision.
- If the programme is too large to cover fully, cover every chapter proportionally, with at least 60 promises, and report honest coverage (share of chapters and estimated share of concrete promises covered).
- Vague value statements without a measurable outcome: include only the notable ones, status KONTROLLIMATU.
- Also look for pre-election campaign promises by party leaders (2022-01-01 to 2023-03-05), especially on taxes, car tax, VAT, income tax, family benefits and the budget. Record them with `tyyp: "kampaania"`. They are kept out of programme statistics.

## Status values (field `staatus`, use exactly these strings)

- TÄIDETUD: promised result achieved, confirmed by independent evidence.
- OSALISELT TÄIDETUD: a significant part achieved, goal not fully met.
- ELLUVIIMISEL: a concrete law, funding, contract or started activity exists, end result not yet reached.
- TÄITMATA: result not achieved and deadline passed, or promise officially dropped.
- VASTUPIDISELT TEGUTSETUD: the party supported or carried out a decision in direct conflict with its promise.
- TÄHTAEG POLE SAABUNUD: deadline is in the future, no final rating possible.
- KONTROLLIMATU: vague promise, no metrics or insufficient evidence.
- ENNE VALIMISI TÄIDETUD: result already achieved before 2023-03-05.

Default deadline when none is given: end of this Riigikogu's term (March 2027). With that default, a promise with no progress so far is TÄHTAEG POLE SAABUNUD unless the party dropped it or acted against it. Use TÄITMATA when an explicit deadline passed or the promise was dropped.

Always distinguish: bill submitted, law adopted, law in force, funding allocated, real result achieved. A submitted bill alone is not fulfilment.

## Three separate ratings

A. `staatus`: did the promised outcome happen in Estonia, whoever did it.
B. `jarjepidevus`: did the party act consistently with the promise. Values: "KOOSKÕLAS", "OSALISELT KOOSKÕLAS", "VASTUOLUS", "TÕENDAMATA". Check bills, amendments, votes, coalition agreements, ministerial decisions, budget proposals, opposition activity.
C. `erakonna_roll`: "PEAMINE ALGATAJA", "KAASALGATAJA", "TOETAJA", "PASSIIVNE OSALEJA", "VASTANE", "BLOKEERIJA", "OTSUSTUSPROTSESSIST KÕRVAL", "ROLLI EI SAA TÕENDADA".

Do not punish an opposition party for lacking a majority. Do not credit an opposition party because the government did something similar. If a party submitted a matching bill that others voted down: staatus per outcome (usually TÄITMATA or TÄHTAEG POLE SAABUNUD), jarjepidevus KOOSKÕLAS.

VASTUPIDISELT TEGUTSETUD applies only with documented action by the party itself (vote, ministerial decision, coalition agreement signature). Classify the cause in `vastuolu_liik`: "teadlik poliitikamuutus", "koalitsioonikompromiss", "väliste asjaolude muutumine", "objektiivne suutmatus", or null.

## Domains (field `valdkond`, use exactly one)

Maksupoliitika; Riigieelarve ja riigivõlg; Majandus ja ettevõtlus; Tööhõive ja palgad; Pensionid; Peretoetused ja sündimus; Haridus; Kõrgharidus ja teadus; Tervishoid; Sotsiaalhoolekanne; Riigikaitse; Siseturvalisus; Elanikkonnakaitse; Välispoliitika; Euroopa Liit ja NATO; Ukraina toetamine; Kodakondsus ja immigratsioon; Eesti keel ja eestikeelne haridus; Energeetika; Elektrihinnad; Keskkond ja kliimapoliitika; Metsandus; Põllumajandus; Regionaalpoliitika; Transport ja taristu; Elamumajandus; Digitaliseerimine ja e-riik; Õigusriik ja demokraatia; Valimissüsteem; Riigireform ja bürokraatia; Kultuur ja sport; Muud valdkonnad

## Promise record schema (JSON object per promise)

```json
{
  "id": "REF-001",
  "erakond": "Reformierakond",
  "tyyp": "programm",
  "valdkond": "Maksupoliitika",
  "alamvaldkond": "Tulumaks",
  "originaalsonastus_viide": "Programmi ptk 'Maksud', lk 12, punkt 3",
  "kokkuvote": "Neutraalne ühelauseline kokkuvõte oma sõnadega",
  "allika_url": "https://...",
  "peatykk": "lk 12 / peatükk",
  "lubaduse_kuupaev": "2023-01-14",
  "algvaartus": null,
  "sihtvaartus": null,
  "mootuhik": null,
  "tahtaeg": "2027-03 (vaikimisi)",
  "tegelik_vaartus": null,
  "viimase_kontrolli_kuupaev": "2026-12-12",
  "staatus": "TÄIDETUD",
  "taitmise_protsent": null,
  "hilinemine": null,
  "erakonna_roll": "PEAMINE ALGATAJA",
  "jarjepidevus": "KOOSKÕLAS",
  "vastuolu_liik": null,
  "toendusmaterjal": "Mis otsus, seadus (eelnõu nr), kuupäevad, hääletus",
  "allikate_urlid": ["https://...", "https://..."],
  "pohjendus": "Miks see staatus",
  "usaldusvaarsus": "kõrge"
}
```

- `algvaartus`, `sihtvaartus`, `tegelik_vaartus` are numbers when the promise is numeric, else null. `taitmise_protsent` = (tegelik − alg) / (siht − alg) × 100, uncapped, may be negative or above 100; null when not computable.
- `usaldusvaarsus`: "kõrge", "keskmine" or "madal".
- ID prefixes: REF, EKRE, KESK, E200, ISA, SDE. Campaign promises: prefix plus "-K01" and so on.

## Party agent output

Write `/home/claude/audit/data/<PREFIX>.json`:

```json
{
  "erakond": "...",
  "programm": {"pealkiri": "...", "url": "...", "arhiivi_url": null, "kinnitatud_2023_riigikogu_programm": true, "muudetud_parast_valimisi": "teadmata / ei / jah + selgitus"},
  "katvus": {"peatykke_kokku": 0, "peatykke_kaetud": 0, "hinnanguline_katvus_protsent": 0, "markused": "..."},
  "lubadused": [ ... ],
  "markused": "vastuolulised või puuduvad andmed"
}
```

Validate that the file parses as JSON before you finish (python3 -c "import json;json.load(open(...))").

Your final message: under 250 words. Give the file path, promise count, coverage, and the main data gaps. Do not paste the data.
