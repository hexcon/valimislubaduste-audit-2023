# BRIEF 9: unverified outcomes and non-budget amendments

Read /home/claude/audit/BRIEF.md, BRIEF3.md, BRIEF4.md and BRIEF8.md first. Also read the rules found in qa/faktikontroll2.md and qa/faktikontroll4_A.md and _B.md. Those rules:
- A partial conflict, or a vote with a stated reason, is OSALISELT KOOSKÕLAS.
- Rejecting for lack of funds is a coalition compromise (E200-078).
- An amendment that covers only part of the promise is OSALISELT KOOSKÕLAS.
- Mass obstruction filings are weak evidence.
- The same decision is judged the same way for every party.

Today is 2026-12-14. Write all output text in Estonian.

## Target 1: unverified outcomes

These are programme records of your parties with staatus "KONTROLLIMATU" whose pohjendus starts with "Kontrollimata:" (111 in total). Earlier rounds could not find the outcome. Try again with fresh angles:
- the law in force in Riigi Teataja (shell, curl);
- the bill register data/rk_eelnoud.json and its menetlus history;
- ministry, agency and Statistikaamet pages (WebFetch);
- ERR news (WebSearch).

If you find a primary or reputable source, rate the outcome by the BRIEF.md definitions and remove the "Kontrollimata:" prefix. If you still cannot verify it, keep the prefix and add one short sentence on what you checked.

## Target 2: amendments to ordinary bills

Programme records of your parties with jarjepidevus "TÕENDAMATA". Round 8 read only budget amendment lists. For each relevant non-budget bill that has amendment votes in data/rk_muud_haaletused.json (liik "muudatusettepanek"), get its amendment list from the Riigikogu API. Look in the bill's documents for "muudatusettepanekute loetelu" or "muudatusettepanekud". Find amendments filed by your party's faction or MPs that would deliver the promise, and your faction's vote on them. Rate by the rules above.

## Do not change

Records with "[Faktikontroll" or "[Toimetaja" notes: change them only with clear new evidence, and keep the notes.

## Output

Write /home/claude/audit/patch/Zzzzzz_r9_<GROUP>.json in the BRIEF2.md patch format. Build the text from the current out/lubadused.json. Allowed fields are the ALLOWED set in scripts/apply_patches.py. Each changed pohjendus ends with " [9. voor 14.12.2026: <what changed>]". Save often and validate the JSON. Do not edit any other file.

## Budget

At most 25 WebSearch calls. WebFetch and curl to api.riigikogu.ee and www.riigiteataja.ee are not limited. Keep the API polite: at most 2 requests at a time, and slow down on HTTP 429. Do not use the built-in browser tools.

Final message: under 200 words. Give per party: KONTROLLIMATU resolved / remaining, TÕENDAMATA resolved / remaining, any new VASTUOLUS or VASTUPIDISELT (IDs), and the main gaps.
