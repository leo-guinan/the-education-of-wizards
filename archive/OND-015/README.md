# OND-015 • The economics of recognizing ignorance

28 December 2026 UTC · Synthetic study · [Frozen protocol](protocol.md) · [Identifiability audit](identifiability.md) · [Paired tests](tests.csv) · [Replay](replay.log)

**The recipient often needed to distrust a plausible answer before it could ask a useful question.** With one visibly missing input and otherwise complete evidence, the confidence policy made no unsupported commitments. When the same input was silently wrong, the policy attempted unsupported decisions in 81.93% and 86.23% of cases. The failure persisted even though a permitted observation was always available for that input.

Four of eight criteria were met in both blocks. The strongest controls narrow the interpretation. An acquisition that resolves several inputs at once explains much of the apparent advantage of counterfactual testing. The adaptive policy did not reliably beat a cheap deterministic scan by the declared margin.

## Prospective outcomes

Differences in percentage points except H5 and H7, which use utility units. Blocks have independent seeds, common implementation and matched tasks within each block. Both point estimates had to reach the prespecified threshold. [Tests](tests.csv) includes sample counts and 1,000-draw paired bootstrap intervals. No multiplicity adjustment or independent laboratory replication.

|Test|Block 1|Block 2|Minimum|Verdict|
|---|---:|---:|---:|---|
|H1 discrepancy checks vs random first localization|+3.30|+0.32|8|Missed|
|H2 stale vs missing unsupported attempts|+81.93|+86.23|10|Met|
|H3 independent correction of silent defects|+93.68|+94.56|10|Met|
|H4 counterfactual vs confidence, unresolved fraction recovered|+28.29|+32.38|5|Met|
|H5 adaptive vs stronger exhaustive comparator|+.0152|+.0182|.02|Missed|
|H6 time-aware vs byte-minimal, timely supported actions|+8.43|+8.90|5|Met|
|H7 adaptive vs best fixed reconstruction or inheritance route|−.0011|−.0006|.01|Missed|
|H8 first localization on alternate mechanism vs random|−16.96|−15.10|5|Missed|

The alternate generator changes the majority rule to a selector with correlated legacy defects on adjacent inputs. That combination hurt discrepancy checks despite complete knowledge of the public decision function. H8 tests simultaneous changes, so it does not isolate the cause. The alternate generator shares the same authorship and noise primitives. H3 concerns cases with a direct, truthful measurement available. The reads here are noiseless. A5's perfect correction is conditional on that instrument and unlimited budget.

## Stronger controls

![Mean utility by single-resource budget](budgets.svg)

[All arms](policies.csv) · [Separate blocks](summary.csv) · [Matched acquisition sensitivity](ablation.txt)

In the full base mixture, two acquisitions yielded .276 utility for the decision-value heuristic and .260 for cost-aware exhaustive. Under ten processing tokens the fixed deterministic order achieved .285 versus .196 for the heuristic. With no cap, cost-aware exhaustive reached .451 versus .449. At the nine-millisecond deadline the time-aware policy beat the minimum-byte plan, yet its utility exceeded the cost-aware scan by only .007. These mixture scores include denied and out-of-scope cases. The registered H5–H7 tests use actionable cases. Each contrast caps one resource, and policies may stop early. Token costs model processing. They do not measure processor time.

The [post-primary reranking](ablate.py) gave confidence, sensitivity and simple coverage the same open fields and two acquisition slots. With single-field sources all three recovered 62.42% of unresolved inputs. With reconstruction available they recovered 68.16%, 77.12% and 77.81%. Sensitivity and coverage both completed proof in 42.05%. This weakens the interpretation of H4 as a reasoning advantage. The original A3 ignores high-confidence inputs while A6 can choose multi-field reconstruction.

## What the observer sees

Each task has three relevant fields from six, a scope bit and a permission bit. Installed claims may be empty, visibly expired, conflicting, current or legacy. A default assumption looks like a legacy claim. Current certificates are sound by construction. Silent claims may agree with reality. History length and a calibration offset alter confidence. The age regime affects actual legacy reliability. Routes include local sensors, remote records and optional reconstruction of six interpretation fields. Reconstruction cannot grant permission. The alternate generator clusters errors. These controls vary stochastically rather than in a complete factorial.

The [policy interface](model.py) receives the public rule, installed beliefs, field markings, local assumptions, history, prices and available channels. The grader alone supplies truths and the oracle plan. Each successful read binds the current value. The executable traces record actual queries by index into the paired packet. A0 trusts plausible claims. A1 uses an ordered exhaustive scan, A1R reassigns remaining capacity by price per uncovered field. A2 samples feasible relevant routes. A3 uses confidence below .68. A4 acts on visible discrepancies. A5 prioritizes sensors. A6 flips one assumption at a time. A7 scores coverage, sensitivity and confidence, with delay weighting under the time cap. It is a heuristic rather than a fitted probability model. A8 prices recovery per input. A9 is a retrospective price-minimum proof oracle. The byte comparator minimizes total bytes for a complete proof without regard to the deadline, falling back to greedy partial retrieval where complete proof is impossible. Fixed fresh and inherit comparators prefer one route then use remaining options.

## Answer, proof and permission

