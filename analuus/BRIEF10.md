# BRIEF 10: last pass on unverified outcomes

Read /home/claude/audit/BRIEF.md and BRIEF9.md first. All their rules apply. Today is 2026-12-14. Write all output text in Estonian.

## Target

Programme records of your parties with staatus "KONTROLLIMATU" whose pohjendus starts with "Kontrollimata:". There are 78 in total; take them from out/lubadused.json.

Order of work:
1. First the records that round 9 did not search again because its search budget ran out. Their pohjendus has no "[9. voor" note, or the note says the record was not checked.
2. Then the rest.

For each record, look for the outcome:
- Use WebSearch with specific terms: the measure's own name, the agency, a number from the promise.
- Look at the agency's annual report or statistics page.
- Use Riigi Teataja (shell, curl) for regulations and decrees, not only laws.

Find the primary or reputable source and rate the outcome by the BRIEF.md definitions.
- Remove the "Kontrollimata:" prefix only if a source supports the status.
- If nothing is found, keep the prefix and add one short sentence on what you checked.
- If the promise turns out not to be measurable, mark it vague: start the pohjendus with "Ebamäärane lubadus:".

Do not change jarjepidevus or erakonna_roll unless you find clear new evidence. Keep all "[Faktikontroll" and "[Toimetaja" notes.

## Output

Write /home/claude/audit/patch/Zzzzzzzzz_r10_<GROUP>.json in the BRIEF2.md patch format. Build the text from the current out/lubadused.json. Allowed fields are the ALLOWED set in scripts/apply_patches.py. Each changed pohjendus ends with " [10. voor 14.12.2026: <what changed>]". Validate the JSON. Do not edit any other file.

## Budget

At most 25 WebSearch calls. WebFetch is not limited. Do not use the built-in browser tools.

Final message: under 150 words. Give per party: resolved, remaining, and the main gaps.
