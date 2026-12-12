# Second-pass brief: verification by topic cluster

Read /home/claude/audit/BRIEF.md first. All its rules apply (evidence first, no invented URLs or numbers, no verbatim copying, Estonian output text, neutrality, status strings, the three ratings).

## Why this pass exists

The first pass extracted promises for six parties, but many records are KONTROLLIMATU only because research time ran out. You verify one topic cluster across ALL parties, so the same fact gets the same rating for every party.

## Inputs

- Your worklist: /home/claude/audit/work2/<CLUSTER>.json. It holds every promise in your cluster for all six parties, with current ratings.
- Verified reference data. Read these BEFORE any web search; they answer many records without searching:
  - /home/claude/audit/data/haaletused.json (key laws and roll-call votes by party)
  - /home/claude/audit/data/majandus.json (economic indicators with sources)
  - /home/claude/audit/data/maksuparameetrid.json (tax and benefit parameters by year, repealed plans)
  - /home/claude/audit/data/koalitsioonid.json (governments, ministers, days in government)
- Evidence and URLs already in other records of your worklist. A fact verified for one party's record can be reused for another party's record on the same subject.

## Method

1. Group the records by the underlying outcome (for example "food VAT rate", "teacher pay level", "four-lane highways"). Many parties promise the same thing.
2. For each group, establish what happened in Estonia through 2026-12-12 from a source you opened.
3. Re-rate records whose status is KONTROLLIMATU, and any record whose rating conflicts with the verified fact or with another party's record on the same fact. Outcome status (staatus) must be identical for identical promised outcomes across parties. Party-specific ratings (jarjepidevus, erakonna_roll) differ by party and need party-specific evidence (bills, votes, ministerial decisions). Use haaletused.json for votes. Without evidence leave jarjepidevus "TÕENDAMATA" and role "ROLLI EI SAA TÕENDADA".
4. Status rules to apply uniformly:
   - Promise with no explicit deadline and outcome not achieved: "TÄHTAEG POLE SAABUNUD" (default deadline March 2027), unless the party itself dropped it or acted against it. State the measured current value in tegelik_vaartus and say in pohjendus which direction the outcome moved.
   - "VASTUPIDISELT TEGUTSETUD" only with documented action by that party itself (vote, ministerial decision, coalition agreement). An opposition party is never rated this because the government did the opposite.
   - Do not credit an opposition party's role when the government achieved a similar outcome: staatus may be TÄIDETUD, role "OTSUSTUSPROTSESSIST KÕRVAL" or as evidenced.
   - A promise too vague to measure stays KONTROLLIMATU. Start pohjendus with "Ebamäärane lubadus:" in that case. If you simply could not verify, start pohjendus with "Kontrollimata:".
   - Never rate from model memory. Every changed rating needs at least one source URL you opened in this session or that is already recorded in the reference data.
5. Numeric promises: fill algvaartus, sihtvaartus, tegelik_vaartus and taitmise_protsent = (tegelik − alg) / (siht − alg) × 100 when the data supports it.

## Web budget (hard rule)

- At most 30 WebSearch calls in total. Plan them: one search should serve a whole group of records. Start with the groups that cover the most records and the most concrete, measurable promises.
- WebFetch on URLs already present in the data files or returned by your searches is not limited. Prefer primary sources (riigikogu.ee, riigiteataja.ee, fin.ee, stat.ee, ministries) and ERR.
- If WebSearch starts refusing because of a limit, stop searching, finish with WebFetch on known URLs, and say so in your final message.
- The Wayback Machine is blocked. Do not retry it.

## Output

Write /home/claude/audit/patch/<CLUSTER>.json:

```json
{"cluster": "...", "patches": [{"id": "REF-012", "staatus": "...", "tegelik_vaartus": null, "taitmise_protsent": null,
  "erakonna_roll": "...", "jarjepidevus": "...", "vastuolu_liik": null, "toendusmaterjal": "...",
  "allikate_urlid": ["..."], "pohjendus": "...", "usaldusvaarsus": "kõrge|keskmine|madal",
  "viimase_kontrolli_kuupaev": "2026-12-12"}],
 "ryhmad": [{"teema": "...", "fakt": "what happened, one or two sentences", "allikad": ["..."], "kirjed": ["id", "..."]}],
 "markused": "gaps, conflicts between sources"}
```

- Include a patch only for records you changed. Include every field you changed; allikate_urlid must be the full new list (keep the old useful URLs).
- Save the file after each group so work survives a context limit. Validate that it parses as JSON.
- Final message: under 200 words. Path, number of patches, number of records still KONTROLLIMATU split into "vague" and "not verified", searches used, main gaps.
