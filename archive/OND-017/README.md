# OND-017 · The economics of independence

**Which errors can this witness correct, and what will it cost to find out?** In a synthetic network with complementary blind spots, ranking witnesses by past corrections improved utility over buying two accuracy leaders. A single accuracy leader was still slightly cheaper in net terms. Selecting the two most frequent dissenters did better than either strategy. The ranking depends on the alternatives available.

[Development protocol](protocol.md) · [Local timestamp and digest](freeze) · [Effects and intervals](effects.csv) · [All policies](metrics.csv) · [Audit](audit.csv)

## Reproduction and controls

The OND-016 five-environment replay recovered adaptive versus disagreement utilities .26470 versus .26709 and .26798 versus .25263, within 1e−12. These policies could access the same intervention but used different fallback rules. Historical verdicts stand.

The [matched factorial](qualification.csv) limits both triggers to exactly the same single reading per selected case. Either both use the first cheap sensor or both buy the higher-priced probe. They replace the installed answer on purchase and otherwise use the .75 gate. Pooling equally across blocks and cells, the adaptive trigger earned .1010 vs .0569 on the cheap sensor and .1452 vs .1119 on the alternate. Increasing cap from 16 to 32 raised adaptive utility from .0616 to .1847. Feedback raised it from .1213 to .1250. The fixed trigger did not use feedback. Higher processing price reduced the adaptive advantage from .0450 to .0324. Coupling reduced it from .0417 to .0357. Probe quality .90 vs .97 moved adaptive utility from .1071 to .1391. Quality and coupling only affect the alternate probe, so these marginal averages include inactive cells. Coupling concentrates errors on installed failures by conditional uniform rank. Frequency caps need not bind. These results concern the revised replacement rule.

## What the frozen criteria establish

Two seed blocks each use 64 networks per family with six shuffled alternatives, 256 historical observations and 128 held-out events. Intervals resample whole networks. Both point estimates must meet each threshold. The blocks share code and assumptions. Twins intentionally share draws.

| Test | Block 1 | Block 2 | Frozen rule |
|---|---:|---:|---|
| H1 reduction in gross correction forecast error |.0385|.0386|≥.02|
| H2 extra coverage from another copy |0|0|≤.01|
| H2 extra coverage from a fresh channel |.701|.711|≥.10|
| H3 balanced accuracy on exact copies |1|1|≥.85 and ≥.15 above .50|
| H4 challenge gain over 90% agreement |.250|.250|≥.05|
| H5 conditional vs accuracy-weighted utility |.0810|.0733|≥.02|
| H6 coverage decline after convergence |.863|.857|≥.40|
| H7 standalone accuracy sacrificed |.154|.137|≥.03|
| H7 coverage gained |.695|.708|≥.25|
| H8 economic decision sign agreement |.920|.926|≥.85 and both choices observed|

All eight passed within the specified environments. Several tests deliberately use stark mechanisms. Exact copies cannot add coverage, and convergence forces two channels to copy the installed failure exactly. The complementary pair fails only on installed successes. H1, H5, H7 and H8 reuse the complementary family. They are related tests.

**Detection and causality.** The outcome rule flags excess joint failure above .06. It first identified the entire copy set at a 16-event checkpoint after 27.75/24.25 events on average. With about 15% of outcomes observable this rose to 77/72.75, counting misses at 256. [Discovery](discovery.csv) counts historical positions. [Audit](audit.csv) adds the 64-step release lag in the delayed family. The outcome rule discovers statistical association. Shared assumptions and identical decoding mistakes have the same statistical form here.

The controlled challenge toggles the installed source on 32 paired historical conditions with interpretation noise held fixed. The simulator propagates that toggle along declared direct edges. Its perfect classification follows from that explicit intervention model. The 90% agreement rule missed noisy users of shared raw input. **A post hoc 75% rule matched challenge accuracy in both families.** The challenge identifies response to a specified manipulation. These data do not show that interventions generally improve prediction. In the twins an upstream copy and a separate report governed by a common assumption yield identical passive transcripts. Checks of that source are unavailable. The audit matched decisions across all ordinary arms and budgets. A reliable source declaration can separate the twins, passive samples alone cannot.

## Which checks paid?

