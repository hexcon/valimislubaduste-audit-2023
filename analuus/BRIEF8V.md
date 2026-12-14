# BRIEF 8V: independent check of round 8 (party's own action)

You are an independent fact-checker. You did not produce any of the data. Read /home/claude/audit/BRIEF.md, BRIEF3.md, BRIEF4.md, BRIEF8.md and qa/faktikontroll2.md for the rules. Today is 2026-12-14. Write all output text in Estonian.

## What to check

Round 8 changed the consistency rating (jarjepidevus, erakonna_roll) of 66 programme records. The changes are in patch/Zzz_r8_<PARTY>.json, and the result is in out/lubadused.json (look for "[8. voor 14.12.2026"). New evidence used: data/rk_muud_haaletused.json (rejection, amendment and suspension votes by faction), budget amendment lists from the Riigikogu API, and stenograms.

For EVERY changed record in your assignment:

1. Verify the cited fact: the bill number, the vote (open the api_url), the amendment (number, content and who filed it) or the stenogram statement. Check the faction position yourself from the vote data.
2. Check the rule:
   - Omnibus rule: a vote for or against a whole budget or a bundled bill does not prove a position on one item. An amendment filed by the faction for that specific item does count.
   - Mass amendments filed to obstruct proceedings: if the faction filed hundreds of amendments to block the bill and did not vote for its own amendment, treat the filing as weak evidence. It is at most OSALISELT KOOSKÕLAS unless other evidence supports the promise. Say what you decided.
   - A rejection vote: "poolt" means the faction voted for rejecting the bill.
   - A partial or indirect conflict, or a vote with a stated reason, is OSALISELT KOOSKÕLAS, not VASTUOLUS.
   - A government bill counts as the party's own initiative only if the responsible ministry was led by that party's minister at the time.
3. Check consistency: if another party voted the same way on the same amendment or bill, and has a matching promise, the ratings must match. List any mismatch, and fix the round 8 record where it is the one out of line.

## Output

- /home/claude/audit/patch/Zzzz_fk4_<GROUP>.json in the same patch format, with patches only for definite errors. Allowed fields are the ALLOWED set in scripts/apply_patches.py. Build text from the current out/lubadused.json. Each changed pohjendus ends with " [Faktikontroll 4, 14.12.2026: <what changed>]".
- /home/claude/audit/qa/faktikontroll4_<GROUP>.md in Estonian:
  - (a) one line per record (kinnitatud / parandatud, with reason),
  - (b) cross-party mismatches,
  - (c) the share corrected and a reliability assessment.

Validate the JSON. Do not edit other files. Budget: 5 WebSearch calls. curl to api.riigikogu.ee and www.riigiteataja.ee is unlimited (at most 2 at a time; slow down on HTTP 429). Do not use the built-in browser tools.

Final message: under 150 words, with counts.
