# BRIEF 6: widen programme coverage on a common basis

Read /home/claude/audit/BRIEF.md (extraction rules, schema, status rules, quoting rule) and BRIEF4.md (evidence sources and consistency rules) first. All their rules apply. Today is 2026-12-12. Output text in Estonian.

## Why

Parties' programmes were covered unevenly (estimated 15% to 70%), and each first-pass agent measured coverage on a different basis. Comparisons between parties are only fair if each programme is covered to a similar depth, measured the same way.

## Common coverage definition (use exactly this)

- A **concrete promise** is one measurable outcome or one concrete decision the party commits to (a rate, an amount, a law, a body, a deadline, a specific programme). Value statements and vague aims are not concrete promises.
- Split compound promises the same way as BRIEF.md (food VAT and medicine VAT are two).
- **Coverage = concrete promises in the dataset ÷ concrete promises in the whole programme × 100.**
- Count concrete promises in the whole programme chapter by chapter. Write the per-chapter counts into the output so the number can be checked.

## Task

1. Read the whole 2023 Riigikogu programme of your party, chapter by chapter, from the source given in your assignment.
2. List every concrete promise per chapter. Match each to existing records (out/lubadused.json, your party's prefix). Do not add duplicates of existing records; a record covering the same outcome counts as covered.
3. Add new records for uncovered concrete promises until coverage reaches **at least 60%**, or until you have added **70 new records**, whichever comes first. Choose evenly across chapters, preferring measurable and fiscally or socially significant promises. Same granularity as existing records.
4. Rate each new record with the full method: outcome status, consistency, role, evidence and sources. Use the offline evidence first (data/rk_loppaaletused.json, data/rk_eelnoud.json, data/majandus.json, data/maksuparameetrid.json, data/koalitsioonid.json; Riigi Teataja and the Riigikogu API via curl), then the web. If you cannot verify the outcome, use KONTROLLIMATU with pohjendus starting "Kontrollimata:"; if the promise is vague, start with "Ebamäärane lubadus:". Never rate from memory.
5. New IDs continue after the party's highest existing number (given in your assignment), for example KESK-101, KESK-102.
6. Do not change existing records, except: if the original text shows an existing record misstates the promise, add a patch fixing kokkuvote and originaalsonastus_viide, and say so.

## Budget and tools

At most 25 WebSearch calls. WebFetch and curl to the allowed domains are not limited. Do not use the built-in browser tools (another agent may be using them). If WebFetch returns only a summary of a long PDF, fetch it chapter by chapter with targeted prompts and say so in markused.

## Output

Write /home/claude/audit/patch/Z_katvus_<PREFIX>.json:

```json
{"cluster": "Z_katvus_<PREFIX>", "voor": 5,
 "uued_kirjed": [ <full records in the BRIEF.md schema, tyyp "programm"> ],
 "patches": [ <only fixes to existing records, BRIEF2.md format> ],
 "katvus": {"<PREFIX>": {"peatykke_kokku": 0, "peatykke_kaetud": 0, "konkreetseid_lubadusi_kokku": 0,
            "konkreetseid_andmestikus": 0, "hinnanguline_katvus_protsent": 0,
            "peatykid": [{"peatykk": "...", "konkreetseid": 0, "andmestikus": 0}],
            "markused": "how counted, which source text, any gaps"}},
 "markused": "..."}
```

Each new record must have viimase_kontrolli_kuupaev "2026-12-12". Save the file after every 15 new records. Validate the JSON.

Final message: under 200 words. Path, new records, coverage before and after (on the common basis), statuses of the new records, main gaps.
