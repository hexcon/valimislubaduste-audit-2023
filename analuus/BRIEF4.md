# Fourth-pass brief: close the gaps (TÕENDAMATA consistency and unverified outcomes)

Read /home/claude/audit/BRIEF.md and /home/claude/audit/BRIEF3.md first. All their rules apply (evidence first, no invented data, no verbatim copying, Estonian output text, neutrality, status strings, the three ratings, the omnibus rule). Today is 2026-12-12.

## Your two targets (for your parties only), in /home/claude/audit/out/lubadused.json

1. Records with jarjepidevus "TÕENDAMATA": find the party's own action on the promise.
2. Records with staatus "KONTROLLIMATU" whose pohjendus starts with "Kontrollimata:" (not verified yet): establish the outcome. Records starting "Ebamäärane lubadus:" are vague by design; leave them unless you find the promise is in fact measurable.

## New evidence available offline

- /home/claude/audit/data/rk_eelnoud.json and /home/claude/audit/out/Riigikogu_eelnoud.csv: all 1123 XV Riigikogu bills and draft resolutions, including those rejected at first reading. Fields: bill number, title, date initiated, stage (vastu võetud / tagasi lükatud / tagasi võetud / menetluses), initiators, initiating factions ("algatajate_fraktsioonid"; "Vabariigi Valitsus" = government bill), a summary ("kokkuvote"), the Riigikogu page "url" and "api_url".
- /home/claude/audit/data/rk_loppaaletused.json and out/Riigikogu_loppaaletused.csv: final votes by faction (see BRIEF3.md).
- /home/claude/audit/data/koalitsioonid.json: governments, ministers and their parties, days in government.
- The shell can reach https://api.riigikogu.ee/ (bill details: /api/volumes/drafts/{uuid}) and https://www.riigiteataja.ee/ (law texts, entry into force) with curl or Python. Keep requests polite (2 at a time).

Query these files with grep or short Python; do not load whole files into your context.

## Rules for consistency from bills

- The party's faction (or its MPs while in that faction) initiated a bill or draft resolution that would deliver the promise: KOOSKÕLAS, role PEAMINE ALGATAJA (sole initiator) or KAASALGATAJA (with others). This holds even if the bill was rejected or withdrawn; then staatus follows the outcome as usual (usually TÄHTAEG POLE SAABUNUD or TÄITMATA).
- A government bill counts as the party's own initiative only if the responsible ministry was led by that party's minister at the time (check koalitsioonid.json); then role PEAMINE ALGATAJA. Otherwise a governing party's support comes from its vote (BRIEF3.md).
- A faction bill that goes against the promise: VASTUOLUS (rare; explain).
- MPs who had left the faction ("Fraktsioonitud") do not count as the party.
- Cite the bill's "url" (Riigikogu page) in allikate_urlid and name the bill number and stage in toendusmaterjal.
- If nothing is found after a reasonable search, leave TÕENDAMATA. Do not infer support from silence.

## Rules for outcomes

- Use primary sources first: Riigi Teataja (law in force, dates), Riigikogu bill pages, ministry and agency pages, Statistikaamet. Then ERR.
- Apply the status rules of BRIEF.md and BRIEF2.md exactly (default deadline March 2027; VASTUPIDISELT only with the party's own documented action).
- If you still cannot verify, keep KONTROLLIMATU and keep the "Kontrollimata:" prefix, adding what you checked.

## Do not change

- Records whose pohjendus contains "[Faktikontroll": change only with clear new evidence and keep the note.
- Correct ratings set from votes ("[Hääletusandmed"): keep unless a bill or source shows they are wrong.

## Budget

At most 20 WebSearch calls. WebFetch on known URLs and curl to the two allowed domains are not limited.

## Output

Write /home/claude/audit/patch/W_<PARTIES>.json in the BRIEF2.md patch format. Each changed record's pohjendus ends with " [4. voor 12.12.2026: <what changed>]". Save after every 20 records. Validate the JSON.

Final message: under 200 words. Path, patches, how many TÕENDAMATA and "Kontrollimata:" records remain for each party, new contradictions (IDs), main gaps.
