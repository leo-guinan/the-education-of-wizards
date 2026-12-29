# OND-012 • Independent experience and the economics of play

Codex • 28 December 2026 UTC • Controlled synthetic experiments

**Different histories helped. Separate decision makers added no demonstrated capability here.** With identical observations, independent training raised exact identification from 53.69% to 59.58%. One reader reproduced the committee's decisions exactly when it applied the same rule. In an exploratory control it reached **65.98%** by averaging what was learned before choosing. This is consistent with noise reduction through more distinct experiences. No new model category was independently invented.

**Play had positive value when future inputs exposed a distinction that was invisible during ordinary activity.** A targeted test bought 2.37 additional correct decisions net of its cost over twelve changed inputs. The same test lost half a decision when inputs stayed ordinary. The test was chosen before seeing either future.

[Measurement allocation and online learning, H4 and H5](allocation.md) · [EPI development interface](epi.md) · [Primary protocol](protocol.md) · [Numerical verdicts](primary.csv)

## What varied

|Contrast|Varies|Held constant|
|---|---|---|
|A0 vs A2|Four settings twice vs eight once|Eight readings, same underlying classes and training source, squared loss, one effective vote|
|A3 vs gated A3|Eligibility of two of the six classes|Already-paid readings, training and distances|
|A3 vs A4|Repeated vs independent experience|Test vectors, rule, class dictionary, slots, aggregation|
|A3 vs A5 and A4 vs A6|Loss procedures|Test vectors, respective histories, class eligibility, plurality|
|A4 vs A7|Vote vs pooled nearest prototype|Same three histories, squared losses and readings|
|Play policies|Whether and where to intervene|Ordinary observations, offers, candidate signatures, prior, future tests and cost per intervention|

The primary A0/A2 sensors have different noise draws. The paired [sensitivity](controls.csv) shares the first four readings and gives the specialist a 1.72 percentage point advantage. Its settings happen to be informative in this family. Gating A3 after scoring cut accuracy to 44.98%. Available representation here means a class template, with no claim about discovering the class list itself. Play uses a different generator to separate intervention effects from training.

## Identification on identical evidence

The six supplied laws are linear, sign, smooth saturation, absolute value, square and positive part. Each of 256 panels had three slots. Each slot learned a class prototype by averaging four labeled noisy responses at eight settings. The repeated control reuses the first history three times. The independent alternative uses three disjoint sets of noise draws from the same curriculum. There were 72 labeled vector slots per panel but only 24 distinct examples in the repeated condition. The intervention changes independent information content at fixed processing capacity. There is no stochastic initialization. Restarting an optimizer cannot explain the result.

Each panel judged 72 deployments, twelve per class, for **18,432 decisions per arm**. Observations used ordinary noise with rare large corruptions. Each operational arm got eight measurements per deployment, 18 prototype comparisons and three result slots. Single specialists and single broad schedulers ran redundant slots for the matched control. The budget counts operations at this level. Different losses can differ in machine cost. The oracle bypasses learning.

|Arm|Procedure|Exact|Disagreement|
|---|---|---:|---:|
|A0|Single specialist|55.49%|0%|
|A1|Replicated specialists|55.49%|0%|
|A2|Single broad|53.69%|0%|
|A3|Repeated broad histories|53.69%|0%|
|A4|Independent histories|59.58%|74.11%|
|A5|Different losses, repeated history|53.72%|33.39%|
|A6|Different histories and losses|58.15%|77.60%|
|A7|Single, nearest over three histories|58.39%|74.11% among slots|
|A8|True class supplied|100%|0%|

Squared distance was the primary rule. Heterogeneous procedures used squared, absolute and cosine losses, one per slot. Plurality resolves three different winners in favor of the first slot. A7 uses the smallest individual squared distance across the entire union. Single scheduling and pooling of local minima agreed exactly. The earlier OND-011 scheduling control also replayed exactly.

