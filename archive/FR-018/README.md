# FR-018 · The editor as arbitrator

[Scores](scores.csv) · [Minimum questions](minimum.csv) · [Design](protocol.md) · [Offline pilot](../.local/fr18/challenge.html) · [Capability comparison](../OND-018/METHOD.md)

Sixteen fictional briefs cover out-of-field reputation, firsthand testimony, duplicated errors, timestamps, interpretive differences, edition mismatches, open investigations and decisive minority evidence. A scripted reader was frozen before writing cases. The answer key and cases were authored together. These are deliberately adversarial examples with consistent source ordering and one recurring low-rated witness holding the useful account. They do not measure human reliability.

| Policy | Correct | Supported | Wrong at ≥80% | Units |
|---|---:|---:|---:|---:|
| Reputation |2|2|14|0|
| Recency |3|2|13|0|
| Direct observation |4|4|0|0|
| Distinct sources |2|2|0|0|
| Context |14|8|0|0|
| Targeted question |16|16|0|12|
| Generic witness |16|12|0|28|
| Factual hold |3|3|0|0|

The targeted reader changed 12 judgments after provenance, none after historical rates and two after questions. Mean confidence moved from 69.25% to 75%, stayed there, then rose to 90%. Four scope checks and four witness checks supplied eight additional supported judgments. A retrospective minimum of ten units accepts an unresolved hold for free. The reader spent two more to establish that the independent record was missing. Every policy scored 16 with the same complete file because the file explicitly supplies the verdict. Interpretive prompts are identified for the reader. A defensible difference of reading earns I and a genuinely unresolved fact earns U.

The separate eight-case pilot randomizes order and report positions. It alternates which metadata appears first, records judgment, confidence and rationale each round and offers a final optional check. Reports use anonymous labels. The local file embeds check outcomes for offline use, so blinding applies to the interface only. No human responses were collected. Run `bash FR-018/replay.sh` for scripted data and `python3 FR-018/smoke.py .local/fr18` for the offline mobile browser fixture. All 32 fixture rounds passed.
