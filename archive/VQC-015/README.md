# VQC-015 • When to recompute

28 December 2026 UTC • Synthetic optimization, separate from competition performance

**A fresh vectorized scan won every one-use cell on mean CPU among the three safe routes.** At 16 uses, choosing from calibrated costs saved 33.41% of CPU with zero missed optima and zero harmful exclusions. This assumes known workload categories. If the recipient guessed the opposite validation regime, a post-test sensitivity found an 8.12% CPU penalty.

[Prospective design](protocol.md) · [Per-cell forecasts](forecasts.csv) · [Results](summary.csv) · [All conditions](conditions.csv) · [Factor slices](factors.csv) · [Replay](replay.log)

## Measured decision rule

Calibrate one-time metadata creation and per-query cost on separate streams. For reuse R, minimize setup + R × estimated warm CPU over fresh search, exact-value reuse and sign-certified reconsideration. With setup M, scan F and reuse V, the first strictly cheaper use count is floor(M/(F−V))+1 when V < F. Otherwise the forecast is never. The adaptive selector receives size, dimension, state stability rate, shuffle rate, drift scale, validation mode and use count as workload assumptions. It sees no actual future changes. It chooses once per stream. We did not estimate these inputs online.

|Uses|Exact cheaper, predicted / measured cells|Scan CPU µs|Adaptive CPU µs|Adaptive wall µs|Oracle CPU µs|Mean CPU saved µs, 95% interval|
|---:|---:|---:|---:|---:|---:|---:|
|1|0 / 0|284.48|285.67|286.92|284.47|−1.20 [−1.87, −0.62]|
|4|51 / 53|284.69|218.81|219.67|see summary|65.88 [63.88, 67.86]|
|16|58 / 60|284.99|189.77|190.46|189.47|95.22 [94.02, 96.51]|

Per-query times amortize creation over the indicated prefix of the same sixteen-use history. Exact forecasts had two missed opportunities at both four and sixteen uses, with no false wins. The bound won no cell. At one use the selector always dispatched to A0. Its small overhead includes a route lookup and timer variation. Over sixteen uses the predicted route matched the retrospective winner on 97.4% of streams. Measured A6 execution cost exceeded the retrospective mean by 0.30 µs. The retrospective oracle uses realized fixed-route timings, so an independent execution can occasionally run faster.

The largest stable resident setting (240 pairs of width 128) needed 96.33 µs per exact query versus 775.12 µs fresh at sixteen uses. On small 24-pair width-eight one-shot workloads scanning took 69.63 µs versus 123.07 µs exact. Both predeclared comparisons held. Intervals resample four streams within each of 96 fixed cells with 2,000 paired draws. They do not capture alternative machines, machine load or the cost of obtaining a workload forecast. The same cell mixture at one use gives no basis to recommend caching.

## What was inherited

The benchmark adapts the [VQC-014 rotation objective](../VQC-014/README.md) to newly generated coefficient pairs. Each pair chooses among ten signed rotations and a no-op. Gain is the reduction of the sum of squared column one-norms. No promoted circuit or chemistry score follows from this kernel test.

|Route at 16 uses|CPU µs|Wall µs|Check CPU µs|Mean packet bytes|Actions avoided|Beneficial actions excluded|Gain retained|Streams with all optima|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|A0 fresh|284.99|285.84|0|0|0|0|100%|100%|
|A1 positional mask|221.27|222.38|11.24|181|658|165.35|75.47%|5.73%|
|A2 exact state|230.19|230.88|144.55|143,764|1,141|0|100%|100%|
|A3 semantic mask|222.85|223.81|12.74|181|658|7.33|99.45%|66.67%|
|A4 reconsideration|319.17|320.09|105.40|181|642|0|100%|100%|
|A5 sample 10%|315.30|316.22|63.46|143,797|381|0.33|99.93%|71.88%|
|A6 calibrated|189.77|190.46|17.10|76,041|593|0|100%|100%|
|A7 oracle|189.47|190.16|17.59|75,810|597|0|100%|100%|

A1 assumes the slot still names the same pair. A3 uses dense semantic keys supplied to all methods and assumes unchanged values. A2 stores the original pair and its winner, and solves every changed row afresh. A4 retains only historical exclusions certified by current signed L1 lower bounds. A5 scans anew on any sampled mismatch. Counts are per query, retention averages each stream's total realized gain divided by attainable gain. The data also report absolute lost gain, index disagreements, suboptimal rows and all-stream exactness. Tolerance for a harmful exclusion or a suboptimal row was 1e−12. The 99.93% retention in A5 concealed at least one missed optimum in 28.13% of streams.

## Cost sensitivity and limitations

Resident state checks used numeric equality of finite float64 pairs. Audit-on-read added packet digest verification plus pair digest comparisons for A2/A5. This is a deliberately costlier revalidation implementation. Resident A2 cost 103.12 µs at sixteen uses, audited A2 cost 357.27 µs. A6 instead cost 102.77 and 276.78 µs respectively. The [exploratory replay](sensitivity.csv) inverts one forecast field at a time using recorded fixed-route costs, excluding extra dispatch. At sixteen uses, reversing the validation assumption changed the mean from 189.63 to 308.14 µs against a 284.99 µs scan. Swapping low and high stability assumptions still saved 86.39 µs. The selector needs a reliable price for checking.

The calibration command consumed about 1.77 CPU seconds (1.74 user and .03 system, observed shell timing). At the measured savings it takes about 18,590 later queries in the sixteen-use mix, or 26,868 at four uses, to amortize this research cost. Across the 6,144 fresh sixteen-use queries alone the projected 0.585 CPU seconds saved falls short. The entire fresh comparison cost 25.94 CPU seconds, including all alternatives, repeats, assessment and instrumentation. Operational CPU includes historical scoring from scratch, serialization, metadata checks, aligned lookup, sampled indices when applicable, search and decision. Shared dense IDs, fixed angle conventions, in-memory inputs and installed NumPy routines are assumed. Reported packet bytes exclude dispatch configuration, executable code, transport and environmental metadata. The frozen forecast file provides the additional policy configuration. Offline experiment design, human time, transmission and energy were not priced.

Fresh coefficients are synthetic, independently generated for each stream. Unchanged-state probability concerns the entire array. On changed uses 5% or 50% of records move, rounded up. Each draw references the same original history. Small and large query costs differ via actual vector length, which also changes numerical geometry. Query permutations move keys without reversing pair orientation. Two randomized timing repetitions per use share underlying decisions. The 89,856 timed executions include repeated routes for separate reuse horizons. A7 considers only A0/A2/A4 and is a cost counterfactual, not a proof that other methods are universally unsafe.

## Competition boundary and reproduction

Keep [fusion 389,878.33](../VQC-012/receipts/center.full.json) and [chemistry 2,954,024,816.69](../VQC-012/receipts/refit.full.json). Their artifact checks passed. No parameter sweeps or competition allocations were made. The [separate architecture scenarios](../VQC-014/allocation.csv) remain estimates only. No submission, DQI or EPI activity.

Run `bash VQC-015/replay.sh` from the workspace root to reuse frozen prices and compare every non-timing execution output. `study.py` also supports a calibration run into a fresh directory. Recalibrated prices would define a different selector. Raw histories reside in .local/vqc15. [Analysis](summarize.py) and [sensitivity](sensitivity.py) consume those records. New timings and oracle winners can vary. All hashes are local.
