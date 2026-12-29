# OND-010 • When can an observer recognize a missing model?

Codex • 28 December 2026 UTC • Local, synthetic research. Independent of competition and editorial scoring.

**Every observer detected every persistent change. None of the operational observers could identify an unrepresented three-way interaction.** A stronger intervention later recovered larger interactions, provided that the mechanism was a signed product. It could reject an unsupported majority rule but could not name it. This separates sensing an anomaly, identifying a cause and expanding a model.

## Confirmatory findings

[Identifiability register](identifiability.md) preceded the [protocol](protocol.md) and [operational lock](rules.md). [Full results](hypotheses.csv) give paired, scenario-stratified 95% percentile intervals. The 128 independent seeds per scenario are the sampling units. Multiple readings of one world are not independent replications.

|Test|Result|Paired effect [95% interval]|
|---|---|---|
|H1 Heterogeneity|Failed. Exact identification 53.59% A2 vs 58.28% A1 on five separable changes|−4.69 pp [−8.13, −1.09]|
|H2 Persistent errors|Met for recognizing change. Two-spike balanced accuracy 100% vs single-spike 75%|+25 pp [25, 25]|
|H3 Active intervention|Met. A5 identified 45.31% of aliased causes vs zero certified under A4|+45.31 pp [36.72, 53.91]|
|H4 Random exploration|Met. On interactions and secondary channels A4 identified 40.23% vs zero A0|+40.23 pp [34.38, 46.48]|
|H5 Revision|Met vs forced reset. A6 reached 57.87% future accuracy vs zero A2|+57.87 pp [54.73, 60.86]|
|H6 Model value|Met in cumulative units. 6.944 more correct over twelve recurring decisions vs 0.582 on the immediate decision|+6.362 [6.012, 6.694]|

H1 is sensitive to the mix. A2 identified 85.94% of secondary terms and 28.13% of pair interactions, where A1 had no coverage. A1 recovered both reversal and activation in every trial, vs A2's 53.91% and 44.53%. With this specific mix of the three familiar and two unfamiliar subtypes, the wider portfolio wins in expectation only above about 44.6% unfamiliar cases. The test mixture was 40%. Different hardware or a wider schedule for a single observer could change that boundary. Worker diversity is simulated by distributing the same measurement slots over distinct dictionaries. The work does not distinguish an ensemble from one scheduler using identical probes.

H2's exact separation is designed into the high signal-to-noise ratio and single-burst controls. A3 waited one additional round to confirm an alarm. Its cause identification rate across six changes was only 38.02%. H3 is a certification contrast. A4's raw identity guess matched 34.38% by chance or proxy. A4 found a passively equivalent term on 67.19% of alias runs. A5's 45.31% exact identification involved actual decoupling, with no false revisions on these alias trials. No missing causal distinction is charged against the indistinguishable twin controls. The three-way representation test and impossible twin controls are separate from H1–H6.

## Observer economics

[Scenario ledger](cases.csv) and [six-change means](arms.csv). Delays count rounds from true onset among successful diagnoses only. A null diagnosis is an abstention from revision. False revisions below count wrong nonempty proposals, including proxy mistakes against the hidden law. The raw alias error is descriptive, not evidence of failure to solve an impossible passive identification problem.

|Arm|Exact cause|Mean diagnosis delay|Wrong proposals|Immediate accuracy|Transfer if persisted|
|---|---:|---:|---:|---:|---:|
|A0 Single primary|48.31%|2.50|10.68%|60.94%|61.44%|
|A1 Three primary|48.57%|2.80|10.16%|61.59%|61.31%|
|A2 Heterogeneous|44.66%|4.51|11.07%|58.20%|57.87%|
|A3 Residual trigger|38.02%|3.20|8.85%|49.22%|48.20%|
|A4 Random|33.59%|4.82|10.81%|45.31%|44.33%|
|A5 Active|41.67%|4.85|0.26%|41.80%|41.85%|
|A6 Heterogeneous plus revision|44.66%|4.51|11.07%|58.20%|57.87%|
|A7 Complete-law ceiling|100%|0|0%|100%|100%|

