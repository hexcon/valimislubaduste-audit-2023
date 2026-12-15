# BRIEF EN2: translate evidence and reasoning into English

Translate the detail fields of each record of your party from Estonian into clear, plain English for an international reader. These texts explain what became of an election promise and why it got its rating.

## Input

analuus/out/lubadused.json is a list of records. Take every record of your party, programme and campaign alike. Translate these fields wherever they are non-empty strings:
- `toendusmaterjal` (evidence)
- `pohjendus` (reasoning)
- `alamvaldkond` (sub-area: a short label)
- `tahtaeg` (deadline text)
- `hilinemine` (delay)
- `mootuhik` (unit)

Leave out a field that is empty or null.

## Rules

- **Translate faithfully.** Add nothing, drop nothing, keep every hedge and qualifier. Do not soften, sharpen or judge. Keep the sentence order.
- **Keep these exactly:** numbers, dates, euro amounts, percentages, vote counts, bill numbers (for example "509 SE", "944 OE", "894 AE"), IDs (for example REF-025, KESK-149), URLs and quoted document numbers.
  - Write decimals with a point.
  - Write dates as DD.MM.YYYY, as in the source.
  - Write euro amounts as "€100", "€1.2 million" or "€1.2 billion".
- **Status and rating words** that appear in the text in capitals: translate them as follows, and also add the Estonian term in brackets the first time each appears in a record, for example "PARTLY FULFILLED (OSALISELT TÄIDETUD)".

  | Estonian | English |
  |---|---|
  | TÄIDETUD | FULFILLED |
  | OSALISELT TÄIDETUD | PARTLY FULFILLED |
  | ELLUVIIMISEL | IN PROGRESS |
  | TÄITMATA | NOT FULFILLED |
  | VASTUPIDISELT TEGUTSETUD | OPPOSITE ACTION |
  | TÄHTAEG POLE SAABUNUD | NOT YET DUE |
  | KONTROLLIMATU | UNVERIFIABLE |
  | ENNE VALIMISI TÄIDETUD | FULFILLED BEFORE THE ELECTION |
  | KOOSKÕLAS | CONSISTENT |
  | OSALISELT KOOSKÕLAS | PARTLY CONSISTENT |
  | VASTUOLUS | CONTRADICTS |
  | TÕENDAMATA | NO EVIDENCE |
  | PEAMINE ALGATAJA | MAIN INITIATOR |
  | KAASALGATAJA | CO-INITIATOR |
  | TOETAJA | SUPPORTER |
  | PASSIIVNE OSALEJA | PASSIVE PARTICIPANT |
  | VASTANE | OPPONENT |
  | ROLLI EI SAA TÕENDADA | ROLE CANNOT BE SHOWN |

- **Prefixes and notes:**
  - "Kontrollimata:" becomes "Unverified:".
  - "Ebamäärane lubadus:" becomes "Vague promise:".
  - Bracketed audit notes are translated with their labels. For example, "[Faktikontroll 3, 14.12.2026: …]" becomes "[Fact-check 3, 14.12.2026: …]", "[Toimetaja, 14.12.2026: …]" becomes "[Editor, 14.12.2026: …]", "[8. voor 14.12.2026: …]" becomes "[Round 8, 14.12.2026: …]" and "[Uuendus …]" becomes "[Update …]".
- **Proper names:** keep Estonian names. Add a short English gloss in brackets the first time it helps: Riigikogu (parliament), Riigi Teataja (State Gazette), Kaitseliit (Defence League), Töötukassa (Unemployment Insurance Fund), Tervisekassa (Health Insurance Fund), RMK (State Forest Management Centre), ERR (Estonian Public Broadcasting).
  - Translate law names, with the Estonian name kept in brackets the first time. Example: "Income Tax Act (tulumaksuseadus)".
  - Keep party names as written (Reformierakond, Keskerakond, Isamaa, EKRE, Eesti 200, SDE).
  - "fraktsioon" is "faction"; "eelnõu" is "bill"; "muudatusettepanek" is "amendment"; "esimene lugemine" is "first reading"; "lõpphääletus" is "final vote".
  - "poolt" is "for", "vastu" is "against", "erapooletu" is "abstained" and "ei hääletanud" is "did not vote".
- **Term list:**
  - tulumaksuvaba miinimum: tax-free allowance
  - käibemaks: VAT
  - julgeolekumaks: security tax
  - automaks: car tax
  - riigieelarve: state budget
  - lisaeelarve: supplementary budget
  - omavalitsus: local government
  - koalitsioonilepe: coalition agreement
  - usaldusküsimus: confidence vote
  - stenogramm: verbatim record
  - seletuskiri: explanatory memorandum
  - määrus: regulation
  - korraldus: order
- **Short fields:** translate `alamvaldkond` as a short label. For `tahtaeg`, an example is "2027. a märts (Riigikogu koosseisu lõpp)", which becomes "March 2027 (end of the Riigikogu term)".

## Output

Write a working file per party (for example /tmp/detail_en_<PARTY>.json) and merge it into analuus/data/en/detail_en.json as {id: {field: {et, en}}}, a JSON object that maps each id to an object of translated fields. Example:

    {"REF-001": {"toendusmaterjal": "…", "pohjendus": "…", "alamvaldkond": "…", "tahtaeg": "…"}}

- Include exactly the fields that were non-empty in the input.
- Work in batches of about 15 records. Save the file after each batch, so that a restart can continue from where it stopped. If the file already exists, keep its entries and continue with the missing ids.
- At the end, validate the JSON and check that every id and every non-empty field is present.
- Use a script to check that every number and every bill number in each source field also appears in its translation. Ignore differences in thousands separators. Fix any mismatch.
- Do not edit any other file and do not use web search.

Final message: under 80 words, giving the counts and whether the number check passed.
