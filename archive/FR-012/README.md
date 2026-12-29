# FR-012 • The right to ask

**More searching found no additional keyed evidence.** Across 42 claims, six excerpts per claim covered 14 of 18 supporting bundles and 10 of 14 contrary anchors. Adding 207 excerpts with targeted search terms changed neither count. The two calibrated readers answered differently on the same evidence, with different consequences depending on the price of an unsupported claim. No reader is cleared to publish.

## What changed at matched coverage

![Retrospective risk curves](risk.svg)

The [exploratory reconstruction](retrospective.csv) preserves FR-011's original decisions and orders Ready briefs first, then orders each group by its weakest claim score. At equal scores the smaller ID comes first. A threshold on the pair of native acceptance and confidence reaches rows marked boundary. Other counts force a tie break. Releasing declined briefs at the end of the ranking is counterfactual. At zero coverage risk is undefined.

Across the 32 positive counts the checker had more fully supported calls at 6–10, self at 19, with 26 ties. **All seven shared positive threshold boundaries tied on strict support.** At three calls the checker chose two Ready reference states to self's one, but each had only one complete proof. No alternative-only bundle changed the Ready counts. The table separates primary passages, accepted alternatives and state correctness. Literal anchors can miss valid paraphrases. These historical data informed calibration and are excluded from fresh scores.

## Fresh judgments

[Protocol](protocol.md) · [All outcomes](outcomes.csv) · [Matched coverage](fresh_curve.csv) · [Utility results](summary.csv)

A separate agent froze its sentence and event criteria before authoring 32 fresh briefs and a hidden key, eight per state. I froze the comparison before running the new prompts. The judge author knew its own rules while creating the cohort. This is a method-blind execution with a partially shared test design. Both agents share a model family. Briefs are fresh, the archive and some topics are familiar, and six investigation briefs repeat a later-approval pattern. No external human judgment was obtained.

All readers saw the same 252 excerpts. The clone exactly reproduced self. The checker reuses FR-011's second procedure from the same author. The separate agent supplied independent criteria. Even and odd retain the self overlap score and universal veto but learn acceptance thresholds .65 and 1.00 respectively on disjoint FR-011 histories. Their disagreement measures calibration sensitivity to examples and class mix. It cannot isolate autonomous acquisition of new criteria.

|Reader|Valid / Ready|False Ready|Missed Ready|Correct / Qualified calls|Review requests (avoidable)|Correct states /32|
|---|---:|---:|---:|---:|---:|---:|
|Self and clone each|7/20|13|1|3/3|1 (0)|14|
|Checker|3/3|0|5|3/6|4 (0)|17|
|Separate criteria|1/1|0|7|0/0|10 (1)|7|
|Odd history|2/2|0|6|3/6|1 (0)|17|
|Even history|7/14|7|1|3/3|1 (0)|18|

At three forced calls both checker and separate criteria recovered three valid briefs versus self's two. At eight calls self recovered six, checker five and separate criteria four. The natural Ready counts differ. With equal false and missed release costs, even history had the highest average utility at .0125. With false release priced fivefold the checker led at −.0281. With misses priced fivefold even history led at −.1125. These utilities include correct narrowing, review and retrieval charges. They describe policy choices within this artificial population. They are not publication recommendations.

The follow-up arm added authority, revision or exception terms to each claim before repeating retrieval. It could only search the same archive. Complete support, accepted complete claims and valid Ready counts did not improve for any reader. The strategy cost .03234 utility per brief on average in additional reading alone. It was tested on every claim so it could be compared directly, even where no follow-up was needed. **The value of receiving an answer to a precise question remains unknown.** No questions left the desk.

Per fresh brief the base pipeline took one retrieval round and the expanded pipeline two. Original run CPU totaled 140 ms base retrieval plus 146 ms extra retrieval, excluding indexing. Reading the base passages took 15 ms for self, 33 ms for checker and 30 ms for separate criteria. Timings are process CPU for the cohort. Threshold variants reuse self scores. Human effort, waiting and monetary costs remain unknown. Review counts are proposed confirmations or escalations under the frozen proxy. No interpretation matched the explicit human-editor branch. The contradiction action flags possible counterevidence and can overfire on warning words.

## Private interface

[Review desk](../.local/fr12/desk.html) · [Masked packets](../.local/fr12/masked.html)

The desk is a post-key prototype. It preserves original wording, evidence anchors and provenance, contrary context, gaps, authority status, proposed actions and narrower alternatives. Specific questions and fallback wording come from the adjudicator. The model's template search aid is separate and exploratory. Neither has independent effectiveness evidence. Approval of a claim in this simulation never approves production. Pending requests are unresolved. Creation, export, approval, publication and broadcast remain separate obligations.

For a human study use the masked edition only. It shuffles briefs and passages, removes policy names and keys, and retains source metadata for evaluation. Assign matched review time, obtain separate judgments and citations, record corrections and preserve disagreements before opening the key. Notes in the local HTML are temporary. No network calls, automatic saving or distribution.

Run `bash FR-012/replay.sh` at the workspace root. It verifies source and prediction seals and compares the decisions, tables, chart and both interfaces byte for byte. CPU timings vary. All raw evidence remains local.
