# VQC-016 • Can a price selector tell when it is wrong?

**Looking only at the price you pay can hide a better alternative.** When scan costs fell fourfold, residual-triggered checks (A4) confirmed only 295 of 1,344 shifts toward scanning. The other 1,049 shifts passed without even a paired check. A6, which also probes within 16 batches, confirmed all 1,344. Its mean recognition delay was 4.16 batches and its first aligned dispatch averaged 5.16. A4's shorter 2.33 delay applies only to recognized shifts. Mean excess execution before first alignment fell from 90,237 to 5,380 modeled CPU µs per shift with A6. Periodic checks (A3) recognized these shifts faster at 3.33, yet their charges exceeded A6’s total by 114.9 µs per batch over 512 batches under this condition.

## When did monitoring pay?

A6 total minus frozen A2, modeled CPU µs per batch. Negative values indicate lower modeled expenditure. Each negative cell also passed the frozen two-block rule. Values average all 48 configurations equally with 16 trajectories each. Horizons share prefixes.

| Price environment | 8 | 32 | 128 | 512 |
|---|---:|---:|---:|---:|
| Stable |310.5|483.2|491.7|488.5|
| Gradual validation rise and return |992.2|−618.1|−3034.3|−2122.2|
| Audit requirement |248.1|−684.6|−534.1|−277.4|
| Lower reuse |180.9|−4.8|83.0|186.2|
| Stability reversal |651.2|447.7|436.7|444.9|
| Expensive setup |−186.3|−1657.8|−1377.7|−911.7|
| Cheaper scans |192.0|−185.2|−189.3|−39.0|

A6 won 14/28 against frozen calibration. Only setup passed at eight batches, and both fixed execution routes still cost less there. At 512 the four winning conditions also beat both fixed routes and each of A3–A5. On stable prices A6 spent 487.52 on repeat calibration alone per batch, and periodic checking cost 572.4 more than frozen overall. With lower reuse A6 saved 29.02 in execution at 512 while paying 214.16 in recalibration. Even its narrow 32-batch win disappears at 10× controller overhead. Treating initial calibration as sunk leaves A6 versus A2 unchanged because they pay the same initial bill.

Detection and action differ. At gradual transitions back toward caching A6 confirmed 1,755/2,064 before the window closed. During gradual transitions toward scanning its mean first alignment came at 2.55, well before mean paired confirmation at 8.28. Chance alignment and noisy early switches can occur. A paired result favoring the new route is a proxy for recognition and cannot establish that a persistent change has been inferred.

## Evidence and limits

Frozen design in protocol.md with local timestamp and hashes in design.freeze. These are modeled instances drawn repeatedly from four VQC-015 test histories per cell, with calibration drawn separately. The data support comparisons within this mixture. The two blocks share archived prices. Audit and stability changes also switch measured histories, so unrelated timing variation can enter those contrasts. Setup, scan and gradual validation changes are counterfactual multipliers. No new workload measurements, competition sweeps, EPI or DQI work, submissions or changes to verified incumbents.

- summary.csv and local .local/vqc16/streams.csv report per-batch amounts. Multiply by horizon for trajectory totals. Execution includes setup and required validation. Total adds dispatch monitoring, initial training, paid alternative executions with updates and switching. Sunk and high_monitor are alternative totals. Missed savings compares execution alone with free instantaneous route selection. Regret compares total with the switch-aware A7 path. These overlapping losses are never added to total. A7 has only total and regret reported.
- comparison.csv reports signed differences in the same units. Unqualified comparisons use A6 as the first operand. best_A345 identifies the cheapest average checking alternative. changes.csv pools full trajectories by expected preferred route after each crossing (0 scan, 1 cache). Stable prices have no crossings. Each window ends at the next crossing or stream end. Subtract observed counts from events for censored counts. Delay means condition on observation with zero for the first changed batch. Recovery loss sums positive excess over the new preferred route through first alignment or censoring, averaged per event.
- From workspace root run `bash VQC-016/replay.sh`, `.local/vqc/.venv/bin/python VQC-016/check.py` and `shasum -a 256 -c VQC-016/evidence.sha256`. Python 3.12.6 and NumPy 2.5.5. Simulation used 1.89 CPU seconds and 2.040 wall seconds. Replay matched all four tables byte for byte. Independent exhaustive enumeration checked the eight-step stationary oracle and every deployable summary balanced. Human time and energy unknown.
