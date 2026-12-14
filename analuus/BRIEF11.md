# BRIEF 11: small editor items left in HANDOFF

Read /home/claude/audit/BRIEF.md, BRIEF3.md and BRIEF4.md first. Also read the rules in qa/faktikontroll2.md, qa/faktikontroll4_A.md and qa/faktikontroll4_B.md. Today is 2026-12-14. Write all output text in Estonian.

Work from the current out/lubadused.json. Before you start, run:

    cd /home/claude/audit && python3 scripts/apply_patches.py >/dev/null && python3 scripts/compute.py >/dev/null

For each item, check the primary source. Patch only when the evidence is clear. Keep all existing notes.

1. ISA-109: the record lacks Isamaa's vote on rejecting bill 610 SE (forest owners' compensation). Look it up in data/rk_muud_haaletused.json. Add it if relevant, and rate it the same way as SDE-086, which concerns the same vote.
2. REF-130 and REF-093: check whether they describe the same ferry procurement. If they do, make the status and the evidence consistent, and say so in both records.
3. EKRE-110 and EKRE-111: EKRE voted against bill 831 SE (international protection). Find EKRE's stated reason in the plenary stenogram through the Riigikogu API (api/steno). Then rate jarjepidevus by the round 5 rules: a vote with a stated reason, or a partial conflict, is OSALISELT KOOSKÕLAS.
4. Text fixes from qa/faktikontroll6_B.md for ISA-023, ISA-048, ISA-121 and KESK-051: apply the small inaccuracies listed there. They change no rating.
5. REF-051 and KESK-095 cite a mirror site (adr-docs.karlerss.com). Try once more to find a primary source for the same documents: the Ministry of Culture's document register, a press release, or Riigi Teataja. If there is none, leave the records unchanged.
6. KESK-144: find the date the cancer control plan's implementation plan (rakenduskava) was approved. If it was approved after 5.03.2023, the status is TÄIDETUD, not ENNE VALIMISI TÄIDETUD.
7. ISA-134: the entry restriction for Russian citizens has wider exceptions than humanitarian ones. Decide whether the status should be OSALISELT TÄIDETUD, and give the reason.
8. SDE-052: add bill 338 SE to the evidence if it is relevant, as KESK-114 does.
9. E200-126: check whether its link to bill 789 SE is direct or indirect. Adjust the wording only.
10. REF-117: qa/faktikontroll6_A.md calls it borderline. Look again and decide.

## Output

Write /home/claude/audit/patch/Zzzzzzzzzzzz_toimetaja6.json in the BRIEF2.md patch format. Allowed fields are the ALLOWED set in scripts/apply_patches.py. Each changed pohjendus ends with " [Toimetaja, 14.12.2026: <what changed>]". Validate the JSON.

Write a short report, /home/claude/audit/qa/toimetaja6.md, with one line per item: what you did and why. Do not edit any other file.

## Budget

At most 8 WebSearch calls. curl to api.riigikogu.ee and www.riigiteataja.ee is not limited. Do not use the built-in browser tools.

Final message: under 150 words.
