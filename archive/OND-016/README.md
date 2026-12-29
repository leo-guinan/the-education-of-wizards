# OND-016 · The economics of doubt

**An observer can test its confidence against delayed outcomes or a reference that can fail differently. Repeated agreement alone can conceal a shared mistake.** The delayed monitor first flagged the silent shift about ten decisions after onset. That speed came with frequent false alarms. Across a stable 64-event window, 59% and 52% of streams raised at least one alarm. The advantage of adaptive checking depended on who could use the independent instrument.

[Protocol](protocol.md) · [Local freeze](protocol.freeze) · [Effects and paired intervals](effects.csv) · [Controls](controls.csv) · [Replay](replay.log)

## What broke in OND-015?

The [historical replay](prior.log) matched the archived traces, summary tables and ablations. Silent stale inputs produced 81.93% and 86.23% unsupported attempts against zero for visible gaps. With ten processing tokens the deterministic order achieved .285 utility against .196 for the adaptive heuristic. Alternate first localization lost 16.96 and 15.10 percentage points to random. All previous verdicts stand.

In the [paired diagnostic](mechanism.csv), keeping the original fields and majority rule, forcing two fields into a silent legacy error on changed cases moved the first localization gap from +3.61 to −15.99 points and from +0.30 to −16.86. Changing only the decision rule moved neither gap because the probe precedes the decision. Adjacent fields alone produced +2.81 and −1.24. The override also changes which cases have defects, so this contrast includes selection into the denominator.

The [six-factor experiment](factorial.csv) separates this override from ordinary dependence. Across equally weighted cells, visible expiry moved discrepancy localization from 0% to 100%. Coupling all three faults at the same .40 marginal rate left that average at 50% but raised random localization from 51.5% to 100% conditional on a defect. A random relevant field always hits when every field fails. Multi-field access lifted discrepancy reconstruction from 57.3% to 65.1%. Noisy readings lowered it from 65.3% to 57.1%. The .58 versus .82 legacy confidence manipulation left discrepancy reconstruction unchanged. These levels approximate calibrated and inflated reliability for silent legacy fields only. A selector changed final answer accuracy even when localization was unchanged. The diagnostic identifies a vulnerability to hidden errors concentrated on relevant fields. It cannot uniquely apportion the historical loss.

## Prospective synthetic results

Each column contains 128 paired streams per environment. Both estimates had to meet the frozen rule. The intervals in effects.csv resample entire streams jointly within a block. They describe uncertainty under this generator only.

| Criterion and units | 16001 | 16002 | Decision |
|---|---:|---:|---|
| H1 historical bin error ≤5 points |0.93|0.63|Met|
| H1 future high minus low ≥20 points |34.44|35.37|Met|
| H2 silent shift increase in calibration error ≥15 points |35.78|37.07|Met|
| H3 exhaustive reduction in unsupported attempts ≥3 points |4.83|4.71|Met|
| H4 lost marginal accuracy under dependence ≥2 points |5.51|5.50|Met|
| H5 net intervention gain after wrong dissent ≥.02 |−.026|−.033|Missed|
| H6 periodic reduction vs low-confidence checks ≥1.5 points |6.74|6.90|Met|
| H7 adaptive utility gain vs strongest fixed ≥.01 |.148|.157|Met|
| H8 additional cumulative monitor value over longer horizon ≥1 |44.87|48.00|Met|

**Calibration and detection.** Reversing only high and low confidence kept raw accuracy at 78.30% and 78.54%. Brier loss rose from .148/.147 to .232/.231 and discrimination fell from .735/.737 to .265/.263. Unsupported attempts rose from 6.90/6.53% to 16.89/16.61%. H2 has no internal contradiction flag by construction. Its timing comparison is limited to that design. The monitor compares the last 16 delayed labels with installed forecasts after eight observations, alarming above a .16 gap. Feedback arrives four events late even for withheld answers. First alarm lag averaged 10.02/9.84 events and first clearance after recovery 12.11/11.79. Already-active flags count at zero lag and no response is censored at window length. Clearance includes streams already clear. Stable and unlabeled rows are controls. Without labels the monitor never fired. In paired twins, every visible channel and every non-oracle decision matched exactly while installed correctness flipped from 100% to zero. No permitted transcript identifies which twin generated it. [Lag details](lags.csv)

