# Third-pass brief: party consistency from Riigikogu roll-call votes

Read /home/claude/audit/BRIEF.md first. All its rules apply (evidence first, no invented data, no verbatim copying, Estonian output text, neutrality, status strings, the three ratings). Today is 2026-12-12.

## What is new

The full set of XV Riigikogu final votes (lõpphääletused) is now available offline:

- /home/claude/audit/out/Riigikogu_loppaaletused.csv (598 rows, semicolon-separated, UTF-8 with BOM). Columns: date, bill number, title, adopted, totals, each faction's position (poolt / vastu / ei osalenud / jagunenud), and each faction's counts as "poolt/vastu/erap/ei hääl/puudus". "Fraktsioonitud" = MPs outside any faction.
- /home/claude/audit/data/rk_loppaaletused.json (same data with per-faction counts and an API URL per vote; cite the "api_url" value as the source URL).
- The shell can now reach https://api.riigikogu.ee/ and https://www.riigiteataja.ee/ directly with curl or Python. Use the API for bill details: GET https://api.riigikogu.ee/api/volumes/drafts?mark=<number>&membership=15 (and /api/volumes/drafts/{uuid}).

Use grep or short Python queries on these files. Do not paste whole files into your context.

## Task

For each promise of your parties in /home/claude/audit/out/lubadused.json (programme and campaign records):

1. Find final votes on bills that directly implement, reverse or block the promised outcome. Search the CSV by subject keywords and by bill numbers already named in the record's evidence.
2. If you find a directly relevant vote, set jarjepidevus and erakonna_roll from the party's own faction position:
   - Party voted for a bill that delivers the promise: KOOSKÕLAS, role TOETAJA (or PEAMINE ALGATAJA / KAASALGATAJA if the bill page shows the party's ministry or MPs as initiator).
   - Party voted for a bill that directly goes against the promise: VASTUOLUS. If the party was in government at the time and the bill directly reversed the promise, staatus may become VASTUPIDISELT TEGUTSETUD (see BRIEF.md). An opposition party's own vote for a bill directly against its promise also counts as its own action.
   - Party voted against a bill that goes against its promise: KOOSKÕLAS, role VASTANE.
   - Party voted against a bill that delivers its promise: VASTUOLUS (explain the stated reason if you can find it; a party can oppose a bill for other reasons, then rate OSALISELT KOOSKÕLAS and say why).
   - "ei osalenud" or "jagunenud": do not infer support or opposition; note it.
3. Omnibus rule: a vote for a state budget, a supplementary budget or a bill bundling unrelated measures does not prove support for each item. Use such votes only with item-specific evidence, and say so.
4. Confidence-vote bills (title contains "usaldusküsimusega seotud"): note it in toendusmaterjal.
5. If a vote shows the promised outcome was actually adopted (or rejected) and the record says KONTROLLIMATU or the wrong status, correct staatus too. Check the law's entry into force on riigiteataja.ee where it matters.
6. Keep existing correct ratings. Change a record only with vote evidence. Always cite the vote's api_url in allikate_urlid (keep earlier useful URLs).
7. Records whose pohjendus contains "[Faktikontroll" were corrected by the independent fact-checker. Change them only with clear new vote evidence, and keep the fact-check note.

Known item to check first: bill 849 SE (17.06.2026, universities may charge for one-year Estonian-language master's programmes): Keskerakond and SDE factions voted for it. Compare with KESK-055 and SDE-043.

## Web budget

At most 10 WebSearch calls (for a party's stated reason for a vote). Riigikogu API and Riigi Teataja via curl are not limited, but keep requests polite (no more than 2 at a time).

## Output

Write /home/claude/audit/patch/V_<PARTIES>.json in the BRIEF2.md patch format ({"cluster": "...", "patches": [...], "ryhmad": [], "markused": "..."}). Each changed record's pohjendus should end with " [Hääletusandmed 12.12.2026: <what changed>]". Save after each party. Validate the JSON.

Final message: under 200 words. Path, patches per party, how many records now have vote-based consistency, new contradictions found (IDs), main gaps.
