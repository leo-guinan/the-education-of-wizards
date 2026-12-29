# OND-014 prospective protocol • Codex
28 Dec 2026 UTC. OND-013 and 013B are development evidence only. Fresh synthetic seeds 14001 onward. No EPI data. Frozen before generation. No global minimality claims.

## Transfer
16 independent panels, two sites, four classes, three coordinates. Unequal sample means transmitted in site-local encoding. Two tasks, pooled and site-conditioned. Environments stable and changed. Four inventories, novice, format-trained, site-trained and outdated (obsolete label mapping and version). Each panel has 64 evaluation and 64 separate calibration events per task/environment. Error is wrong class or incorrect defer decision. Expired, untrusted or out-of-scope queries must defer. Reference is the full decoder including applicability gate. Primary tolerance .02 absolute excess empirical error, no lower bound on exact agreement. Also report zero disagreement minima and pooled calibration to fresh performance.

Exhaustively evaluate each of 4,096 subsets of 12 typed fields including a combined conversion alternative. Minimize transmitted field bytes under fixed schema, keeping ties. Independently verify optimum by increasing-cost enumeration and alternate set inclusion search. Compare singleton-greedy and pair-lookahead fits. Report essentials across minimizers, excess costs, complementarity, stale or misleading fields. Compare architectures A0–A9 on matched queries. A3 selects by calibration only. A4 requests missing fields in groups using known installed inventory and task, paying two request bytes per group. A5 uses local labeled observations to infer a mapping. A6 adds applicability checks to standard metadata. A7 fits on fresh local examples. A8 uses complete raw rows, counts and procedure. A9 uses retrospective minima. Byte counts exclude fixed transport headers unless itemized. Resource estimates use explicit model assumptions, timing separately.

## Decision criteria
- H1 novice pooled stable. At most one third of full context bytes restores at least 80% of the accuracy gap from payload-only to full. Require gap ≥.10. Select best eligible on calibration and evaluate fresh.
- H2 mean minimum field bytes differ by ≥4 between novice and site-trained across four task/environments on evaluation. Also report calibration transfer.
- H3 on changed novice events, one pair of fields at empty background has individual absolute accuracy effects ≤.02 each and joint improvement ≥.05 in either task. Report all pairs to expose selection.
- H4 A6 vs A2 on changed workloads reduces unconditional invalid actions by ≥.10 and sacrifices ≤.02 accuracy on valid events.
- H5 A4 including requests saves ≥15% mean context traffic against A1 with accuracy loss ≤.02, uniform mixture of recipient, task, environment.
- H6 fixed K, fixed trained decoder, changing only the label convention reduces valid accuracy by ≥.15. Refresh must restore within .02.
- H7 in the factorial simulation with identical eventual results, mean deadline-valid local processing success exceeds raw central success by ≥.05 at tight deadlines. Require perfect agreement under unlimited resources.

## Timing
Full two-level factorial across arrival interval (2,20 ms), bandwidth (32,512 bytes/ms), one-way latency (1,8 ms), central and local service rates independently (8,128 operations/ms), deadline (8,60 ms), drift (none or mean lifetime 20 ms), context recovery (cached or round trip). Three staggered sites, 128 events per cell. Shared event streams across strategies. Queue raw centralization, distributed partial sums, transmitted means and hybrid cached summaries. Preserve counterfactual inputs across all treatments. Measure staleness and deadline failures separately. Modeled timings and workloads are not physical network measurements.

All seven criteria describe these fixed tests only. Shared draws and searched subsets preclude independent-replication claims. Preserve failures and report exploratory variants separately.
