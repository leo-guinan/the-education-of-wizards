# VQC-014 • When can a failed action be skipped?

28 December 2026 UTC • Local chemistry inheritance experiment

**An identifier tells the recipient which operation failed. The coefficient state determines whether that failure still applies.** Reindexing historical results was sufficient when only the layout changed. On the actual VQC-012 coefficient update it recovered just 64.61% of the gain. Exact state checks, a perturbation bound and a current-state reconsideration rule all retained 100% here. Exhaustive search usually took less processing time when the state changed.

[Protocol](protocol.md) · [Frozen inputs](protocol.freeze) · [Results by arm and condition](summary.csv) · [Packet sizes and creation CPU](packet.csv) · [Replay log](final-replay.log)

## Reproduction and comparison

The original VQC-013 [negative-action script](../VQC-013/negative.py) regenerated the failure mask byte for byte in a fresh directory. All non-timing records matched. Mean retention on the twelve historical chemistry pairings was **24.88704484%**. Its precomputed payoff matrix makes the historical call count a logical search count. The fresh implementation evaluates only requested actions during each timed search, with a separate complete table for offline assessment.

For each of 65 ranks, 36 columns form 18 disjoint ordered pairs. A slot means the rank position, pair position and angle index in a particular layout. A semantic action means a stable rank, two named columns and a signed angle. Reversing columns negates the angle. There are 1,170 pair decisions and 11,700 nonzero actions. The reference maximizes the reduction in the sum of squared column one-norms over one rotation step, including a zero-action fallback. Retention is realized reduction divided by the best attainable reduction in this grid. It is **not** the fraction of an official competition score. False exclusions count hidden actions that improve on zero by more than 1e−12, even if another equally good choice survives.

|Condition|A1 slot retention|A2 identity retention|A2 beneficial exclusions|A3 exact matches, skipped actions|A0 → A3 CPU ms|
|---|---:|---:|---:|---:|---:|
|Same|100%|100%|0|10,524|2.44 → 1.64|
|Ranks, pair slots and orientation shuffled|14.72%|100%|0|10,524|2.47 → 1.69|
|Fresh pairing|25.80%|100%|0|309|2.47 → 3.56|
|Half re-paired plus shuffle|14.71%|100%|0|5,626|2.47 → 2.67|
|Tiny coefficient rotation|99.99969%|99.99969%|3.47|0|2.48 → 3.39|
|Larger coefficient rotation|2.45%|2.45%|2,005|0|2.50 → 3.40|
|Archived VQC-012 values, shuffled|24.54%|64.61%|94|189|2.46 → 3.81|
|Angles rescaled by .73|95.29%|100%|0|0|2.46 → 3.41|

These are equal-weight means across 32 seeds with two randomized warm timing repetitions. The same, new-grid and archived-state cases repeat underlying data. No independent population inference follows. Fresh positional retention ranged from 6.07% to 45.59%. The archived update loses the optimum on 50 pair rows even after alignment. Tiny perturbations hide one optimum per trial on average despite nearly perfect aggregate retention. Synthetic shifts rotate columns across distinct initial pairs by 10⁻⁷ or .02 radians. No result establishes numerical feasibility of a new circuit.

## Economics on the archived update

|Arm|Received bytes|Current actions avoided|Revalidation CPU ms|Total warm CPU ms|Retention|
|---|---:|---:|---:|---:|---:|
|A0 enumerate|0|0|0|2.46|100%|
|A1 bit mask|1,463|10,524|.010|.70|24.54%|
|A2 mask with IDs|1,644|10,524|.104|.80|64.61%|
|A3 exact pair state|39,084|189|1.022|3.81|100%|
|A4 explanatory bounds|1,330,764|395|.840|3.46|100%|
|A5 conditional reconsideration|1,644|2,097|.574|2.99|100%|
|A6 historical reconstruction|1,142,101|190|2.473|5.30|100%|

