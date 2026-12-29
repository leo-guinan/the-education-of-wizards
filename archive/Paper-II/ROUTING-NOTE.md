# Editorial evidence note for the closing passage

The proposed prose uses only OND-018. Retain this distinction in methods and captions. The selected-only comparison illustrates the question that follows the registered test.

**Preregistered H7.** In the rotated environment, the [protocol](../OND-018/protocol.md) compares full-feedback online routing to the frozen context leader over the last 96 cases. Accuracy gains were 46.74 and 48.84 percentage points, above the 15-point margin. Full-feedback routing also assigned 92.53% and 93.20% of those decisions to the designated specialist, above the 65% floor. Accuracy and assignment are different endpoints. See the [paired estimates](../OND-018/effects.csv).

**Descriptive comparison.** In those same windows, online updating on the selected observer alone assigned 0.42% and 0.49% to the new specialist. Its accuracy was 77.39% and 76.86%. Full feedback reached 96.86% and 97.10% accuracy. The large assignment contrast is not the registered H7 effect. Each block contains 64 simulated panels and 6,144 late decisions. The two policies obtain different numbers of reports and outcomes. The selected-only policy is also distinct from the random extra-observation arm. [Archived online rows](../OND-018/online.csv) use epoch 288. H8 addresses utility in stable conditions.

**Timing.** In [the archived implementation](../OND-018/study.py), case j is scored, the route for j+1 is chosen, and only then is the label for j assimilated. A nominally immediate result can first affect j+2. The delayed arm first uses it at j+18. The frozen comparator retains the historical ranking throughout. No later experimental contrast is required for this correction.

The editor is a hypothetical example. These simulations do not estimate the prevalence of overlooked human talent. The ending poses an open question about learning. [Release scope](SCOPE.md) and [audit note](AUDIT-NOTE.md) remain in force.
