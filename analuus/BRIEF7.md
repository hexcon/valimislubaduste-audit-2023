# BRIEF 7: independent check of the round 6 coverage records

You are an independent fact-checker. You did not produce any of the data. Read /home/claude/audit/BRIEF.md, BRIEF3.md, BRIEF4.md and BRIEF5.md for the method, status definitions and rules. Today is 2026-12-14. Write all output text in Estonian.

## Why

Round 6 (BRIEF6.md) added 199 new programme records in patch/Z_katvus_*.json (field `uued_kirjed`). Nobody has checked them independently. The site is public and has been shared on Reddit.

## Inputs

- /home/claude/audit/out/lubadused.json: the current dataset (914 records). The round 6 records are the IDs listed in `uued_kirjed` of patch/Z_katvus_<PARTY>.json.
- The same files hold each agent's `katvus` block and notes (`markused`) on gaps.
- Offline evidence: data/rk_loppaaletused.json (final votes by faction), data/rk_eelnoud.json (all 1123 bills with initiating factions), data/koalitsioonid.json.
- The shell can reach api.riigikogu.ee and www.riigiteataja.ee with curl or Python. Party websites, Wayback Machine and most other sites are reachable only through WebFetch.
- qa/faktikontroll2.md holds the round 5 rules. Follow them: a partial or indirect conflict, or a vote with a stated reason, is OSALISELT KOOSKÕLAS, not VASTUOLUS. The same decision is judged the same way for every party.

## Tasks

1. Check EVERY round 6 record of your parties. For each record:
   - The promise text matches the party's programme (originaalsonastus_viide, peatykk). Fetch the programme with WebFetch if needed.
   - Every cited URL exists and supports the claim. No invented bill numbers, dates, figures or quotes.
   - The status fits the evidence and the definitions. TÄIDETUD needs a law, decision or figure that meets the promise.
   - Role and consistency (erakonna_roll, jarjepidevus) rest on the party's own vote, bill or ministry. Apply the omnibus rule: a budget vote does not prove support for each item.
   - Records marked "Kontrollimata:" (KONTROLLIMATU): try to find a primary source. If you find one, rate the record. If not, leave it.
2. Compare the same promise across parties. A record that matches an existing record of another party (same law or vote) must be rated the same way.
3. Extra items, only for the parties named in your assignment:
   - REF-058: compare the summary with the Reformierakond programme text (about p. 43). Fix it if it misstates the promise.
   - REF-051 and KESK-095: these cite a mirror site (adr-docs.karlerss.com). Find the same contract in the Ministry of Culture document register or another primary source and replace the URL. If you cannot, say so.
4. Flag any URL that is not a primary or reputable source.

## Patch format

Write /home/claude/audit/patch/Zy_faktikontroll3_<GROUP>.json. Use the format of patch/Y_faktikontroll2.json: {"cluster": "...", "patches": [{"id": "...", "<field>": <value>, ...}]}. Patch only where you found a definite error with evidence. Allowed fields are the ALLOWED set in scripts/apply_patches.py. Each changed pohjendus ends with " [Faktikontroll 3, 14.12.2026: <what changed>]". Validate the JSON. Do not edit any other file in patch/ or data/.

## Report

Write /home/claude/audit/qa/faktikontroll3_<GROUP>.md in Estonian:
(a) the result per record (kinnitatud / parandatud / lahtine), one line each,
(b) the KONTROLLIMATU records you resolved,
(c) the extra items,
(d) source-quality findings,
(e) the share of checked records that needed a correction, and an overall reliability assessment.

## Budget

At most 25 WebSearch calls. WebFetch on cited URLs and curl to the two Riigikogu and Riigi Teataja domains are not limited. Do not use the built-in browser tools.

Final message: under 200 words, with counts.
