# OND-013 • What crosses the wire?

28 December 2026 UTC • Synthetic primary study. OND-013B is separate.

**A recipient recovered every decision from the same examples, conventions and procedures.** The advantage of transmission was a smaller message and less work at the receiving end. When signed coordinate conventions were discarded, the same raw observations lost 54.60 percentage points of value. A 24-byte description of the missing conventions restored all of it. These experiments establish no irreducible need to experience the examples locally.

[Protocol](protocol.md) · [Effects](effects.csv) · [Strategies and timing](strategies.csv) · [Replay checks](audit.txt) · [Recovery curves](recovery.csv)

## What was inherited

The OND-012 cohort was used only for [development](development.txt). For each class, let site i observe nᵢ examples with mean μᵢ. The weighted mean Σ nᵢ μᵢ / Σ nᵢ equals the sum of all examples divided by their total count, by substitution. Equal counts permit simple averaging. Under a shared coordinate system, label convention, distance and tie rule, equal prototypes determine equal decisions. Floating-point implementations can disagree near ties.

The old 4/4/4 history reproduced **65.97765%** by either method. For histories of 1/3/4 examples per class the two methods scored 61.7730%, agreeing on all 18,432 decisions. Ignoring sample counts changed 20.96% of decisions. Maximum component discrepancies were below 7 × 10⁻¹⁶ in both weighted checks.

## Fresh tests

The [protocol digest](protocol.freeze) precedes the [acquisition digest](acquisition.freeze). Each of 512 panels had three sites. Linear tests include 72 ordinary and 72 impulsive-noise deployments per panel. Rule tests include 128 ordinary and 128 biased-bit deployments. Future inputs were unavailable during training. Shifted inputs still use the same underlying laws. All figures below use ordinary inputs unless labeled.

|Registered contrast|Result|Paired 95% interval|Interpretation|
|---|---:|---:|---|
|H1 pooled unique vs replicated rows|+14.70 pp|13.95 to 15.46|Same 72 processed rows, 72 vs 24 distinct|
|H2 distributed means vs limited central reads|+19.74 pp|18.93 to 20.58|Recipient allowed 18 rows of 72, upstream work extra|
|H3 distinct vs shared feature priors|+9.65 pp|8.21 to 11.10|Same independent histories and feature count, different coverage|
|H4 means vs all rows|100% agreement|Exact in cohort|25% of float64 bytes|
|H5 aligned means vs stripped raw|+54.60 pp|53.55 to 55.67|Identical underlying examples, missing convention key|
|H6 means vs final votes|+8.16 pp|7.61 to 8.68|Averaging before voting helped only under these conditions|
|H7 distinct predictive rules from independent histories|+1.078|1.025 to 1.131|Out of three useful signed interactions|

All met their specified criteria. H2 is a processor placement effect. The distributed receiver read 18 prototype vectors while the raw receiver could read just 18 training vectors. The distributed senders first processed 72 vectors. **Equal processing removed that advantage.** H5 disappears when the raw recipient receives the mapping. Intervals resample panels 2,000 times without multiplicity correction. One generator per family provides weak evidence for extrapolation.

## Linear transmission

|Strategy|Ordinary|Shifted|Bytes per panel|Modeled transfer ms|
|---|---:|---:|---:|---:|
|A0 repeated history|58.34%|54.19%|4,608|5.608|
|A1 all raw|73.04%|66.69%|4,608|5.608|
|A2 plurality|64.88%|59.94%|432|1.432|
|A3 summed negative distances|69.73%|64.12%|20,736|21.736|
|A4 averaged prototypes|73.04%|66.69%|1,152|2.152|
|A5 route by site|58.23%|54.11%|1,152|2.152|
|A6 all context and raw|73.04%|66.69%|4,608|5.608|
|A7 centrally replayed local means|73.04%|66.69%|4,608|5.608|
|A8 signed 8-bit means|73.01%|66.72%|144|1.144|
|A9 privileged labels|100%|100%|144|1.144|

Labels and shapes follow a fixed schema. Reusable packets cover any number of queries. Vote, distance and oracle packets cover the 144 specified queries only, with the queries already shared. The same 1,152 bytes transported 18 raw examples at 53.30% or 18 site means at 73.04%. At a common 1.5 ms transfer deadline A2 and A8 fit, A4 and A1 miss. At 2.2 ms A4 and the 18-row raw control fit. At 6 ms full raw fits. These deadlines use one message per panel at 1 MB/s and 1 ms startup. They omit computation. They are distinct from the observed batched memory-copy times. Communication and transfer deadlines are mechanically related under a single fixed link.