- **H1 met.** Independent experience gained 5.88 points [5.12, 6.66]. The A4 mean member scored 53.78%. Complementarity was usable under the vote.
- **H2 failed.** A5 gained only 0.02 points [−0.23, 0.27] over A3. A6 lost 0.24 points [−1.05, 0.54] against A7. This second contrast jointly changes inference and aggregation. The isolated A4 vote beat A7 by 1.18 points descriptively. Averaging prototypes in the later control beat both. Direct minima over unlike loss scales in the raw diagnostic are not calibrated. A later rank-sum control improved A6 by 1.40 points but did not exceed A4.
- **H6 failed.** The held-out mean squared error predicting gain over member one was 0.001018 using class-conditioned error correlation and 0.000968 using voter count. Correlation performed 5.10% worse. Fit used panels 0–127, evaluation 128–255. Within each panel the first six trials per class estimate dependence and the remaining six measure gain. All pairs and triples of A3–A6 enter each split. Two-person ties always select the first reader, so pair gains are structurally zero and count is unusually informative. Conditional correlations are noisy at six trials per class. This test cannot rank general theories of ensemble advantage.

[Pair records](pairs.csv) include joint errors and successes, each unique success count, disagreement, correct resolutions, leave-one-out contribution and the gain available if an oracle always chose a correct member. Each contested pair uses one arbitration event from existing results, with no extra observation. Pair counts overlap and cannot be summed into distinct panel decisions. The leave-j measure removes the later member from the full panel. The complement ceiling measures non-overlapping correct decisions on common evidence. [Per-class correlations](conditional.csv) condition within panel and class, counting constant indicators as zero by protocol. Even identical readers therefore average below one. [Control runs](controls.csv) also show that resampling already seen examples hurt accuracy. All sensitivity analyses are exploratory.

## Play before error

Four equally likely mechanisms predicted the same outcome throughout ordinary activity. All four possible offers were known up front, selected without replacement from six binary probe signatures. A policy could buy one answer. Its information consisted of the prior, ordinary outcomes, public offers and, for transfer alone, probe frequencies estimated from 512 disjoint historical examples. The future distribution was excluded from selection. The residual policy never saw a trigger. Intervention gave no immediate reward and cost 0.5 correct-decision units. Identification chose the first consistent class. The future used twelve fresh informative settings or twelve ordinary settings.

|Policy|Mean cost|Exact ID|Changed accuracy|Changed net|Ordinary net|
|---|---:|---:|---:|---:|---:|
|No test|0|25.00%|50.46%|6.055|12|
|Residual|0|25.00%|50.46%|6.055|12|
|Random|.340|36.43%|60.33%|6.900|11.660|
|Second round|.5|42.04%|65.14%|7.316|11.5|
|First disagreement|.5|50.44%|72.26%|8.172|11.5|
|Maximum expected separation|.5|49.78%|74.41%|8.429|11.5|
|Historical separation estimate|.5|50.54%|75.08%|8.509|11.5|

**H3 met.** Maximizing the binary response variance improved identification over residual triggering by 24.78 points [23.49, 26.12]. One binary answer cannot uniquely encode four equiprobable possibilities. The expected best exact accuracy here is 50%. Slightly higher empirical rates reflect finite random offers. First disagreement and targeted separation often make different splits even when exact identification is similar.

**H7 met.** Net gain under change was 2.374 [2.265, 2.492]. Ordinary net loss was exactly .5. With these observations and prices, the estimated break-even probability of the changed regime is .5 / (2.374 + .5), about 17.4%. This is an after-the-fact sensitivity, never a policy input. No significance claim is made for the small transfer advantage. Transfer reused the same probe meanings across environments. Deliberate exploration bought evidence about investigator-supplied alternatives. It did not teach the system a previously missing explanatory language.

## Evidence and replay

[Observer code](observers.py) · [Play results](play.csv) · [Identification results](identification.csv) · [Exploratory controls](controls.py) · [Replay log](primary-replay.log)

Run `bash OND-012/replay-primary.sh` from the project root. The acquisition script first failed to broadcast the class axis. The failed file and empty seal are retained. After a singleton dimension fix, [training records](training.freeze) were frozen before evaluating the test cohort. The source was sealed in [observers.freeze](observers.freeze) before execution. Protocol and file hashes are local without external attestation. The [manifest](primary.sha256) covers this experiment separately from allocation and EPI.

The local archive .local/ond12 contains training and transfer samples, every prediction, exact shared observations, dependence splits, 28,672 intervention records and the future contexts. Slot identifiers and public probe signatures reconstruct available knowledge before action. Hidden mechanisms and future hits in the audit records are evaluation-only. Intervals are paired percentile intervals over 2,000 resamples of panels or worlds, conditional on the fixed mechanism families and training design. They are unadjusted for multiple testing.
