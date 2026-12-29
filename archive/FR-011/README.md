# FR-011 • The right to abstain

**Both readers made two unsupported calls in their three strongest Ready decisions.** The independent checker cut total strict false readiness from 13 to 2 by declaring far fewer briefs ready. The equal-output [sensitivity check](sensitivity.py) is exploratory. These results provide no basis for automatic editorial clearance.

## Why the original eleven failed

[Eleven diagnoses](pilot.csv) retain the original strict verdicts. A separate agent inspected the old passages with their key visible. Six selections missed the requested material entirely, including a pair of generic headers on brief 1. Two omitted essential companion passages on 7 and 14. Brief 5 lost the final unit at a window boundary. Brief 3 supported a specific rewrite but left the two-take rule ambiguous. Briefs 6 and 16 conveyed sufficient meaning through a differently formatted quantity or paraphrase. In 16 the selected roadmap passage conveyed the goal even though another retrieved file stopped at its contents list. No archive-wide absence is established for these eleven. In particular an export does not prove release. The separate three unanswerable controls remain unanswerable under the old rubric.

## Fresh evaluation

A separate agent authored 32 new briefs and a hidden key with eight briefs per state. The 42 supplied obligations comprise 18 supported, six contested and 18 unknown claims. Three allow alternative matches. Claim specificity and the decomposition itself are supplied knowledge. Eight pairs share a topic while differing in claim plausibility or outstanding questions. No assumption of representative editorial prevalence or independent draws. The same agent family developed the readers and key in separate contexts. No human panel participated.

The [reader](reader.py) and [protocol](protocol.md) were frozen before cohort completion. Scoring rules in run.py were sealed after key creation but before reading the cohort. The selector used 77 hash-checked historical documents. Each reader received the same 252 passages, 202,625 UTF-8 bytes, one review pass per claim. The independent checker ran in a separate process with shuffled passages, no self verdicts and distinct number, risk, sentence and polarity rules. Both algorithms share an author and lexical assumptions. Independence here is procedural. A warning match is only a possible challenge. Neither rule proves entailment or reliably establishes source independence.

|Measure|Self|Independent checker|
|---|---:|---:|
|Supported among accepted claims|15/25|7/8|
|Supported with full keyed passages among accepted|10/25|5/8|
|Complete positive evidence available|11/18|11/18|
|Opposing or open-issue passages retrieved|10/14|10/14|
|Correct four-state decisions|15/32|17/32|
|Ready|15|3|
|Wrong reference state among Ready|10/15|1/3|
|Wrong state or missing proof among Ready|13/15|2/3|
|Ready or Qualified|23/32|7/32|
|Investigate or Unsupported|9/32|25/32|
|Reader CPU milliseconds|15.43|37.48|

Shared indexing and retrieval used 134.03 and 134.28 CPU ms. Evidence budgets were matched. Host CPU was measured separately. This excludes prompt construction, human work, file I/O outside the readers and panel time. The checker lost one strictly valid Ready call while avoiding eleven strict false calls. At these operating points it pays off on Ready decisions alone if avoiding eleven errors outweighs one missed clearance and the added review cost. It also made four fewer Qualified calls. Under a matched three-Ready cap, ranking self approvals by lowest claim score yielded the same strict error count as the checker. Neither superiority nor equivalence at other coverage levels follows.

Brief 25 illustrates the problem. The record asked for confirmation and the checker treated the proposed change as accepted. Brief 19 was answerable but the necessary supersession anchor did not surface. Exact anchors can undercount valid paraphrases, as the old pilot shows. [Outcomes](outcomes.csv) preserve both error definitions.

## Private desk

Open the [local packet index](../.local/fr11/desk/index.md) for the 32 post-key review packets. Ready permits every supported obligation within scope, Qualified permits only narrower listed support, Investigate asks for a specific missing confirmation, and Unsupported withholds the claim in this archive. Keep interpretation separate from reported events. Check contrary passages for universals. Source creation dates do not establish event dates. Missing authors and revisions remain unknown. The Markdown edition separates interpretive claims from historical facts. Raw scoring JSON groups every keyed positive together, including interpretive readings. Use the desk edition for editorial work.

The desk includes adjudicator passages that the algorithms missed. It is a private assisted prototype, excluded from blind metrics. Human validation should randomize masked packets across editors with equal reading time, record alternative citations and independent readiness before reconciliation, then evaluate creative quality separately. Preserve disagreement. Producer approval is still required. No scripts, publication or broadcast.

Run `bash FR-011/replay.sh` locally. It checks seals and reproduces the blind predictions, outcomes, raw records and desk packets byte for byte. Runtime is expected to vary. Run `python3 FR-011/sensitivity.py` for the separate coverage control.