A0 repeated the same 24 examples three times. Processing them once gave identical decisions. Three repetitions of centralized inference on independent rows also left answers unchanged. A central replay using all site metadata and each procedure matched A2–A5 and A8 across all 221,184 deployments per strategy. No stochastic optimizer was used. Summed squared distances add a class-dependent dispersion term to the distance from the mean. An initial diagnostic incorrectly expected equality for A3, failed and was preserved at .local/ond13/partial.py. The corrected check compares A3 with its actual procedure. No criterion changed.

Scrambled frames assign a random signed permutation to each site. Both unaligned means and stripped raw scored 18.44%. A4 inversion took about 1.01 CPU microseconds per panel on the batched run. A6 carried 4,632 bytes. In the local specialization world each site instead has a persistent offset for each class. Averaging across sites scored 77.19%. Routing with the site ID preserved distinctions and reached **96.69%**. A central learner given site IDs matched exactly. A6 uses a global prototype even when more information is available. The [extended central replay](audit.py) uses the full local routing procedure.

## Procedural knowledge and limits

Three unknown signed pair products jointly determine a majority. The vocabulary contains twelve disjoint pair products. Sites learn a coordinate index and direction using 24 labeled rows each. Distinct priors divide the vocabulary into three groups known to contain one relevant interaction apiece. Shared priors search the same first group. Every site scores four products per row. Distinct priors reached **82.13%** versus 72.48% with shared priors. An exploratory replicated-data control with the distinct priors reached 81.87%. Most of this benefit is compatible with the supplied partition. The experiment does not isolate a more general ability to interpret evidence.

The six-byte rule message carries three local indices and signs. Shared group offsets are essential. Applying all indices as group-zero coordinates reduced accuracy to 59.53%. A central replay from 1,800 raw bytes scored identically to the correctly aligned six-byte procedure. Sending 768 individual decisions and voting also matched exactly. A one-rule centralized model scored 74.86%. A stronger central search over all 72 rows for each group reached 97.70% with three times the feature evaluations in an exploratory check.

When all sites searched all twelve products with one slot each, independent experience yielded 1.969 distinct useful signed rules on average, versus 0.891 for replicated experience. [Rule counts](useful.csv) use hidden truth only for evaluation. This constructs new conjunctions of supplied bit indices, signs and voting primitives. The pair list and global majority structure were supplied. No unsupplied explanatory family emerged.

## Transfer, verification and recovery

- Raw packets support retraining and auditing individual examples. They need the site map and procedure to replay decisions. Means permit exact rescoring here but discard dispersion and individual evidence. Quantization discards precision. Check conventions, sample counts and saturation before pooling.
- Votes permit inspection of disagreement on specific queries. Distances also preserve relative margins. Neither supports arbitrary future queries without extra assumptions. Rules expose the selected interaction and direction, losing supporting rows and alternative scores. Replay requires the shared coordinate dictionary and decision rule.
- Each transfer round-trips a fixed binary payload with a digest comparison. This checks byte integrity, without validating semantics. Timings in strategies.csv are batched per-panel microseconds. Copy uses elapsed time, other fields CPU. Fit includes sender-side inference for votes and scores. Apply includes recipient reconstruction and inference. Frame conversion is a subset of fit for sender-aligned means. [Alignment](alignment.csv) times only coordinate conversion. Inputs, packet schemas, executable delivery, authentication material and training effort before this experiment are outside the byte totals.
- The first fresh-learning grid point reaching the inherited accuracy minus one percentage point was 12 examples per class (72 total) for linear means. The same threshold held with scrambled histories and canonical recipient examples. Without local history, generic recipient learning stayed below 52% in the site-dependent test through 32 examples per class. A separate site-aware recipient reached A5's threshold with 72 local examples. For procedural transfer, an uninherited learner using the known group priors on all its own rows reached the target at 32 total examples. That control changes processing per example. These are sampled grid crossings, not minimum necessary experience.

Run `bash OND-013/replay.sh` from the workspace root. [Replay](replay.log) includes simulated acquisition, matched non-timing summaries and byte comparisons of choices and acquisition files. Application to OND-013B is intentionally separate. No EPI access.
