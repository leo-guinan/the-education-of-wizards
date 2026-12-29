# VQC-018 · Who benefits when an improvement becomes visible?

Immediate disclosure of a portable design cut modeled network expenditure from 1,740.25 to 1,420.21 units over 256 batches, **18.39%**. The origin paid .20 extra while other members gained 320.25. Private invention is the baseline, so the origin already enjoys its own invention in both cases. A modeled transfer of .20 would neutralize that extra expense. No transfers occurred.

[Design](protocol.md) · [Results](summary.csv) · [Capability comparison](../OND-018/METHOD.md)

Two blocks of 192 networks each use eight independent discovery clocks per network and paired VQC-017 price draws. One unit is expected incumbent work per member batch. Only the first design is shared. Seven avoided duplicate discoveries saved 84 units, execution saved 242.46 and disclosure, monitoring and verification cost 6.42. All seven peers saw the portable offer immediately and adopted next batch. The two blocks saved 322.75 and 317.34 units.

| Net units avoided per network | Portable | Incompatible | Obsolete | Misleading | Mixed |
|---|---:|---:|---:|---:|---:|
| Immediate |320.05|148.08|−14.70|−10.78|−12.71|
| Conditional |320.03|153.24|−14.71|−10.79|−7.55|
| Independent benchmarking |251.31|100.94|−41.07|−35.78|−39.21|
| Unchecked |324.26|151.09|−10.48|−8.51|−10.51|

Portable gains were 265.63 periodic, 306.52 certified, 294.96 on demand and 307.62 via registry. Immediate registry access raised that to 320.19. Filtering known incompatibilities reduced verification from 7.10 to 2.04. The tagged control has the same tags and tests every offer. Certification tests the origin environment only. Misleading claims caused seven incorrect unchecked installations versus .64 with a local test. Cheap rollback sometimes made unchecked adoption cheaper despite more errors.

The largest adverse effect is structural. A temporary port active on a member's single invention date can suppress its later local improvement. Black-box benchmarking assumes executable access without disclosure and can even install a noisy pre-discovery alternative. Its visibility clock starts at discovery. Wrong installations count next-batch expected disadvantage. No functionality failures are simulated. Delay means condition on observation or adoption, with censored alternatives also supplied. Validation is embedded, never added twice. Break-even discovery price holds schedules fixed.

Run `bash VQC-018/replay.sh` and `python3 VQC-018/check.py`. All 21,120 network accounts reconciled. These are modeled savings with no publication, competition execution, submission or DQI activity.