**Budgets and access.** A2 retained spare checks and won among registered fixed policies under 32 acquisitions. A8 earned .265/.268 against .117/.111. Under 192 processing units the advantage narrowed to .192/.193 against .169/.163. Under a four-ms deadline the five-ms independent check was unavailable and A1 beat A8 by about .025 in each block. With open checks A7's cumulative gain after setup rose from .270/.134 at eight shifted decisions to 45.145/48.131 at 64. This horizon comparison uses shared prefixes and a persistent shift.

**Exploratory control.** A8 alone among the registered non-oracle policies buys an independent intervention during alarms. Giving the same instrument to fixed disagreement checking at the same 32-call cap yielded .267/.253 against A8's .265/.268. H7 supports the original package. The experiment does not establish an independent benefit from adaptive scheduling. H4 also changes dependence with the installed report as well as between sensors. Its baseline uses the first sensor alone, followed by plurality with installed tie-breaking.

**Dissent.** The minority answered 44.7/45.9% of relevant cases correctly. Paying .12 whenever it disagreed improved net outcomes by .054/.053 per stable event overall. Among wrong disagreements alone the accuracy gains were only .094/.087, below break-even. In the shared-convention environment even wrong dissent yielded .357/.341 net by prompting an independent check. Wrongness is known retrospectively. Two copies of the installed opinion always outvote a dissenter. The [six procedures](dissent.csv) use unit accuracy rewards independently of authorization. Review models a hypothetical reviewer who resolves to truth 85% of the time and otherwise repeats the installed answer. A separate exploratory trusted zero reference exposed the convention rotation and gained .208 per event there but lost money everywhere else. That reference assumes perfect knowledge of a specific failure mode.

## Decision economics and evidence

[3,888 break-even cells](economics.csv) use a binary persistent decision. Let p and e be current and verifier error, J their joint error interpolated from pe to min(p,e), L the unrecovered consequence, H remaining uses and d delay price. The table reports actual correlation separately from interpolation weight. Acting costs HpL. Checking once costs .15 + d + H(JL + p + e − 2J), since disagreement forfeits each use. Waiting loses one use and pays 2d for certain resolution. Abstaining loses H. Maximum fee equals the cheapest alternative less check cost before fee. Negative values rule out even free checking. Acting won 1,976 cells, waiting 1,521, abstaining 247 and checking 144 with ties resolved in column order. Grid frequencies depend on chosen levels. These are modeled costs.

[Metrics](metrics.csv) average over all events. Proof records the protocol evidence gate, including high installed confidence. Applicability and authorization are separate gates enforced before any attempt. Appropriate abstention means invalid scope or permission, unnecessary means any otherwise eligible abstention even under uncertainty. Timely means supported correct commitment within the arm's applicable constraint. Costs, latency and processing are modeled. The monitor updates each event with a periodic processing charge. [Calibration](calibration.csv) uses tenths with 1 in the last bin. [Risk and coverage](risk.csv) threshold raw forecasts before gates. Blank values denote undefined statistics. A9 has privileged truth and no charge.

From the workspace root run `bash OND-016/prior.sh` for history and `bash OND-016/replay.sh` for the new tables and 100 local NumPy archives. World files contain inputs, potential readings and truth. Policy arrays index arm, stream and event. Verify with `shasum -a 256 -c OND-016/evidence.sha256`. The local timestamp and hashes are integrity records without external attestation.

## Independent applications

[VQC-016](../VQC-016/README.md) found that residuals on purchased work missed 1,049 of 1,344 shifts toward cheaper recomputation. Probing alternatives caught all but raised stable costs. [FR-016](../FR-016/README.md) found that asking what would invalidate a claim improved support while still producing many confident errors. These studies use different outcomes and authored assumptions. No pooled effect or human result follows. No EPI execution, model training, competition changes, submission, DQI work or public release occurred.
