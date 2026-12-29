# VQC-013 • Inheriting architecture

28 December 2026 UTC. [Research budget](protocol.md) · [Reconstruction lock](transfer.md) · [Recorded jobs](times.jsonl)

Retain the verified [fusion](../VQC-012/receipts/center.full.json) and [chemistry](../VQC-012/receipts/refit.full.json) holders at 389,878.331 and 2,954,024,816.686. With the prior reference costs and neutral third ratio, their geometric projection is 1.822239. Historical receipts and manifests were checked. No new candidate qualified for full simulation. No submission or third-task work.

## What can transfer

|Frontier|Fusion|Chemistry|
|---|---|---|
|Within the implementation|Even free rotations leave 145 × 2,457 = 356,265 at fixed arithmetic|Further column rotation can lower normalization but leaves 71,910 lookup gates|
|Change representation|Remove materialized output or change argument encoding|Fit orbital vectors together with coefficients and offsets|
|Independent architecture research|Develop phase synthesis that bypasses the current Horner pipeline|Replace the one-row-per-vector access scheme under the same verifier|
|Inherited knowledge|[María Pérez Schmit's polynomial](https://github.com/MaricelPS/verifiable-quantum-compilation/tree/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639) plus local bounded shifts and centering|Organizer samples, local LEAF and compressed factors, external rank comparisons as clues|

These are search directions, without necessity or attainability claims. [MIT notice](LICENSE) and [pinned file hashes](../VQC-010/plan.freeze) remain attached to the public source. See [the earlier external audit](../VQC-010/README.md) for the separate author-reported chemistry result. No new public performance claims.

## Reconstruction

[All 156 cells](transfer.csv) · [Fresh means](means.csv) · [Explicit failure transfer](negative.csv)

Recover the fusion intercept correction for 256 segments with nine options each, maximizing minimum absolute tolerance slack. Recover chemistry's first rotation update across 65 × 18 pairs, minimizing the sum of squared augmented column one-norms. Eleven actions include no change. Historical inputs were development data. Each of twelve fresh fusion subsets has 180,000 inputs. Chemistry redraws the pairing twelve times. Novelty concerns membership or pairing only. The inputs and program families are familiar.

|Arm|Fusion gain retained|Chemistry gain retained|Fusion search ms|Chemistry search ms|
|---|---:|---:|---:|---:|
|A0 requirements|44.15%|≈100%|4.34|62.16|
|A1 historical target|32.24%|84.17%|1.76|41.39|
|A2 failure-inspired reorder|38.23%|≈100%|4.35|62.67|
|A3 description of separability|100%|100%|.249|1.459|
|A4 prepared group payoff matrix|100%|100%|.004|.017|
|A5 historical source kernel|100%|100%|6.226|3.596|

Gain retained is improvement from zero action divided by the best available improvement. All fresh solutions were feasible relative to the kernel checks. Feasibility means positive sampled phase margin or no increase in pair cost. It cannot certify a submission. Some chemistry actions differed at negligible objective cost. Scalar greedy updates can stall when several segments limit the minimum. In chemistry even scalar search worked because each improving pair changes the sum. A historical stopping target reduced work and sometimes left useful gains unclaimed.

The primary A2 only encoded a change of search order. A separate diagnostic transmitted a mask of every action worse than zero on the historical problem. On the fresh fusion subsets it retained the same 38.23% with 398 versus 2,048 calls. With changed chemistry pairings the same slot no longer named the same pair. Reusing the mask cut calls from 11,700 to 1,176 and retained only **24.89%** of attainable gain. Failed actions need context identifiers. This check was exploratory.

The same author knew all historical implementations and programmed the six uses of information. A0 already receives an action space and oracle. A1 receives the historical optimum. A3 uses a group oracle. A4 gets its entire matrix and a reduction rule. A5 re-executes numerical sections of the original source, with fresh inputs injected. This is conditional reconstruction of kernels, without evidence of autonomous implementation from prose. There were zero mid-trial interventions, and author time is unknown. All arms share harness setup. Constructing the oracle matrix cost 6.42 ms for fusion and 1.64 ms for chemistry on average. A5 recomputes its own search. The timing columns distinguish process CPU, search wall time and checking. Checks against the common matrix averaged .004–.008 ms for fusion and .008–1.65 ms for chemistry. A5 chemistry additionally checks Gram preservation. These costs do not include official submission verification.

## Coordinated chemistry screen

[Six attempts](screens.jsonl) · [Fit implementation](refit.py)

The screen removed one basis per rank, leaving 3,911 rows. It selected the smallest coefficient mass or the smallest estimated lost projection. Least squares redistributed deleted coefficients over retained orbital projectors. Joint fitting additionally used up to 180 LSMR iterations to restore the one-body contraction through the native offset. The encoded orbital angles stayed fixed. This bounds the scope of the negative result.

|Selection and fit|Error 1|Error 2|Effective normalization|
|---|---:|---:|---:|
|Mass deletion|.27533|.07703|64.12|
|Mass projection|.27338|.07226|60.25|
|Mass joint|.17325|.07226|284.38|
|Residual deletion|.27474|.07700|64.08|
|Residual projection|.26996|.07222|60.21|
|Residual joint|.17320|.07222|284.51|

Both errors must be at most .020 even before enforcing incumbent margins. Every score is inadmissible. The better contraction fit carried a large normalization penalty. At batch nine, projected lookup 70,740 plus 10,286 outside gates at 742 wires gives a best unconstrained product near 3.62 billion, already worse than the holder. Batch eight was also screened. Neither conditional product is an official score. Stop here under the budget. Next meaningful test would co-optimize encoded vectors and impose normalization during fitting.

Run `bash VQC-013/replay.sh new13` from the workspace root with a fresh name and pinned historical dependencies. The replay matched scores, action agreement, screens and all six numerical archives. Raw local artifacts are in .local/vqc13. Timing is excluded from equality checks.
