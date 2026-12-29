# VQC-017 · Functional success and economic obsolescence

**The incumbent's performance never deteriorated.** When a permanent competitor discount appeared in the external price feed, a feed-triggered benchmark recognized it in the first discounted batch on all 768 paths. Checking selected-price residuals alone recognized 96. When an internal process improvement produced exactly the same economic opportunity without a published discount, the feed alone recognized zero.

These are paired synthetic workload scenarios. All values below are total costs over 256 batches in units of one expected incumbent batch for that configuration. The 48 configurations receive equal weight. A retrospective controller knows realized costs and pays switching costs. Each online checking policy pays for validation, observations, maintenance and switching.

| Policy | Stable | Gradual | Temporary | Permanent |
|---|---:|---:|---:|---:|
| Permanent incumbent |256.02|256.02|256.02|256.02|
| Periodic 4 |348.56|272.18|338.22|251.63|
| Periodic 8 |303.70|236.37|296.16|217.29|
| Periodic 16 |281.27|218.87|277.57|201.44|
| Periodic 32 |270.05|211.90|272.31|195.98|
| Periodic 64 |264.45|212.86|270.85|197.09|
| Residual |278.57|257.61|275.21|253.77|
| Random, 1 in 16 |281.26|221.22|280.70|204.23|
| Adaptive |301.15|219.61|293.60|200.36|
| Published feed |260.12|206.78|253.42|183.25|
| Feed blind to private change |260.12|260.12|260.12|260.12|
| Retrospective optimum |256.02|197.05|246.89|178.15|

## When checking paid

Among fixed periods tested, every 32 batches minimized cost for gradual and permanent changes. It saved 44.03 and 44.21 units in the two gradual blocks and 59.90 and 60.19 under permanent change. The adaptive schedule responded sooner to permanent change, averaging 12.10 batches to recognition versus 15.99. It spent 12.27 probes versus eight. Only 5.24 units of expected execution savings went unrealized through recognition versus 6.80 for periodic 32 and 68.32 for residual checks. Residual checking averaged 170.67 batches of unrecognized advantage including censored paths. The published feed still missed .40 units because dispatch precedes the benchmark and a switch takes effect next batch.

No tested periodic interval paid for stable or 24-batch opportunities. With a published temporary discount, the feed alone saved 2.62 and 2.59 in the two blocks, including the cost of switching back. A feed-access advantage alone does not establish better scheduling. The visibility of a discount is assumed externally, and the feed has very little noise relative to a sudden discount.

## The cost of contradicting a benchmark

With permanent published discounts, adding the same feed to adaptive checking lowered total cost from 200.36 to 196.86. The same schedule with an unchanged feed during private improvements cost **378.54**. After adopting the cheaper route, its price monitor continued to recommend the old route. It ran an average of 188.76 paired benchmarks. The same failure affected periodic 16, rising from 201.44 to 377.92. Every paired result still had authority over dispatch.

[Exploratory sensitivity](edges.csv) triggered on a change in the feed's preferred route only when the new preference disagreed with the active route. This restored private permanent adaptive cost to 201.64. The safeguard also harmed feed-only gradual recognition under published changes, dropping from 96.5% to 63.8%. A rejected signal may need a later retry. This control was added after sealing the primary table and used the same paths.

## Maintaining a dormant route

Keeping a route ready costs 2.56 per trajectory in the base model. Rebuilding on first probe costs three with no latency. Maintenance wins against cold preparation when the probability of any probe exceeds 85.33%. This comparison alone cannot justify running checks. Stable periodic 32 saves .44 versus rebuilding and loses 14.03 versus never probing. For a published temporary discount the feed's break-even rent against complete withdrawal is .0202 per batch, yet cold preparation becomes cheaper above .01172. Both limits are scenario-specific. The cold model assumes later availability is free.

## Evidence

[Protocol](protocol.md) · [Summary](summary.csv) · [Cell prices](scale.csv) · [Replay log](replay.log)

- The simulation resamples four VQC-015 paired histories per configuration. Two blocks share those timings. Synthetic price multipliers preserve relative within-cell variation. Baseline route identity uses pooled historical means and is treated as installed. Neither initialization nor history collection is charged. Absolute times, monitoring prices, feed reliability and switch overhead are model assumptions or archived inputs. No new competition measurements were made.
- A1 appears as P4 through P64. A2 through A5 are residual, random, feed and adaptive. Suffix _feed adds the identical feed override. The oracle column gives A6. Recognition requires a paired result clearing the .04 margin in the cheaper interval. Alignment requires actual dispatch and can precede confirmation. Delay is zero for immediate recognition, censored at the interval length for a miss. Stable intervals have undefined delay and recognition. Early switches count moves to the challenger outside strict advantage, including after a discount ends.
- Total sums execution, benchmark, monitoring, switching and rental. Validation is already included in execution and benchmark. The handoff allowance is bundled in switching. Opportunity measures expected execution loss over the full path, including delayed return to the incumbent. Missed savings through recognition are a subset. Regret uses realized total minus the oracle. These measures overlap. The rent against exit equals the fixed-policy net gain before rent divided by 256. Rent limits for A0 are placeholders.
- From workspace root run `bash VQC-017/replay.sh` and `shasum -a 256 -c VQC-017/evidence.sha256`. The two sets of 79,872 trajectory rows under .local/vqc17 reproduced exactly after decompression. Checks reconciled charges, periodic counts, paired incumbent execution and stationary oracle values. Primary simulation used 1.91 user CPU seconds, .03 system and 1.952 wall. Human time and energy unknown. No incumbent changes, competition spending, submissions, third-task or EPI work.
