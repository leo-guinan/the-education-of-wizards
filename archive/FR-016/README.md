# FR-016 | The confidently mistaken listener

Asking what could invalidate a claim improved supported decisions in this scripted test. **It did not reliably identify when the reader itself was wrong.** At full coverage the invalidation procedure made 11 errors with confidence of at least 80%, compared with six for random checking. No human results exist.

## Five archived reversals

The old reader still makes all five errors. We replayed every subset of eight cards in the old retrieval order for each selected failure. These 1,280 correlated counterfactuals describe the old rule, not a sample of independent readers. A minimal set produces an error with no smaller erroneous subset. Multiple errors can mask one another.

| FR-015 ID | Confidence before → after | Wrong subsets | What changed |
|---|---|---:|---|
| 7 | .740 → .899 | 128 | Pending approval overrode a supported count. The older draft was irrelevant. Removing authority alone restores the answer. |
| 9 | .860 → .807 | 192 | An unresolved transcription and an unrelated earlier file limitation independently suppress a supported statement about retakes. Neither disputes the expenditure. |
| 13 | .860 → .825 | 128 | An undocumented listen-through triggered uncertainty about reuse despite the initial quotation. Removing authority restores the answer. |
| 17 | .490 → .920 | 96 | Either scope or authority bypasses the rule that withholds release claims. Lexical overlap with a board entry then drives affirmation despite the distinction between a reported export and release. Removing history restores uncertainty. |
| 18 | .740 → .916 | 176 | A caveat about automation suppresses the documented role. Without that caveat, the reader can still treat a role description containing “contradictions” as a refutation when the contrary card is present. |

None introduces a substantive contradiction to the keyed verdict. Time and revision mismatches coexist with scope errors in 7 and 9. There is no evidence here that updating to a newer truth caused a reversal. Authority acts as a categorical shortcut or an unrelated uncertainty cue. The full set retains decisive material in all five cases, yet the global text rules can override it even when the lead is decisive (18). The confidence rule adds .04 per opened record before capping, independent of relevance. On these selected errors three confidences rose and two fell. The original correct answers in 7 and 18 lacked sufficient proof, and 17 began as a precautionary hold. See diagnostics.csv for complete subset counts and single removals.

## Fresh scripted evaluation

A separate author created 12 related pairs of fictional briefs covering weak correct testimony, persuasive mistakes, shared errors, minority authority, obsolete history, accurate quotations with misleading scope, unresolved claims and irrelevant additions. The reader and scorer were hashed before brief access. Predictions were sealed before scoring. The writer supplied lineage, dates and source classifications. No reader learned these. All seven procedures share a lexical interpretation rule and one seeded draw per case where applicable. This tests procedures within one reader. Independently authored labels have not had a second adjudication.

| Procedure | Supported / 12 | Supported / 18 | Supported / 24 | Correct / 24 | Checks at 24 | Repairs / harms |
|---|---:|---:|---:|---:|---:|---:|
| Initial | 1 | 1 | 1 | 8 | 0 | 0 / 0 |
| Self-assessment | 1 | 1 | 1 | 8 | 0 | 0 / 0 |
| Low confidence | 2 | 2 | 2 | 8 | 2 | 0 / 0 |
| Random | 7 | 7 | 8 | 9 | 48 | 1 / 0 |
| Different origins | 5 | 9 | 10 | 10 | 47 | 2 / 0 |
| Seek disagreement | 5 | 8 | 9 | 10 | 48 | 3 / 1 |
| Seek invalidator | 6 | 9 | 13 | 13 | 48 | 5 / 0 |

Each column ranks cases separately by procedure confidence. Coverage counts verdicts including warranted uncertainty. Cases can differ between procedures at partial coverage. The primary 18-case gain over random is two for different origins and invalidation, one for dissent. All three meet the descriptive promise criterion, yet random wins at 12. Costs count openings, excluding metadata processing. Partial-coverage costs in summary.csv count retained cases only. Ranking used the full run.

Correctness plus access to a sufficient bundle can overstate actual reasoning. In a post hoc stricter audit requiring the selected lead alone to suffice, full-coverage invalidation falls to 9 and random to 5. That audit penalizes necessary multi-record reasoning. The invalidator got all eight affirmatives but just two negatives and three unresolved cases right. The trigger opened records on only one case. Case 17 requires four cards, so no two-check policy can earn support there. Dissent uses catalogue cues and may never find actual disagreement. Invalidation also prioritizes apparent authority and recency. A follow-up should isolate those cues and vary seeds before attributing a gain to asking why.

## Offline Mathlete Combine pilot

Open [the private challenge](../.local/fr16/challenge.html) locally. It draws two pairs without replacement, shuffles direction except for the four-record case, randomizes menu order, and assigns one of two invalidation prompts to each round without replacement. The first decision records verdict, confidence, evidence and invalidator before the spending choice. The revision records confidence, reasoning and recognition. The related item shows all cards, so transfer measures application with evidence supplied. It cannot isolate learning from additional access or estimate a no-prompt effect. The answer key is excluded from the page.

Save any voluntary responses privately under .local/fr16. Run python3 -B FR-016/grade.py followed by the local response path. Review the evidence and explanations manually against the private key. Award one point per updated or transfer decision with the right verdict and reasoning citing an adequate bundle in the correct scope. Give equal credit for sound retention and correction. Track recognition separately by checking whether the participant correctly identified a flaw or justified a sound method. Treat initial answers as baselines. The script only tests verdicts and evidence availability.

Run sh FR-016/replay.sh from the desk root with the private FR-015 and FR-016 inputs. Rebuild the page with python3 -B FR-016/human.py. The offline Playwright test in smoke.py passed at 375 px including two checks, refusal, transfer, private download and scoring. Scripted responses were discarded. No outreach or release.
