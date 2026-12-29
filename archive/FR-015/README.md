# FR-015 • The listener challenge

28 December 2026 UTC • Future Radio • Private simulation

**The reader flagged all 16 incomplete statements but chose a relevant first question on only six.** Its targeted routine reached nine correct judgments across 18 cases. Only five included a complete supporting bundle. Giving this same reader every detail produced six correct judgments. Its mean confidence rose from .712 to .881 despite overturning five correct answers.

[Private human challenge](../.local/fr15/challenge.html) · [Design](protocol.md) · [All conditions](summary.csv) · [Case outcomes](outcomes.csv) · [Question diagnostics](questions.csv)

## How the challenge worked

A separate agent wrote 18 fresh historical statements, eight context cards each, an evidence key and nine related pairs. Six answers each were supported, contradicted or unresolved. The briefs include sufficient and insufficient statements, superseded history, plausible falsehoods, scope, audience, authority and indeterminate outcomes. The private registry records 39 literal source anchors and archived file hashes for the paraphrases. The same agent wrote prompts, cards and key. Sixteen cases admitted multiple bundles including a redundant alternative. The cohort is intentionally balanced, clustered and too small for broad claims about listener behavior.

I froze the reader and scoring rules before accessing the cohort. The agent authors share a model family and the prompt schema. The rule-based simulation received statements and selected card text. Its predictions and all isolated-card responses were sealed before opening the key. A8 alone used the key to select a smallest-card-count sufficient packet with byte tie breaking. The private records preserve initial readings, supporting text, alternatives that might change the answer, first questions, requests, revised readings, confidence, citations and applicability. This is a study of reader procedures. No people participated.

## Results

|Simulation|Right /18|Proof available|Right with proof|Lead passage sufficient and right|Corrected / damaged|Mean final confidence|Cards|
|---|---:|---:|---:|---:|---:|---:|---:|
|A0 Statement only|5|2|2|2|0 / 0|.712|0|
|A1 Complete|6|18|6|5|6 / 5|.881|144|
|A2 Source and date|5|2|2|2|0 / 0|.572|36|
|A3 Low confidence|7|4|4|4|2 / 0|.743|9|
|A4 Contradiction search|5|11|3|1|1 / 1|.652|54|
|A5 Alternative scope, audience and history|7|12|5|5|4 / 2|.630|54|
|A6 Recipient-directed|9|12|5|4|5 / 1|.677|48|
|A7 Human-generated questions|Pending|—|—|—|—|—|—|
|A8 Smallest sufficient packet|10|18|10|10|5 / 0|.599|17|

The shared initial reader defaults to belief except on flagged claims and treats direct quotes or source markers as evidence. This shortcut matched the two sufficient statements and flagged all others. It cannot independently establish sufficiency. A3 responded to low confidence on only three briefs. A6 stopped on the two source-marked cases and ranked the other requests lexically. The invalidating condition named a keyed field on 10/18, common to all because the forecast preceded selection. A4 searches three predefined channels, without independent external corroboration. A5 tests alternative frames by requesting relevant cards, without generating a new causal theory.

The post-primary question check credits a first request if its field occurs in an accepted bundle. Four A6 first requests were sufficient on their own. Three of its five corrections came with falling confidence. The complete reader became more confident while wrong on ten briefs. The reader gives lexical uncertainty and contradiction cues broad influence across cards. Its confidence is a heuristic, and its response to contextual complexity offers no evidence that humans are harmed by more information. A8 tests evidence selection only. It leaves interpretation fallible.

### Transfer and explanation limits

A fresh reader got the same first field on a paired unfamiliar statement. A6 reached six correct decisions, with complete support on two, versus five correct without that field and seven using the partner's own first choice. This transfers an inquiry category only. Paired cases share sources and each serves in both directions. There is no independent human transfer estimate.

Correctness compares the three-way answer to the key. Proof available requires a complete accepted set even for an unresolved judgment. The lead passage proxy tests whether the single cited rationale suffices for the correct judgment. It undercounts explanations that require combining passages. Missing-evidence recognition and invalidator matches are syntactic proxies. Simulated explanations do not establish comprehension. Applicability is a simple scope or withholding tag derived from the judgment. No autonomous publication decision follows.

## Private human participation

Open [challenge.html](../.local/fr15/challenge.html) locally. The offline page randomly draws two primary claims from different pairs. Each first reading asks for an interpretation, confidence, supporting evidence, possible invalidator, original question and desired evidence. The first impression locks before any list appears. Check any number of fields or none, explain the revised answer and limits, rate the question, then judge the related claim without new evidence. Timing includes pauses. Save JSON privately at completion. Unsaved responses disappear on reload. The page embeds source material for offline use but omits all gold verdicts and scoring. Prior study pages remain untouched.

A7 remains empty. For future human review, preserve verbatim questions separately. Have two reviewers first score whether the wording names a specific missing fact and a checkable source or disconfirming observation. Then compare actual requests to accepted bundles, record avoidable requests, latency, self-rating, revised correctness and partner performance. Retain disagreement and permit independently defensible alternatives. A reader declining evidence can still make an appropriate decision.

Run `bash FR-015/replay.sh` to verify the cohort and reproduce every prediction, score and study page. The first browser launch was blocked by the sandbox. A separately authorized offline Chromium test at 375 pixels completed both request and decline paths and discarded the temporary synthetic download. No outreach or publication occurred.