Each arm sees the same menu. A0 uses the highest historical accuracy alternative. A1 votes in fixed slot order. A2 ranks by accuracy and votes with weights above chance, floored at .001. Votes include the installed report. A3 randomizes order once per network. A4 uses a fixed schedule independent of history, with no guarantee of physical independence. A5 ranks disagreement frequency. A6 ranks twice the historical correction rate less the damage rate. A7 scores pairs by net corrections with a .25 penalty per flagged member. A8 adds challenge flags at .025 per decision when available. A9 knows the future regime and estimates pair performance on a separate population draw with seed 17999. It is a reference with estimation error and a restricted action set. A10 applies the A6 unanimity rule to accuracy-ranked probes. Pair policies prioritize both members, then fill from remaining slots only if a preferred purchase fails. Other than A0 and votes, a change requires all purchased reports to disagree with the installed answer.

The separate resource ceilings are two observations, .10 expenditure, four serial time units and eight processing units. Slot fees range from .03 to .07. A check uses two processing units plus policy overhead per decision. Historical observations are sunk and prices are modeled. The acquisition ceiling counts deployment readings. The 32 historical interventions are charged separately. An exploratory rotating schedule in [sensitivity](sensitivity.csv) buys opposite slots each event under two checks.

* H5 also held under the same unanimity rule for both rankings. Under the fee cap A6 gained .061/.036 over A2, under processing .023/.016 and under deadline .041/.038. A6 utility .528/.515 still trailed A0 at .530/.526 and simple disagreement at .584/.595 under the count cap. A6 corrected 11.66/11.74% but damaged 3.97/4.36% of decisions.
* After convergence, A7 corrected zero decisions. Its gap to the regime-informed pair was .170/.163 per decision. This gap includes selection and overhead. The model estimates dependence once at deployment and cannot learn the new regime during evaluation.
* In the [economic grid](prices.csv), one historical estimate prices an authored complementary pair over repeated uses of one state. At loss 1 and fee .25 the first block lost .060 per one-use decision and gained 1.322 over eight uses. Sign accuracy at the one-use boundary was only 65.6%. The overall H8 result includes easy cases far from break-even.

## How much provenance?

[Lineage](lineage.csv) compares absent metadata, six source bytes and twelve source plus failure-ancestor bytes per network. IDs are one byte each under a shared schema. A7 combines historical flags with declared overlap with the installed observer. The charge excludes schema design and authentication. Metadata describes history and can go stale.

Zero additional bytes met the frozen economic rule in independent, accurate-majority and complementary networks. **No tested payload qualified in the other ten families.** This is a comparison against the particular full-metadata rule. In complementary networks its penalty discouraged useful channels that shared an ancestor but failed on opposite cases. Average gain over installed fell from +.175 without metadata to −.068 with full metadata. In twin B full lineage identified the shared ancestor while source IDs missed it. Even then checking lost .040 per decision. No universal transmission minimum follows.

[Observer metrics](observers.csv) report standalone accuracy, conditional coverage, unconditional disagreement and unique rescues among all alternatives. In policy metrics detection is conditional on installed error. Unique means a correction with exactly one correct purchased report. Independent verification requires correct agreement with a correct installed answer from a disjoint modeled ancestor. Costs divide mean fees plus processing by the respective event rate. Undefined ratios are blank. Oracle gaps can be negative.

## Reproduction and boundaries

Run `bash OND-017/replay.sh` from the workspace root. [Replay log](replay.log) covers the historical comparison, budget and outcome checks, twin equivalence, all CSV files, 26 compressed panels and 9,984 witness histories. The initial archive retained a surplus header field in lineage.csv. The replay version corrects the header and stores every budget mask. Effect and policy tables matched the first run byte for byte. The local freeze covers numerical criteria, not an externally attested code freeze.

Private .local/ond17/histories.jsonl links each witness to its panel, lineage, interpretation, assumption, failure family, calibration checkpoints, released labels and policy purchases. Arrays use network, slot and event order. Negative labels are withheld. Future outcomes, causal keys and role mappings are scorer data. The [development adapter](bridge.py) projects public EPI-005 packet and observation fields using synthetic fixtures only. Integration against a live environment remains untested. No EPI cohort, model execution, training, candidate change or commit gate was used.

[VQC-017](../VQC-017/README.md) tests which price changes a monitor can see. [FR-017](../FR-017/README.md) tests whether independent editorial evidence survives a common interpretation error. Both are separate simulations. No human data or competition changes.
