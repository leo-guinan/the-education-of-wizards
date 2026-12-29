# OND-018 · The economics of arbitration

**Context helped the system find the right specialist. The feedback policy determined whether it could find the next one.** After expertise rotated, a system learning only from the selected observer reached the new specialist on less than 0.5% of final cases. Seeing outcomes for all seven restored correct assignment above 92%. This large gap depends on the simulation's sharp specialization and stale initial estimates.

[Protocol](protocol.md) · [Capability accounting](METHOD.md) · [Paired intervals](effects.csv) · [Arm ledger](arms.csv) · [Secondary controls](controls.csv)

## Independent historical audit

The [replay](audit/log) matched OND-017 tables, histories and panels. A separate [calculation](audit/independent.py) reconstructed [24 contrasts](audit/check.csv) and [234 utilities](audit/reconciliation.csv). The first attempt encountered a tie in incomplete feedback. Computing normalized benefits and harms separately reproduced the archived floating-point ordering. Historical verdicts stand. [Factor estimates](audit/factors.csv) distinguish declared lineage from empirical excess failure. [Controls](audit/controls.csv) cross released, absent, truncated and full labels with acquisition, arbitration, one or two probes and free through triple fees.

The [threshold sweep](audit/threshold.csv) reproduces the key qualification. At 90% agreement noisy shared readings gave .50 balanced accuracy versus 1 for intervention. At 75% both reached 1. In complementary networks simple disagreement earned .584/.595 versus .528/.515 for conditional selection and .530/.526 for a single accuracy leader. These rankings motivated the new controls.

## Frozen results

64 independent panels per block, paired environments, 128 initial and 384 evaluation events. Descriptive panel bootstrap intervals use 1,000 draws. Both block estimates met each criterion. Results are generator-specific and share cases across hypotheses.

| Test | 18001 | 18002 | Threshold |
|---|---:|---:|---:|
| H1 accuracy gain over global leader |.167|.170|.06|
| H2 capture gain over majority |.290|.305|.05|
| H3 specialists' global accuracy deficit |.179|.183|.10|
| H3 lift from admitting specialists |.178|.180|.06|
| H4 utility gain over mixed third vote |.826|.838|.05|
| H5 warning audit gain per event |.358|.359|.03|
| H6 frozen accuracy loss after rotation |.510|.495|.15|
| H7 late online accuracy gain |.467|.488|.15|
| H7 late correct specialist assignment |.925|.932|.65|
| H8 selected-feedback route utility gain |.064|.053|.01|

The first run stopped on a confidence-array indexing error after five block-one contrasts. Its partial tables and code are retained locally. Only indexing was fixed before rerunning the same seeds. A subsequent audit header correction changed no results. The timestamped freeze covers criteria, not a sealed implementation.

## What the network actually used

A0 picks the historical leader. A1 votes. A2 weights by deliberately uninformative confidence. A3 flips when two peers dissent. A4 switches if a dissenter historically repaired more than .13 of all cases. A5 picks the highest smoothed historical context accuracy. A6 falls back to the global leader on declared common exposure. A7 buys a diagnostic on disagreements or warned unanimity. A8 routes using selected feedback in stable and rotated panels, with frozen fallback elsewhere. A9 centralized replay matched A5 exactly. A10 only measures available opportunity. Extra rows isolate one-report costs and matched replay. Prices model processing, not measured CPU.

Three generalists have accuracy .82/.78/.76. Four specialists are .985 in one context and .48 elsewhere. Their slot order is shuffled. Context labels are public and role assignments hidden. In stable panels a correct answer was always available in the observed sample. A5 captured .980/.979 of available corrections while harmful overrides occurred on .015/.015 of all events. Majority captured .690/.674 and harmed .062/.065. A3 captured over .99 but harmed .552/.559. An exploratory five-point margin on a context-qualified challenger restored accuracy to .974/.975 against A5's .981/.981. Most of the gain survives a simple rule.

Capture uses successful decisions on incumbent failures with at least one correct peer. For external checks this counts coincident correct answers, not proof of which source caused the change. Rejected opportunities and universal failures rescued externally are separate. In twin worlds all visible reports and operational decisions match while truth reverses. No allowed observation selects the right world. Hindsight requires privileged outcomes.

## Which question pays?

[Disagreement cases](questions.csv) compare the first two designated generalists with common initial access. An extra fresh vote achieved .771/.760 accuracy. A copied vote only repeats the first answer. The diagnostic uses a .035 channel when marked applicable and otherwise a .12 independent check. Utility .756/.763 barely exceeded always checking independently at .755/.752. Its large H4 margin reflects instrument quality and the copied comparator. The premise arm assumes an .84 reliable answer from an assumption review. The exploratory controls explicitly compare reporting opposite premises with and without a trusted premise log. This is an authored information advantage.

[Unanimity audits](audit.csv) found about 76% of unanimous answers wrong under the common shock. The warning is supplied and informative by design. Against the same number of randomly selected unanimous cases, targeting gained .084/.085 utility. Checking every unanimous case earned another .028/.022 over targeting. In stable conditions warning audits lost about .002.

## Feedback and economic limits

[Online estimates](online.csv) update only observed cells with .85 retention and symmetric pseudocounts. At case 193 every specialty rotates. In the final 96 cases selected-only accuracy was .774/.769 versus .969/.971 with full labels. One random extra observer on 25% of cases restored only .005/.014 assignment at about .005 additional report cost per event. Paid random labels on selected reports recovered zero assignment. Intervention on disagreement between slots 0 and 1 reached .642/.649. Sixteen additional cases of delay still allowed .921/.915 late assignment. Never receiving labels left assignment at zero. These are unequal observation budgets. Selected feedback favors previously chosen slots and leaves stale estimates untouched. Selection gaps in controls compare selected versus all-slot accuracy, not an unbiased causal estimate.

[Self-assessment](self.csv) treats a local estimate ≥.88 as a competence claim. Correct delegation means declining outside the designated specialty. Generalists have no designated specialty. Rolling claims from obsolete specialists persisted on .084/.089 of their first 64 post-change opportunities. Even late, new specialists deferred on .413/.425 of appropriate cases. Full updates cost .014 per case. Direct frozen routing saves .120 per event mechanically by skipping six purchases. In stable conditions it beats adaptive routing, which loses some accuracy updating from selected feedback. H8 supports a purchase saving, not a superior reasoning procedure.

Run `bash OND-018/audit/replay.sh` and `bash OND-018/replay.sh` from the workspace root. The latter checks the protocol digest and reproduces ten panels and all central tables. Arrays index panel, event and observer where applicable. EPI-005 remains untouched. The prior development projection remains available without live integration. No training or EPI evaluation.
