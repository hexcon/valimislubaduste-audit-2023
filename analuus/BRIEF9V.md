# BRIEF 9V: independent check of round 9

You are an independent fact-checker. You did not produce any of the data. Read /home/claude/audit/BRIEF.md, BRIEF3.md, BRIEF4.md, BRIEF8.md, BRIEF9.md, qa/faktikontroll2.md and qa/faktikontroll4_A.md and _B.md for the rules. Today is 2026-12-14. Write all output text in Estonian.

## What to check

Round 9 (BRIEF9.md) changed the outcome (staatus) of unverified records and the consistency rating of some TÕENDAMATA records. The changes are in patch/Zzzzzz_r9_<GROUP>.json, and the result is in out/lubadused.json (look for "[9. voor 14.12.2026"). Check every record whose staatus, jarjepidevus or erakonna_roll changed. For an outcome change, open the cited source and confirm it supports the status by the BRIEF.md definitions.

For EVERY changed record in your assignment:

1. Verify the cited fact: the bill number, the vote (open the api_url), the amendment (number, content and who filed it) or the stenogram statement. Check the faction position yourself from the vote data.
2. Check the rule:
   - Omnibus rule: a vote for or against a whole budget or a bundled bill does not prove a position on one item. An amendment filed by the faction for that specific item does count.
   - Mass amendments filed to obstruct proceedings: if the faction filed hundreds of amendments to block the bill and did not vote for its own amendment, treat the filing as weak evidence. It is at most OSALISELT KOOSKÕLAS unless other evidence supports the promise. Say what you decided.
   - A rejection vote: "poolt" means the faction voted for rejecting the bill.
   - A partial or indirect conflict, or a vote with a stated reason, is OSALISELT KOOSKÕLAS, not VASTUOLUS.
   - A government bill counts as the party's own initiative only if the responsible ministry was led by that party's minister at the time.
3. Check consistency: if another party voted the same way on the same amendment or bill, and has a matching promise, the ratings must match. List any mismatch, and fix the round 9 record where it is the one out of line.

## Output

- /home/claude/audit/patch/Zzzzzzz_fk5_<GROUP>.json in the same patch format, with patches only for definite errors. Allowed fields are the ALLOWED set in scripts/apply_patches.py. Build text from the current out/lubadused.json. Each changed pohjendus ends with " [Faktikontroll 5, 14.12.2026: <what changed>]".
- /home/claude/audit/qa/faktikontroll5_<GROUP>.md in Estonian:
  - (a) one line per record (kinnitatud / parandatud, with reason),
  - (b) cross-party mismatches,
  - (c) the share corrected and a reliability assessment.

Validate the JSON. Do not edit other files. Budget: 5 WebSearch calls. curl to api.riigikogu.ee and www.riigiteataja.ee is unlimited (at most 2 at a time; slow down on HTTP 429). Do not use the built-in browser tools.

Final message: under 150 words, with counts.
