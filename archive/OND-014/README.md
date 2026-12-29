# OND-014 • Minimum sufficient context

28 December 2026 UTC • Synthetic experiment • [Frozen protocol](protocol.md) · [Prior information audit](accounting.md) · [Exact minima](minima.csv) · [Frontier](frontier.csv)

**There were two minimum packets for a novice using pooled knowledge under stable conditions.** Both needed 17 additional bytes for accuracy within two percentage points of the full decoder. One sent coordinate order and units separately, the other combined them. Both also carried the label map, historical offset and interpretation procedure. Exact agreement required two more bytes for sample counts. A site-trained recipient needed zero extra bytes in that same setting because the relevant conventions were installed already.

![Minimum bytes for four recipients in two environments](minimum.svg)

The reported sets minimize the sum of declared field costs among packages with empirical loss no more than reference loss plus ε. Loss is zero for a correct class on valid input or deferral on invalid input, one otherwise. The full decoder supplies the reference. Missing fields invoke fixed defaults. Total communication, computation and installation are separate dimensions. A zero-byte addition still presupposes the payload, protocol and installed receiver.

## Frozen tests

|Test|Observed result|Verdict|
|---|---|---|
|H1 concentration|On pooled stable novice trials, calibration selected 19 of 57 bytes and improved fresh accuracy from 22.27% to the full 90.72%.|Met|
|H2 recipient dependence|Mean minimum over tasks and environments was 33 bytes for novices versus 13 site-trained. Format-trained needed 22 and outdated 15.|Met|
|H3 negligible singletons, valuable pair|No pair met both singleton limits of two points and joint gain of five points in the two changed novice groups.|Missed|
|H4 applicability|Adding applicability checks to standard metadata reduced invalid actions from 38.62% of all changed cases to zero. Valid-case accuracy remained 77.85%.|Met|
|H5 progressive disclosure|35.75 bytes of fields plus 3.5 request bytes averaged 39.25, saving 31.14% of context traffic at exact agreement.|Met|
|H6 convention aging|Under a label change with identical payloads, mean valid accuracy fell from 89.92% refreshed to 3.52% stale. Refresh restored the original class decisions in the new convention.|Met|
|H7 timeliness|At 8 ms, distributed processing returned 21.66% correct in time versus 12.28% raw centralized. Transmitted means reached 27.74%. Unlimited replay matched exactly.|Met|

H1's budget-maximizing accuracy and the 17-byte tolerance minimum answer different questions. For the latter, accuracy was 90.23% with 96.19% agreement. At ε=.10 the minimum fell to 11 bytes. A count field can change individual decisions while barely moving aggregate accuracy. [Tolerance sweep](tolerance.csv)

H3's negative finding matters. Expiry alone had no effect in the pooled changed novice setting. Authority alone gained 9.47 points, and together they gained 20.90. Their interaction was 11.43 points. The authority singleton already exceeded the threshold. This dependency was designed into the simulated evidence gate. It does not demonstrate an empirical property of human judgment. [All pairs](pairs.csv) · [Marginal effects over all backgrounds](deltas.csv)

## Design and independent checks

Each of 16 panels generates two sites, four classes, three features, and two versus six samples per class. A pooled task uses count-weighted means. A local task selects the query site. The stored array carries a signed square of offset, permuted and rescaled means. The recipient can undo those transformations with the [field dictionary](fields.csv). Site codes default to reversed. The label code advances by one in the changed regime. Separate observable warnings indicate expiration, incompatible version, out-of-scope domain or withdrawn authority. They simulate recipient-visible evidence. The authority field enables trusted interpretation. The generator supplies perfect validity cues, making H4 a mechanism check. No cryptographic or live verification claim is implied.

The four backgrounds supply none, format fields, format plus counts, site, scope and history, or the latter with an old label mapping and no current version validation. Old version knowledge is treated as missing. The primary field signals alter decoding and gate decisions. Field sizes are fixed modeling choices. Combined mapping duplicates two individual fields at equal cost. No proof of globally minimal bit length follows.

Every group has 1,024 calibration and 1,024 fresh events drawn from the same 16 fitted panels. All 65,536 group/package cells were scored on both splits. The selection check uses independent combinatorial enumeration against the same score matrix, with separate cost calculation and tie reconstruction. It shares the decoder. Full raw reconstruction independently checks the complete decision vectors. The two searches agreed on every minimum and every tie, including exact agreement. The bit masks in minima.csv index fields from zero, with semicolons separating alternative sets. Essential means present in every cheapest qualifying set. A costlier sufficient set may omit it.

