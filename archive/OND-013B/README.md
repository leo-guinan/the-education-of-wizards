# OND-013B • When does a gratuitous observation pay?

Separate generator and protocol from OND-013. No EPI inputs. [Protocol](protocol.md) · [Code](play.py) · [Decision-time information](plans.json) · [Complete surface](surface.csv) · [Price thresholds](fees.csv)

**The observation that recovered a hidden channel was a poor choice for ordinary ambiguity.** At a 50% chance of change, a fee worth half a correct decision and 12 future decisions, random testing of two unfamiliar channels gained 2.49 net decisions when c became decisive, but lost 0.53 on the familiar pair. In the stable environment, an intervention could identify the mechanism and still buy no useful decision.

|Unary learner, net correct decisions above passive|Known ambiguity|Hidden interaction|Unfamiliar channel|Stable|
|---|---:|---:|---:|---:|
|Passive or residual|0|0|0|0|
|Random|+.275|−.535|+1.021|−.500|
|Disagreement|+1.035|−.516|−.500|−.500|
|Novelty|−.529|−.491|+2.485|−.500|
|Expected gain, primary floating tie|+1.035|−.516|−.500|−.500|

## What the observer could know

Each of 2,048 episodes per family had ordinary contexts 0000 and 1110 with outcomes 0 and 1. No residual arose. All policies knew these facts, the same grammar and eight available probes. None received the family or realized future. A separate random stream generated the true function and both future paths before any probe. Known and stable worlds used a or b. Interaction worlds used a XOR d, b XOR d, a AND b or a OR b. Channel worlds used c, with future contexts that separated c from a and b. Ordinary and changed paths coincide in the stable control. No intervention supplied a direct reward or future labels.

A unary learner initially has three compatible functions. The construction procedure enumerates pairwise AND, OR and XOR over four supplied primitives, retaining 15 hypotheses including unary terms. The prediction is a per-input majority of surviving functions with first survivor breaking ties. Disagreement maximizes output variance. Novelty draws between isolated c and d probes using a supplied unfamiliarity convention. Random samples all offers. Expected gain assumes uniform compatible terms and uniform future inputs after change. These assumptions differ from some evaluation mixtures.

On the interaction family, constructed disagreement raised shifted accuracy from 62.54% to 68.90%. At the primary price it lost .118 decisions over 12 but gained .985 over 48. Exact truth-table recovery was zero. Generating a finite grammar and selecting from it falls short of inventing new primitives. For the unary learner, recovered identification in the known pair depends on which tied probe comes first. Its result is specific to that order.

## Repricing and numerical sensitivity

For every row, net advantage equals gain_intercept + p × gain_slope − probes × fee. Thus the table covers every probability from zero to one and every nonnegative price for each measured horizon. Use the sign in fees.csv before interpreting a crossing. Thresholds outside [0,1] are unattainable. The unary disagreement policy breaks even at 16.3% change under known ambiguity with fee .5 and horizon 12. No positive fee pays in the stable control. Intercepts and slopes are paired Monte Carlo estimates. They describe this generator only.

The expected gain arm used a fixed planning forecast. In exact arithmetic the best unary test has expected gain 1/12 per changed decision. At .5 × 12 the value exactly equals the .5 fee. Floating arithmetic selected intervention. Under strict refusal at equality its gains and losses collapse to zero advantage across the four families at this setting. The compound model valued its best probe at .375 and declined. [Post-primary sensitivity](decision.csv) recomputes the decision under both tie rules, five planning probabilities and every cost and horizon. The maximizing probe matches disagreement for both grammars. See [independent prediction rescore](sensitivity.py).

Run play.py with a new output directory and sensitivity.py with that same directory. Raw decisions and paired future paths are under .local/ond13b/run. No results imply general benefits of unstructured exploration.