A3 requires an exact digest match on oriented pair values plus the semantic keys. This assumes a shared objective, precision, coordinate convention, trusted data and implementation. A4 transmits the original vectors and the two rotated L1 lengths. For each length subtract the L1 perturbation bound from the original length and clamp at zero. For the first rotated column the bound is |cos θ| · ‖Δx‖₁ + |sin θ| · ‖Δy‖₁. Swap coefficients for the second. Skip only when the two squared lower bounds together exceed the current zero cost by 1e−12. A5 uses the current unrotated signs as dual witnesses. For example, |sign(x) · (cos θ x + sin θ y)| lower-bounds the first rotated L1 norm. Uncertain cases return to full scoring. A6 re-evaluates 11,700 historical actions and takes cached values only for exact matches. A6 avoided calls include reused successes. They are never counted as exclusions. A3–A6 matched the optimal gain with no incorrect exclusions in the sample. Floating arithmetic and the tolerance prevent a formal universal guarantee.

The 181-byte ID header pays for 65 one-byte rank names, 36 column names and ten float64 angles. All arms already have current inputs, decoding code, semantics and array dimensions. Packet bytes exclude that installation, human work, authentication and transport. A5 and A2 receive identical packets but use different installed computations. Packet creation includes computing historical losses when needed. Warm processing includes current input gathering, unpacking, validation, actual search and selection. The offline assessor and acquisition of the earlier coefficients are outside it. The [summary](summary.csv) reports first use with one serialization, validation, search, wall time and average calls. The checks column counts valid candidate bound tests for A4/A5, pair fingerprints for A3 and historical scores for A6. Vectorized arithmetic can still run on unmatched slots. Check counts are not interchangeable CPU units.

**Decision rule for this implementation.** Keep the mask local to its original coefficient version. If an equivalent layout reuses exact pair data, check the state before trusting exclusions. A3 saved .77 ms per shuffled use but cost about 2.96 ms to create, so roughly four such uses amortize that one measured creation. With a new pairing or evidence of drift, price a fresh vectorized scan first. Neither certificate beat the scan on the archived update despite reducing calls.

## Competition allocation

Frozen [fusion](../VQC-012/receipts/center.full.json) and [chemistry](../VQC-012/receipts/refit.full.json) remain at 389,878.331 and 2,954,024,816.686. VQC-012 local and VQC-013 evidence manifests passed. No candidate, new optimization sweep, submission or DQI evaluation. Attribution and [MIT license](../VQC-012/LICENSE) remain with the original implementation.

[Scenario estimates](allocation.csv) use historical CPU prices, not probabilities of discovery. The conditional aggregate remains 1.822239 with neutral third ratio. Cutting one task cost by 5% or 20% lifts that projection by .03142 or .14071. With success chance p and fallback to the holder the expected lift is p times the conditional gain.

- **Fusion.** Investigate phase accumulation without a full polynomial result register only if resource estimates beat 370,384 at admissible precision. Four batches priced as the VQC-011 sweep plus eight range checks, one integration repair and one VQC-012 finalist verification cost about 971 CPU seconds. The one-to-sixteen batch range is 634–2,321 seconds. At fixed 145 wires and 2,457 raw gates even free rotation synthesis caps savings at 8.62%. The 20% scenario needs changed arithmetic or width.
- **Chemistry.** A joint orbital and factor representation needs to alter the stored angles while meeting both error gates. Twelve batches priced as the VQC-011 grid plus VQC-013 refit, one packaging step and a finalist verification cost about 779 CPU seconds. The one-to-forty-eight batch range is 111–2,964 seconds. At unchanged 742 wires and normalization, a 5% improvement requires removing at least 4,111 total Toffolis. Prior single-basis compression saved only 1,178 estimated gates and failed accuracy.

At equal benefit, the central chemistry scenario beats fusion per CPU second only if its success probability exceeds about 80% of fusion's. No defensible probabilities were estimated. These scenarios exclude new algorithm engineering, additional circuit synthesis, accelerator training, researcher time and prices. Those may dominate. Do not fund repeated incremental sweeps on these results alone.

## Reproduction

Run `bash VQC-014/replay.sh` from the workspace root using the pinned local environment. The original [study](study.py) packet binaries and 3,584 records are local under .local/vqc14. The replay regenerates all binary packets, reruns the historical diagnostic, checks deterministic fields and reconstructs [allocation assumptions](allocation.py). Timing measurements vary.
