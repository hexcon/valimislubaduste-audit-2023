# BRIEF 8: find the party's own action for TÕENDAMATA promises

Read /home/claude/audit/BRIEF.md, BRIEF3.md and BRIEF4.md first. All their rules apply: evidence first, no invented data, no verbatim copying, neutrality, the status strings, the three ratings and the omnibus rule. Also follow the round 5 rules in qa/faktikontroll2.md: a partial or indirect conflict, or a vote with a stated reason, is OSALISELT KOOSKÕLAS, not VASTUOLUS. Judge the same decision the same way for every party. Today is 2026-12-14. Write all output text in Estonian.

## Why

463 programme promises still have jarjepidevus "TÕENDAMATA": no vote, bill or ministry decision of the party itself has been found. Round 4 searched final votes and the bill register. This round adds new evidence that nobody has used yet.

## New evidence (offline)

- **data/rk_muud_haaletused.json** (also out/Riigikogu_muud_haaletused.csv): all other XV Riigikogu plenary votes, with each faction's position. These are about 440 votes on rejecting bills at first reading ("tagasilükkamine"), about 550 votes on amendments ("muudatusettepanek"), about 100 votes on suspending a reading ("katkestamine") and others. Each vote is linked to its bill (eelnou_nr) where known.
  - On a rejection vote, "poolt" means the faction voted FOR rejecting the bill.
  - Example: an opposition faction's bill that would deliver a governing party's promise is rejected. If the governing faction voted to reject, that is evidence against the promise. Rate it OSALISELT KOOSKÕLAS or VASTUOLUS by the round 5 rules, and check for a stated reason in the stenogram where you can.
  - Example: a faction voted against rejecting another party's bill that would deliver its own promise. That is support: KOOSKÕLAS, role TOETAJA.
- **r8/kandidaadid_<PARTY>.json**: for each TÕENDAMATA record, up to 8 candidate bills matched by keywords. These are only hints and many are noise. Use them as a starting point, and search data/rk_eelnoud.json yourself with your own terms.
- data/rk_eelnoud.json, data/rk_loppaaletused.json and data/koalitsioonid.json, as in BRIEF4.md.
- The shell can reach api.riigikogu.ee (bill details, documents, stenograms) and www.riigiteataja.ee with curl or Python. Keep requests polite: at most 2 at a time.

Query these files with grep or short Python. Do not load whole files into your context.

## Task

For EVERY programme record of your party with jarjepidevus "TÕENDAMATA" (list it from out/lubadused.json):

1. Look for the party's own action on THIS promise:
   - a bill by its faction;
   - its faction's position on a relevant final vote, rejection vote or amendment vote;
   - a government bill or decision from a ministry led by the party's minister at the time.
2. If found, set jarjepidevus, erakonna_roll and vastuolu_liik by the BRIEF3/BRIEF4 rules. Cite the bill page or the vote api_url in allikate_urlid, and name the bill number, vote type, date and faction position in toendusmaterjal. Keep the existing text and add to it.
3. If the vote was a confidence vote ("usaldusküsimus") or an omnibus bill, it does not prove a position on one item.
4. If nothing relevant exists, leave the record unchanged. Do not infer support from silence. An unrelated keyword match is not evidence.
5. You may also fix a staatus when the evidence you find clearly shows it is wrong. Explain it.

## Do not change

Records with a "[Faktikontroll" or "[Toimetaja" note: change them only with clear new evidence, and keep the note.

## Output

Write /home/claude/audit/patch/Zx_r8_<PARTY>.json in the BRIEF2.md patch format: {"cluster": "...", "patches": [...]}. Allowed fields are the ALLOWED set in scripts/apply_patches.py. Each changed pohjendus ends with " [8. voor 14.12.2026: <what changed>]". Save after every 20 records. Validate the JSON. Do not edit any other file.

## Budget

At most 10 WebSearch calls. You should rarely need them. curl to the two allowed domains is not limited. Do not use the built-in browser tools.

Final message: under 200 words. Give how many records you examined, how many changed (KOOSKÕLAS, OSALISELT KOOSKÕLAS, VASTUOLUS), how many stay TÕENDAMATA, any new contradictions (IDs), and the main gaps.