[Singleton greedy](approx.csv) spent 4.69 extra bytes on average. Pair lookahead spent 0.25 extra bytes with about 142 versus 37 candidate calls. Both qualified on all held-out groups here. An exploratory [24-option language](expanded.csv) added discounted bundles. Dynamic programming exhaustively merged equivalent coverage states, giving a 17.25-byte mean calibration optimum versus 21.31 singleton-greedy and 17.88 with pair lookahead. The changed optimum illustrates encoding dependence.

## Recipient choices

|Arm|Mean context including requests|Accuracy|Exact agreement|Modeled recovery ms|
|---|---:|---:|---:|---:|
|A0 installed knowledge and payload|0|47.67%|51.05%|4.89|
|A1 complete|57|91.82%|100%|5.29|
|A2 fixed format|11|62.99%|67.72%|4.93|
|A3 calibration-selected|20.75|91.71%|99.19%|5.09|
|A4 progressive|39.25|91.82%|100%|12.25|
|A5 infer label shift|0|54.62%|59.38%|21.18|
|A6 format and checks|41|82.30%|87.04%|5.24|
|A7 local examples plus gate and labels|34|87.89%|87.52%|20.78|
|A8 all raw and context|57|91.82%|100%|6.44|
|A9 retrospective oracle|20.75|91.71%|99.19%|5.09|

[Averages](resources.csv) weight the 16 groups equally. [Recipient details](arms.csv) include harmful reuse. A3 assumes the task and regime index are known and scores the entire calibration menu offline. A4 knows its inventory and stale status and requests decoder fields followed by validity fields if needed. This is inventory-based disclosure, with no attempt to infer missing needs from answer content. A5 uses eight valid local examples per panel. A7 learns from one fresh example per site and class. A8 transmits 768 raw bytes compared with the 192-byte summary. A9 uses test outcomes and is ineligible for deployment. The same minimal byte counts carried across these two splits. This does not establish robustness to future distributions.

**Progressive disclosure saved 6.27% of total wire traffic** (265.25 versus 283 bytes) and increased latency in the modeled setting. Use the calibrated packet for recurring known groups if the offline workload can be amortized. Complete context avoids serial requests at short deadlines. Use the [installation ledger](accounting.md) before extrapolating to another recipient.

## Temporal equivalence

[Factorial results](temporal.csv) · [Deadline summaries](deadline.csv) · [Queue model](temporal.py)

All 256 settings use the same 128 binary events and staggered sensor arrivals. Each site contributes 24 signed 16-bit readings. The recipient needs the sign of their combined sum. Raw centralization transmits all observations. Distributed sites send independently double-checked integer contributions. Means send exact numerators and counts. The hybrid uses two local summaries and one raw site. Cached context removes a round trip. The simulation does not cache changing observations. FIFO site processors, one shared upstream channel and a central queue add delay. Drift expires evidence after an exponential lifetime. Staleness and deadline misses may overlap. Work and latency prices are assumed, not measurements of real hardware.

All four architectures eventually agreed on every event. Unbounded service and network capacity with no expiry gave 100% timely equivalence and 86.72% task accuracy. With bounded resources, the fraction of all events correct before either deadline or expiry was:

|Deadline|Raw|Distributed|Means|Hybrid|
|---|---:|---:|---:|---:|
|8 ms|12.28%|21.66%|27.74%|17.34%|
|60 ms|43.19%|53.55%|57.53%|47.02%|

Mean network bytes per 128 events were 20,736, 3,840, 4,224 and 9,728 respectively. Distributed checking duplicated 72 local operations per event. The direct sum equivalence is specific to this additive task. H7 is a result about this queue and deadline distribution.

## Reproduction and limitations

Run `bash OND-014/replay.sh` from the project root. The [protocol seal](protocol.freeze) is a local digest. Raw matrices and the first failed generator are in .local/ond14. The initial generator cleared the payload comparison cache between regimes and stopped. Correcting cache lifetime and matching random draws enabled the paired test. The first completed run averaged aging over all events. The final version restricts it to valid cases as specified and explicitly serializes temporal messages. No other score or decision changed. Every matrix and result file matched on replay.

The experiment tests supplied encodings and known recipient types. The evaluation split shares fitted knowledge, regimes and simulation rules with calibration. These are finite cohort outcomes, not population confidence bounds. No access to sealed EPI material was needed. See [conditional optimization inheritance](../VQC-014/README.md) and [editorial study](../FR-014/README.md) for distinct applications.
