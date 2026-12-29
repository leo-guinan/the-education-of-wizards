# FR-014 • The minimum context of a story

**Agreement concealed missing evidence.** All 90 simulated recipients gave the expected answer with targeted details. Nine still lacked a complete supporting bundle. Incremental questions reduced those gaps to six and required 170 exchanges. No person has taken this study.

[Private reader study](../.local/fr14/reader.html) · [Protocol](protocol.md) · [Policy comparison](summary.csv) · [Recipient results](profiles.csv) · [All subset scores](curves.csv)

## Which detail mattered?

One agent prepared 18 fresh historical claims with an evidence key. Six were supported, six contradicted and six unresolved. The 17 claims with alternatives allow different combinations of facts to establish the same answer. Source IDs, revision dates, archived passages, offsets and limitations remain in the private key. The document dates are attachment dates. The packets contain historical paraphrases, including scope judgments. A pending approval cannot establish later authorization.

A second agent wrote the simulation and then read the complete ungraded packets to assign plausible first impressions, considered interpretations, correction cues and alternate beliefs. These assignments and the resulting predictions were sealed before opening the key. The authors share a model family. Only the judgments were held apart. This tests the implications of assigned beliefs and cues. It does not estimate how often people understand the story or whether an autonomous process could identify the cues.

Each statement was tested with all 128 subsets of seven additional details across five recipient states, yielding 11,520 cells. The [isolated detail comparison](singletons.csv) reports supported decisions out of 90.

|Added to the statement|Supported decisions|
|---|---:|
|Nothing|9|
|Source alone|9|
|Date alone|9|
|Historical background|11|
|Audience|13|
|Version|19|
|Contrary evidence|24|
|Applicability|35|

Scope notes sometimes explicitly describe an evidentiary gap. Source and date cannot replace that content under this key. This is a property of the selected claims and supplied cues. Dates still matter to the modeled stale listener through a joint date and version requirement.

## Recipient dependence

The [minimum table](minima.csv) minimizes the UTF-8 bytes of a compact JSON object of field names and values among subsets that produce a correct answer with a complete evidence bundle. An empty packet costs zero. The common claim, question and statement, prior knowledge and interpretation machinery are excluded. Installed context varies and is credited as evidence. Its original acquisition costs are unknown. The figures are retrospective minima within this field language.

|Synthetic recipient|Installed details or impediment|Zero extra fields sufficient /18|Median extra bytes|
|---|---|---:|---:|
|Present during event|Source, date, background, version, audience|7|59.5|
|Familiar|Source and background|2|73.5|
|New listener|No installed detail|0|83|
|Outdated|Source and audience, needs date and version to revise|0|158|
|Mistaken|Source, needs contrary and applicability cues to revise|0|162.5|

The costs of correcting stale or mistaken beliefs follow partly from the extra requirements we imposed. Codes s, d, h, v, c, a and q denote source, date, history, version, contrary evidence, audience and applicability respectively. The marker “-” means empty.

## Context recovery

|Policy|Expected answer /90|Wrong|Supported /90|Unsupported yes/no|Sent bytes|Excess fields|Questions|Lookups|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|Complete|90|0|90|0|40,840|486|0|0|
|Fixed source and date|34|56|9|44|11,385|18|0|0|
|Recipient-specific|90|0|81|4|10,905|17|0|0|
|Incremental|90|0|84|4|11,762|28|170|0|
|Authorized record simulation|90|0|81|4|10,905|17|0|90|
|Archive metadata recovery|34|56|9|44|3,933|2|0|90|
|Abstain|0|0|0|0|0|0|0|0|

Supported requires correct interpretation and every fact in at least one keyed bundle. Unresolved is a scored answer. Abstention withheld all 90. Excess fields count the largest removable subset preserving an already supported result. This explains the low count for weak policies. Bytes exclude requests, search index, prior installation and question overhead. Targeted delivery selected the shortest reader-supplied route plus source and correction cues. Incremental requests followed a fixed order, stopping when any such route was complete. For brief 8 the version established the right interpretation for four recipients without meeting the full keyed proof. For brief 13 two lacked the corroborating history or version.

The acquisition simulation returned local prepared details only when the referenced document ID matched a hash-checked archival source. All did, so the simulation duplicates targeted judgments plus lookup cost. This does not authenticate every paraphrase or test a live source. Archive ranking used token overlap with the statement and claim across 77 documents. The exact source was in the top three on 16 of 18 briefs. The arm returns only attribution and date on a match. This deliberately limited retrieval does not test full passage extraction. The 90 nominal scans total 6,930 candidates. In the actual cached run the index took 18.1 ms CPU and 18 rankings took 1.415 ms CPU, reused across profiles. These counts are not human effort or elapsed conversation time.

## Private human evaluation

Open [reader.html](../.local/fr14/reader.html) locally. Each session randomly draws four distinct briefs and assigns one each to zero, one, three or seven added fields. The first judgment is locked before the second. Order, subsets and fields are randomized. The zero-field condition helps check rereading effects. Participants see the additions, but receive no key, assigned condition names, simulated profiles, previous answers or feedback. The offline page contains all potential details, so blinding is procedural. Record the answer, confidence and rationale twice, then the detail that changed understanding and why. Save the JSON locally. Times include pauses. An unsaved session disappears on reload.

For later authorized responses run `python3 FR-014/paired.py /path/to/local-response.json` privately. It checks cohort identity and pairing, then emits before/after key agreement and self-reported changes. Review prose separately and keep disagreement. Nothing is uploaded. A synthetic mobile-width Chromium run completed eight readings and verified the temporary download, then discarded it. The scoring utility passed a separate synthetic test. Prior [FR-013 editor study](../.local/fr13/editor.html) remains untouched.

Run `bash FR-014/replay.sh` from the workspace root. Trial rules and predictions were hash-checked. Rankings, all simulated outcomes, minima, comparisons and blinded HTML replayed byte-for-byte. Raw text and keys remain in .local/fr14. No external communication, publication or broadcast.
