# FR-017 · The independent witness

**Tracing an observation to its origin eliminated duplicate votes in this simulation. Three separate operators could still read the same incorrect chart.** The conditional reader checked the interpretation rule in those cases. It also pursued a rule audit twice when the dissenter had already identified the useful field recorder. Both decisions remained on hold.

[Design](protocol.md) · [Results](summary.csv) · [Reader](reader.py) · [Private pilot](../.local/fr17/challenge.html)

## Six procedures, 16 scripted briefs

Each policy opened one check per item, 16 modeled units total, including empty searches. The common column instead forces the same witness search for everyone. Each support column includes warranted holds. The other outcomes use the chosen check.

| Reader | Initial support | Chosen support | Common support | Wrong ≥80% | Origins | Duplicate votes | Justified holds / 2 | Excess holds | Next question / 16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Raw agreement |4|6|6|8|28|24|0|0|10|
| Count credits |4|6|6|8|28|22|0|0|10|
| Trace origins |6|8|10|2|30|0|2|2|2|
| Seek contradictions |2|8|4|2|18|10|0|4|6|
| Independent corroboration |4|8|8|0|24|0|2|8|6|
| Conditional failure |6|14|10|0|24|0|2|2|14|

Conditional assessment and tracing tied on support with the same instrument. Their six-decision gap with freely selected checks depends on instrument choice. The conditional rule reads explicit tags for inference and past editions. It cannot discover an unmarked shared source. Its advantage is specific to the authored metadata, available checks and scoring convention.

The eight structures cover five accounts from one feed, direct witnesses, a faithful copy of faulty data, separate sensors with a common chart, useful and distracting dissent, an obsolete schedule and unknown ancestry. Each scripted structure appears in both directions. The same author wrote all rules and the fictional evidence. The historical FR-016 replay matched 168 decisions and archived diagnostics. New controls and scoring were locally hashed before case generation, then predictions before scoring. The 16 cases are paired demonstrations. No population inference follows.

Support requires a correct judgment with a cited sufficient bundle. Correct holds require citing both unknown-origin accounts. The procedures cite all retained matching votes or all available cards for a hold, so support measures evidence availability rather than explanation quality. Origins sum distinct named roots per incident identified among retained votes. The simplest readers only identify a root when the reporter is the origin. Duplicate votes count additional retained votes per known origin regardless of method. Hidden ancestry is excluded. Confidence uses an authored margin rule. Next-hit counts the prescribed question even when a search returns nothing or the original evidence already suffices. Witness search is the default key in ten cases, so ten hits require no case awareness. The verification cost excludes reading and reasoning time.

## Private human pilot

Open the local challenge linked above. Eight separate incidents reuse the patterns with shuffled order and shuffled menu choices. The page omits the key, reader results and labels for the experiment conditions. It embeds possible follow-up records for offline operation, so deliberate source inspection could reveal them. The reader commits a verdict, confidence, source count, citations, explanation and question before seeing the selected check. The second round permits retention or revision. No personal details are requested.

Store voluntary downloads privately. Run `python3 FR-017/grade.py PATH` from the workspace root. Review explanations manually against the local pilot key for shared methods, duplicate counting and scope. Automated support is provisional. A mobile offline browser test completed both rounds on all eight incidents and discarded its temporary responses. No human results, outreach or release.

Run `sh FR-017/replay.sh` to regenerate and compare the synthetic cases, predictions, scores and page. Run `python3 FR-017/smoke.py` with local Playwright Chromium for the interface test. Check integrity with `shasum -a 256 -c FR-017/evidence.sha256`. Private files reside in `.local/fr17`.