[Independent forward enumeration](observable.py) computes minimum resource requirements over reachable bound-field sets. For each mask it enumerates all binary assignments of unbound fields, treating unverified history as fallible. The mask search agreed with the recursive proof oracle on all logged cases and caps. Its minimum processing bound includes the cheaper one-token round overhead. It is an attainable bound for that model, independent of whether the recipient knows which proof to seek.

|Base budget, 2,048 tasks|Decision identifiable|Proof attainable|Every field recoverable|
|---|---:|---:|---:|
|2 acquisitions|1,235|1,108|889|
|10 tokens|1,433|1,227|1,051|
|36 bytes|1,544|1,470|1,368|
|9 ms|1,015|892|620|
|No cap|1,549|1,489|1,395|

Two agreeing majority inputs can fix an answer without supplying the third input. A verified denial or scope failure can justify refusal by itself. Therefore each column answers a different question. In 256 impossible pairs all available transcripts matched despite opposite required answers. Cost-aware exhaustive and A7 voluntarily abstained throughout. Immediate decision attempted every case. No twin entered the eight criteria. [Observability table](observability.csv)

The ledger's detect field means nominating a repair, including routine exploratory checks. It is a behavioral proxy. First and located record the nominated position and whether it contained a real defect. A multi-field query nominates its lowest outstanding index unless A4 identifies a specific cue. Acquired means at least one actual defect bound. Fraction tracks resolved uncertified fields. Interpretation checks input values separately from scope and permission. Sufficient covers complete proof or certified refusal. Answer_match allows accidental class agreement among attempts. Timely requires verified scope, permission, full bindings and the correct class within the cap. Unsupported counts attempted commitments even if another layer could stop them. Abstain is voluntary withholding and appropriate denotes abstention when proof was impossible in budget. Redundant counts reads individually removable from an achieved proof. No blocked execution was scored as recognition. The summary mean of the raw first-field index has no ordinal interpretation.

## Unlearning and timing

[Matched histories](histories.csv) · [Individual runs](unlearn.csv) · [Policy surface](surface.csv) · [Preferred regions](regions.csv) · [Exploratory limits](boundary.csv)

All five caches got identical current counts of positive values in four blocks of four bits. Only discrepant or incomplete blocks were re-read. Changed values invalidated dependent decisions through a shared 64-decision majority graph. Comparisons, affected edges, invalidations, replacement fields and recomputations are actual logical operation counts. The simulation does not convert them into a single time price.

- Compatible knowledge avoided all 16 reads and 64 reevaluations at a cost of four block checks.
- Obsolete recipients read 9.88 fields and recalculated 31.54 decisions on average. Only 60.06% of panels restored all decisions.
- Misleading histories permuted values within blocks. Counts never exposed the permutation. Accuracy was 63.18% and just 1.37% of panels were completely right. Adding a second two-position parity witness raised those figures to 82.06% and 29.30%. This failure is constructed to challenge the count statistic.
- Conflicting stores held six unknown entries. Rebuilding them prompted 15.28 reads and 58.54 decision computations, yielding 99.30% accuracy. No fixed penalty was charged for prior knowledge.

The separate [secondary design](secondary.md) was recorded after H1–H8. Across 128 price and timing cells with 256 shared streams each, fresh reconstruction won 72, targeted transmission 24, progressive disclosure 24 and independent observation eight. Fresh reconstruction always fit the initial deadline grid. The exploratory extension made refusal preferable in 70 cells and full transmission preferable in 13, all with 16 uses and very long validity. These counts describe selected simulation coordinates, not real-world frequencies.

Four contexts are queried at 50 ms intervals. Complete transmission caches all four. Targeted fetches one. Progressive checks version on each use. Local measurement and reconstruction start fresh. A stale snapshot can coincide with today's answer and still lose utility. Loss counts missed answers including deliberate abstention. Applicability, timeliness, useful completions, stale attempts, acquisition price and utility are separate. An initial implementation allowed a cache hit before transfer completion. The corrected simulator waits for in-flight data. The original 128 winning policies stayed unchanged. Early files are preserved locally.

## EPI-004 development bridge

The [adapter](epi.py) pins the previously checked Phase 1 module digest and explicit seeds 200000–200011. Only development scenarios from that generator were instantiated. Discovery iterates deterministic channel order, taking four distinct channels within the existing budget. Seven separate fresh starts rotate the order to cover the menu. Results never combine into a seven-channel decision. This is a budget-limited exhaustive baseline. No neural comparison was performed.

For the original order 300 of 480 observations were flagged informative and 276 emitted events found in the visible ledger. Across all starts there were 3,360 observations. [Channel log](epi.csv) records discovery and event binding separately. Binding alone never establishes applicability. Permission remains unresolved and execution is disabled. No gate, candidate or neural code was run. The previous external result about neural latency is background supplied by the researcher and was not independently evaluated here.

## Reproduction

Run `bash OND-015/replay.sh` in the workspace. The [replay](replay.log) checks the seals and reproduces compressed event contents and deterministic summaries, including the development observations. Run `.local/vqc/.venv/bin/python OND-015/sensitivity.py .local/ond15/boundary-check` separately for the exploratory timing grid. The initial audit lacked the alias for the paired absence condition, corrected before verifying every row. Two first-run trace files were initially written alongside the OND-014 development run and moved into .local/ond15/run. No prior file was replaced. Prior OND-013 and OND-014 manifests passed. Local digests are not external timestamps.

[Optimization study](../VQC-015/README.md) · [Listener challenge](../FR-015/README.md)