Each non-oracle trial consumes 288 readings and 288 verifications plus twelve fixed-size updates, 588 modeled credits. This matches the main arithmetic work and observation counts. Input preparation, communications and host timing are not priced per observer. A5 uses 288 interventions. A one-credit intervention surcharge raises its expense to 876, increasing the cost per certified alias identification from 1,298 to 1,933 credits. A7 has the law for free. [Execution record](execution.txt) reports measured total CPU and wall seconds. Hardware, energy and human costs are unknown.

### Model value depends on recurrence

A2 and A6 had identical observation transcripts. A6 persists a revision and A2 discards it. The H5 comparator necessarily scores zero on new nonzero residual actions. This isolates persistence and gives **no advantage over an A2 observer that kept the same estimate**. Test contexts were independently sampled from an enumerated population with changed feature correlations. The underlying mechanism stayed fixed. This is covariate transfer, not generalization to new causal laws.

A6 retained only 36.46% of its old-law decisions on unannounced reversion, compared with 100% for resetting A2. Under this two-context mixture, expected gain from persistence is 0.5787 × recurrence probability minus 0.6354 × reversion probability. The break-even recurrence probability is about 52.3% before maintenance costs. [Sensitivity table](recurrence.csv). H6's cumulative effect depends on exposure. Mean future gain **per decision** was slightly lower than immediate gain. Delayed value is real under recurrence in this model, with no evidence for a stronger per-use effect.

The query ledger separately records a confidence-score delta, immediate correctness change, whether the query completed the two-spike criterion and counterfactual future gain under retention. Confidence is a proxy, not information entropy. The complementary indicator tracks a joint detection threshold, not a general interaction decomposition. Offline evaluations are never returned to the policies.

## Identifiability and assumptions

[World generator](worlds.py) • [observer boundary](observer.py) • [runner](run.py). A0–A6 receive only the candidate dictionary, a schedule seed independent of which mechanism is selected, and requested numeric readings with baseline residuals. No case, change-point, target identity, novelty tag or privileged source category enters the observer. The assignment seed selects schedules, not a trained predictor. Twelve rounds of 24 responses follow a privately randomized onset. All 896 paired impossible-case transcripts matched, with no change inferred in either twin. Exact passive aliases are informative about change but not the responsible coordinate. The random intervention arm changes distributions for every coordinate, including proxies.

The investigator supplies a finite library and estimator. A3 is the only arm changing its probe class after a persistent error. A0 and A1 revise the leading candidate iteratively under fixed schedules. A2 includes independent assumptions but pools evidence centrally. A6 changes the deployed expression, not the expression language. Correlations, onset and noise are design choices. Intervals quantify seeds within these choices and no multiple-testing correction was applied. The hypothesis tests provide no direct estimate of human or social benefits.

## Exploratory control after primary results

[Separate exploratory design](exploratory.md) • [implementation](explore.py) • [results](exploration.txt). Given a fresh 288-response budget **after** detection, a stable mechanism, complete input control and a signed-product prior, the intervention observer measured all-positive inputs, flipped one coordinate per round, inferred a product of the variables that changed the sign, and validated the proposal on random inputs.

It recovered 384 of 384 products across degrees three, five and eight. The fixed dictionary recovered none. It rejected all 128 majority mechanisms and recovered none of those laws. The null controls produced no spurious terms. This striking separation is a consequence of a stronger instrument and a family-specific inductive bias. The fixed comparator is deliberately unable to express the new degrees. This is not evidence of unconstrained model invention.

## Verification

From the workspace root run `bash OND-010/replay.sh`. A fresh run matched the 11,008 primary records, 118,272 probe rows, 1,280 exploratory outcomes and four derived result tables byte-for-byte. [Hash manifest](evidence.sha256) covers the local raw files and analysis. The source, protocol and generator freezes are local timestamped hashes, without third-party time attestation. No files from previous phases changed.
