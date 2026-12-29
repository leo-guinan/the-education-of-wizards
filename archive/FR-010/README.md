# FR-010 • The editorial observer

The strongest blind route found sufficient documents for 20 of 21 answerable briefs. Its chosen passages contained all required anchors for only **9 of 21**. It also declared every brief ready, including all three for which the archive lacked adequate support. Identifying a likely source, surfacing the right evidence and recognizing when to stop are separate decisions.

## What failed in development

The eight answerable VQC-009 briefs were development material. The replay reproduced prior selections. [Pilot diagnoses](pilot.csv) give every failed bundle and the ranks of each missed source across four turns. Four failures lost a companion source, two generated weak questions, two followed the wrong interpretation, two omitted one side of a revision and two lost a source during ranking. In pilot 6 a relevant record moved from second to 27th, then fifth and 17th as feedback redirected the search. In pilot 5 generic style material crowded out comparative evidence across all three routes. Naming mismatches and alternative editorial expectations remain plausible. None was isolated as a metadata defect or uniquely attributable to an ambiguous brief. These are primary diagnoses based on traces, without causal identification.

## Fresh blind test

A separate agent authored 24 briefs and a source-and-claim rubric. Nine allowed multiple bundles. The selector was frozen before prompt exposure, the key before predictions and the scorer before execution. The isolated process received only 77 historical document texts and titles plus prompts. The same agent family and archive informed both sides. This tests fresh briefs within a familiar archive. No independent human panel participated. The explicit-requirements control supplied the first correct bundle and answerability from the key. Actual human requirement elicitation remains unmeasured.

| Route | Documents /21 | Passages /21 | Mean claim recall | Correct readiness /24 | Unsupported | Mean folders | Query CPU ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| Literal |18|7|88%|18|6|2.63|24.5|
| Latent semantic |17|7|83%|18|6|2.38|22.3|
| Iterative questions |17|8|86%|17|7|2.75|27.9|
| Four independent readings |18|8|88%|18|6|2.92|144.3|
| Contrast |20|9|95%|20|4|2.08|25.6|
| Combined |18|8|88%|18|6|2.46|240.8|
| Explicit key proxy |21|21|100%|24|0|1.08|unknown|
| Full review with key |21|21|100%|24|0|9.00|unknown|

Each blind arm selected 96 records across 24 prompts, four per prompt. All 576 selections had source IDs and validated hashes. The two controls expose whole documents. Only the semantic route abstained on a negative case, brief 22. Readiness tests a binary factual claim about document support. Claim recall measures the best acceptable bundle covered in those documents. No prose answers, creative quality, casting decisions or underlying events were certified. Exact anchor matching can miss adequate paraphrases. Folder count approximates source dispersion. The four readings use hand-authored lenses with independent searches, so model diversity was never manipulated. Contrast proposes candidates for contradiction review without determining truth.

CPU totals exclude shared preprocessing of 107.4 ms, process setup, scoring, authoring and human review. Logical bytes and unique records appear in [summary](summary.csv). Single-run CPU comparisons are descriptive. Human time, energy and financial costs remain unknown. The paired 95% resampling range for contrast versus semantic completeness was 0 to +28.6 percentage points around +14.3. Shared source families and one rubric limit inference.

## Why the stronger route helped

In the [post hoc ablation](sensitivity.csv), contrast reached 13, 17, 19 and 20 complete briefs with one through four documents. Passage coverage reached 6, 8, 9 and 9. Removing the related-title bonus alone preserved 20. Removing date and status cues alone left 18. Removing both left 19. With the title bonus present, date and status cues recovered briefs 1 and 4. With neither bonus, the underlying blend already recovered brief 4. The entire gap against semantic search cannot be credited to detecting contradictions. The combined vote lost both 1 and 4. All six routes missed the joint requirement in brief 2, a default template and evidence of departures. A useful follow-up would ask for a counterexample whenever a default is presented as universal, then require a cited passage for each side before declaring readiness.

## Disagreement worth preserving

Bundle numbers below are zero-based in the private rubric. Document coverage permits a reading without establishing that an editor would choose it.

* **Brief 6** permits an episode-level savings story (0) and a deteriorating platform activity story (1 or 2). Only contrast recovered all three paths. Every other blind route could support the second story alone. These measures can move in opposite directions.
* **Brief 15** permits a repeatable cost argument or an artistic freedom argument. All blind routes supported both at document level. Which one leads depends on the audience.
* **Brief 17** admits a thematic comic hook or a quantitative production hook. All six found sources for each. An editorial tie-break would require a commissioned aim.
* **Brief 7** has two paths to evidence of changed viewing status. Neither licenses a claim of casting permission. Multiple documentary routes need not imply multiple valid conclusions.

These are defensible alternatives from one independently produced rubric. No inter-editor agreement statistic is available. The local review retains each brief, rationale, candidate source metadata, selected passages, alternatives and matched indices. Historical statements retain their original evidentiary limits. No release, public export or broadcast occurred.

## Reproduction

Run `bash FR-010/replay.sh` from the workspace with the original local environment and private archive. The script checks seals and creates a new private replay, comparing outcomes, summaries, paired intervals and exploratory ablation exactly. Timings vary. The initial replay matched all three preregistered result files. See [protocol](protocol.md), [per-brief outcomes](outcomes.csv), [paired comparisons](paired.csv) and [timings](timings.csv). Original raw evidence stays under `.local/fr10/`, including `review.json`, `gold.json` and `predictions.json`. Timestamps and hashes are local records without external attestation.
