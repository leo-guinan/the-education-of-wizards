# VQC-012 • Architectural distance

28 December 2026 UTC. [Prospective taxonomy and historical classifications](design.md) · [Frozen digest](design.freeze) · [Measured jobs](receipts/times.jsonl) · [Score reconciliation](receipts/check.json)

Both new local holders passed. The discovery process was researcher-directed. No submission or DQI work.

|Holder|VQC-011|VQC-012|Saving|Official default shots|
|---|---:|---:|---:|---:|
|[Fusion](receipts/center.full.json)|391,136.81|389,878.33|0.322%|200,540,928|
|[Chemistry](receipts/refit.full.json)|2,954,671,705.10|2,954,024,816.69|0.0219%|254,464|

## Chemistry

The new solution keeps all nine lookup circuits byte-identical. It accesses 3,976 rows of 75 words each. Of 82,204 Toffolis, 71,910 are lookup (87.48%) and 10,294 are preparation and rotations. At 742 wires, lowering effective normalization from 48.4409194 to 48.4303139 explains the entire gain. We used 1,200 extra rounds of seeded column-pair rotations with smaller angular steps. This preserves the represented Gram matrices up to floating error.

[Screen ledger](receipts/grid.jsonl) crosses the factor alternatives with two lookup schedules. Batch nine costs 18.09 lookup Toffolis per row across both passes. Sample batch eight uses 79,480 or 19.99 per row, saving 12 wires but increasing the new price to a projected 3.174 billion. Batch comparisons include different arithmetic. Reduced-table lookup charges extrapolate the same overhead per circuit, so they remain conditional. For invalid numerical rows the official score is infinite, stored as null.

|Representation|Rows|Lookup estimate|Outside|Width|Error 1|Error 2|
|---|---:|---:|---:|---:|---:|---:|
|Refined 12 bits|3976|71910|10294|742|.004253|.019152|
|11 bits rounded|3976|71910|9994|733|.221139|.051856|
|One basis removed per rank|3911|70740|10286|742|.275333|.077026|
|One rank removed|3916|70830|10213|741|.138201|.030421|

Removal used minimum squared coefficient mass, holding the native offset for basis deletion. Rescaling retained weights and offsets to restore coefficient Frobenius norm reduced second errors to .076237 and .029937 respectively. Neither came close to preserving both margins. Only 0.000848 of second-body slack remains to the .020 gate. The old errors were preserved within 1e-10. Gap 3.969734 exceeds 3.914898, and Λ 297.407 exceeds 49. Fewer addresses need a coordinated factor and orbital refit under these tests. This is no lower bound on address count.

[Independent numerical recomputation](receipts/refit.audit.json) used VQC-011's direct tensor reconstruction and checked the cost within .001. [Symbolic restoration](receipts/refit.bit.json) and [word recovery](receipts/refit.words.json) passed. Reference loading and numerical libraries remain shared.

## Fusion

The [MIT implementation](https://github.com/MaricelPS/verifiable-quantum-compilation/tree/23cbf3b0ce340474866a2cd66faa0ca5ec6c8639) supplied the polynomial, table builder and integer model. See [license](LICENSE) and [source digests](../VQC-010/plan.freeze). VQC-010 supplied bounded shifts. Locally, [center.py](center.py) searched nine integer intercept offsets per segment and maximized minimum absolute phase slack over each segment's actual inputs. The 256 offsets are [recorded](receipts/center.build.json). Global minimum slack rose from 30,367,993 to 111,669,209 units of 2⁻⁶⁴ turns. Worst tolerance usage fell from .95176 to .82411. The 145 wires, 2,457 raw Toffolis, 33 general rotations and depth 1,246 stayed fixed. Looser synthesis precision cut the score. [Independent phase arithmetic](receipts/center.phase.json) checked one shared-simulator trajectory per valid input. Official defaults sample additional measurement branches. Neither exhausts all random histories.

The separate direct phase table would eliminate polynomial evaluation. Even its assumed unary traversal alone costs at least 22 × 3,133,450 = 68,935,900 before rotations. The current fixed-width, fixed-arithmetic family has a floor of 356,265 before rotation costs. Both statements depend on the chosen architectures. No D4 reformulation was tested.

## Economics

|Class and attempt|Unchanged components|Prior success|Verified reduction|Measured discovery or screen CPU seconds|Integration|Verification CPU seconds|
|---|---:|---:|---:|---:|---|---:|
|D0 fusion intercepts|5/6|.45|.322%|1.54|included in build|519.29|
|D0 chemistry refinement|5/6|.75|.0219%|shared grid|.037 s|50.71|
|D1 sample batch|4/6|.01|none|shared pricing|existing circuits|no finalist|
|D2 row removal|2/6|.04|none|2.55 for four metric calls|screened out|no finalist|
|D2 rounding|3/6|.01|none|.68 metric call|screened out|no finalist|
|D3 direct table|2/6|0|none|analytical|screened out|no finalist|

Chemistry grid total 13.95 CPU seconds includes reference loading, search and all metric calls. Rows are nested, not additive. Labor, transferred development effort and physical execution are unmeasured. Heterogeneous tests, correlated components, prior selection and a single analytical D3 rejection preclude estimating a general probability law. Historical architecture gains remain development observations.

Run `bash VQC-012/replay.sh fresh12` with an unused sibling name. Requires pinned historical local dependencies. Promoted artifacts in .local/vqc12 are center.kmb and refit/. Run local.sha256 checks there. Source and receipt manifest paths refer to workspace root.
