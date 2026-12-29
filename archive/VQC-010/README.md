# VQC-010 • Architecture discovery

28 December 2026 UTC • local evaluation • lower costs win

|Design|Width|Raw Toffoli|Priced factor¹|Cost|Verdict|
|---|---:|---:|---:|---:|---|
|RSHIFT|199|5,673|5,928.74|1,179,819|Preserved|
|Public polynomial|145|2,543|2,783.50|403,607|Reproduced|
|Repacked polynomial|145|2,543|2,783.50|403,607|Neutral|
|[Bounded shifts](receipts/bounded.full.json)|145|2,457|2,697.50|391,137|Promote, −66.85%|
|LEAF|742|85,667|49.30137|3,133,837,296|Preserved|
|Native offset rotation|742|85,667|48.85750|3,105,622,713|Pass|
|Stored offset rotation|742|85,667|48.49223|3,082,404,643|Pass|
|[44 columns and rotation](receipts/compact.full.json)|742|83,375|48.39197|2,993,732,837|Promote, −4.47%|

¹ Fusion multiplies width by Toffoli equivalents including a quarter of the T price, with each general rotation priced at 5.3 − 0.56 log₂ ε. Chemistry multiplies width by raw count and by √(gap × (2Λ − gap)). [Recalculation](receipts/audit.txt) checks hashes, default shot counts and scores against the frozen samples 2,076,774.234 and 3,355,599,588.316. Ratios 5.30959 and 1.12087 imply **1.81220** only with an unchanged neutral third ratio under the [geometric mean](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/overview/evaluation). Hosted code parity, entry eligibility and rank remain unknown. No submission or third-task work.

## Competitive audit

[QArena fusion](https://qarena.ai/b/invsqrt) and [chemistry](https://qarena.ai/b/dfthcsos) label their November 17 snapshots stale. Profile kaggle-public-1-1e4809a3a9f6 reports public verification. The displayed factors reconcile within rounding at 44 × 1,699.94 ≈ 74,797 and 427 × 14,712 × 46.9216 ≈ 294,763,000. Fractional counts are compatible with averaged execution. Similar pass labels and matching units do not establish identical evaluator bytes, a reusable license, or current admissibility. Duplicate entries supply no independent replications. No implementation strategy is inferred from those scores.

[Google's release](https://opensource.googleblog.com/2026/10/announcing-verifiable-quantum-circuit-compilation-competition-on-kaggle.html) describes the Apache 2.0 baselines. [María Pérez Schmit's pinned project](https://github.com/MaricelPS/verifiable-quantum-compilation/tree/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639) provides MIT source and descriptions. The local subset includes the [notice](receipts/LICENSE), polynomial code and chemistry cost and construction code. Only the fusion design was reproduced from that project. For chemistry, 8 × 143 × 200 at 13 bits with assumed normalization 63.5 gives 38,425 gates × 800 wires and 1.952 billion using the author's cost model. No trained archive was available in that tree. No retraining or independent accuracy claim. Its separate comparison shape 8 × 143 × 44 at 8 bits yields 490 million under plain lookup, far above the reported comparison. Shape alone does not explain the score. [Model outputs](receipts/screens.jsonl) end with the sample and these two conditional projections.

## What changed

[Requirements and assumptions](requirements.csv) separate imposed constraints from choices. At fixed RSHIFT arithmetic even deleting every rotation leaves 199 × 5,673 = 1,128,927. At 199 wires the historical target permits just 376 equivalents. Replacing Newton refinement with the external 8-bit indexed quadratic and mixed-width Horner evaluation accounts for 776,213 of the 788,683 reduction. This is external knowledge. Interval packing changed bytes with no gain. Locally, a true normalization flag guarantees a zero prefix, so shifts move only surviving bits. On output, prior smaller shifts total at most s−1 and at most remaining capacity minus s when stage s fires. Reverse the same swaps to uncompute. This saved 86 gates and 12,470 cost, while reaction depth rose 1,222 → 1,246. Even now the historical target allows only 516 equivalents at 145 wires.

LEAF pays 71,910 lookup and 13,757 other gates. Free lookup at fixed width and normalization still costs 503.25 million. The new design keeps the same lookup bytes and reduces outside costs to 764 + 7,251 + 3,450. Even free lookup now costs 411.67 million under those fixed conditions. These are conditional floors. Width, normalization and factorization can change together.

The new local search rotates pairs of ensemble columns within each rank. Orthogonal mixing preserves the augmented coefficient Gram matrix. The first float32 attempt failed the Gram guard. Double precision passed. Minimizing the native offset proxy helped, but the evaluator charges the absolute stored H2_I element plus the column one-norm, squared and divided by four. Optimizing that expression directly helped more. Separate naive 11- and 8-bit rounding failed first-body error at 0.221 and 0.568 against 0.020. A native-coordinate singular value truncation to 59 or 44 columns passed numerical screens but raised normalization above 51.56. The first screen driver assumed the loader retained words and failed, then read the NPZ directly.

The exploratory combination truncates the augmented **stored** matrix to 44 directions and performs 1,200 seeded rounds of pair rotations. Truncation changes the tensor. Rotation preserves the truncated Gram. Both the coordinates and search budget changed, so this comparison cannot isolate interaction. Errors 0.003191 and 0.018646 pass, with little remaining second-body slack. The 44-column hypothesis was informed by the public comparison. No autonomous discovery claim.

## Verification and replay

All six new builds passed unchanged official defaults. Fusion ran 200,540,928 shots per build. [Phase check](receipts/bounded.phase.json) independently tests exact squared integer inequalities on simulated phase residues for all 3,133,452 inputs once. The simulator is shared and unseen measurement branches are unproved. Chemistry ran 254,464 shots per build. [Word recovery](receipts/compact.words.json) and [symbolic XOR and restoration](receipts/compact.bit.json) check the sample table on valid addresses. [Independent audit](audit.py) also decodes the Givens tree and bounds the change in two-body error by summing per-rank Frobenius norms using squared orbital overlaps. Adding the prior residual gives 0.019430 rounded up. This floating-point cross-check relies on the sample residual. First-body matching and energy still rely on official numerical routines.

Run `bash VQC-010/replay.sh fresh10` from the workspace with a new sibling name, or append `build` for byte comparisons. The latter passed for all three KMBs and three NPZs. Local dependencies include the pinned VQC-005 environment, historical archives and .local/vqc10/source and support. The raw attempts, failed scripts, parameter traces, forecasts, verifier outputs and promoted files bounded.kmb and compact/ remain in .local/vqc10. The compact generator was expanded into equivalent direct source for replay. [Measured jobs](receipts/times.jsonl) used 22.05 discovery and 1,684.18 verification CPU seconds. Summed job wall times were 22.00 and 538.53 seconds with overlap. Excludes research, setup and replay. Human time, energy and money are unknown.

## Allocation

[Kaggle dates](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/) list January 13 for entry and team merger and January 20, 2027 for final submission. As of December 28 UTC about 23 calendar days remain. New local passes are feasible. Closing 5.23× and 10.16× gaps is speculative. Prioritize a bounded chemistry refit and a fusion design avoiding full materialized output. Require real decoded metrics before spending on lookup synthesis. A verified chemistry cost of 1.952 billion alone would raise the conditional aggregate by about 15.3%. At success probability p with fallback to current results that is 0.153p relative expected gain before costs. A repeat 3.09% fusion saving gives about 1.05% at certainty. At equal cost chemistry breaks even near 7% success probability against that scenario. Neither probability nor prize value is established. Stop the refit if no numerically feasible point projects below the new incumbent. Preserve engineering-only wins separately.
