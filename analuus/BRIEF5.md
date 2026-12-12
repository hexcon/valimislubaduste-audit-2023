# BRIEF 5: independent re-check before publication

You are an independent fact-checker. You did not produce any of the data. Read /home/claude/audit/BRIEF.md, BRIEF3.md and BRIEF4.md for the method, status definitions and rules. Today is 2026-12-12. Output text in Estonian.

## Why

The earlier fact-check (/home/claude/audit/qa/faktikontroll.md) was done before two later passes: vote data (patch/V_*.json) and the bill register (patch/W_*.json), about 300 changes. The site is about to be shared publicly. The most sensitive ratings are the ones saying a party acted against its own promise.

## Inputs

- /home/claude/audit/out/lubadused.json: the current dataset (715 records).
- /home/claude/audit/patch/V_*.json and W_*.json: the changes to check. X_toimetaja.json is an editor fix.
- Offline evidence: data/rk_loppaaletused.json (final votes by faction), data/rk_eelnoud.json (all 1123 bills with initiating factions), data/koalitsioonid.json.
- The shell can reach api.riigikogu.ee and www.riigiteataja.ee with curl or Python.
- qa/faktikontroll.md lists six open questions: REF-009, E200-052, KESK-069, REF-050, REF-062, KESK-045.

## Tasks

1. Check EVERY record that now has staatus "VASTUPIDISELT TEGUTSETUD" or jarjepidevus "VASTUOLUS" (about 27). For each:
   - Open the cited bill page, vote record or source and confirm the facts (bill number, date, the party's faction position, what the bill did).
   - Confirm it is the party's own action, not the government's or a former member's. Opposition parties need their own vote or bill.
   - Apply the omnibus rule: a budget vote or bundled bill does not prove support for each item.
   - Check that the promise text and the decision really conflict. A partial or indirect conflict is OSALISELT KOOSKÕLAS, not VASTUOLUS.
   - Check consistency: the same decision must be judged the same way for every party that voted the same way on the same kind of promise.
2. Check a random sample of 40 other records changed in V_* and W_* (use Python's random with seed 5). Cover all six parties. Confirm the cited source supports the rating.
3. Resolve the six open questions from the first fact-check, or state clearly why not.
4. Look for any URL in the dataset that is not a primary or reputable source (copy sites, aggregators, social media). Flag and fix.

## Budget

At most 20 WebSearch calls. WebFetch on cited URLs and curl to the two Riigikogu/Riigi Teataja domains are not limited. Do not use the built-in browser tools.

## Outputs

- /home/claude/audit/patch/Y_faktikontroll2.json in the BRIEF2.md patch format, with a patch only where you found a definite error with evidence. Each changed pohjendus ends with " [Faktikontroll 2, 12.12.2026: <what changed>]".
- /home/claude/audit/qa/faktikontroll2.md in Estonian: (a) result per contradiction case (kinnitatud / parandatud / lahtine, with reason), (b) results for the 40-record sample, (c) the six open questions, (d) source-quality findings, (e) the share of checked records that needed a correction and an overall reliability assessment.

Validate the JSON. Final message: under 200 words with counts.
