# FR-013 • When to ask

**A failed search does not establish that evidence is missing from the archive.** All eight missing FR-012 keyed anchors were present internally. In the separate fictional experiment, specific prompts recovered all 24 source-only records. Without receiving an answer those same prompts recovered none. The six archive-only records required search.

## Retrospective diagnosis

A second agent located the exact archival passages against the prior key, source IDs, offsets and hashes. Six missing anchors came from documents absent from the relevant claim's retrieved set. Two were in the right document outside the selected windows, both in brief 9. One support judgment in 9 was semantically defensible from a differently worded excerpt. Preserve the original literal miss. The companion version claim still lacked clear contrary evidence.

[Claim register](diagnosis.csv) includes missing supporting anchors in 9, 12, 14 and 25 and contrary anchors in 1, 9, 24 and 25. The 18 unknown obligations remain indeterminate about whether external proof exists. Brief 24 lacked a contrary passage and independent confirmation. An approval pending at one point does not decide whether approval later occurred. No independent basis established that an unobserved record never existed. The private review file retains exact offsets, evidence and provenance. This was a key-visible audit.

## Controlled source

[Protocol](protocol.md) · [Reader](reader.py) · [Summaries](summary.csv) · [Cases](outcomes.csv) · [Source strata](bykind.csv)

A separate agent authored 48 fictional cases and a deterministic source. The source and reader were sealed before evaluating prompts. The source author knew the agreed interface. The reader author knew the matching concept. The same agent family authored both. The source chooses among fixed filing notes, clarification requests, factual records and limitations. It has no access to the grading key. Every response was checked against the stored per-case strings. This is procedural separation in one workspace, without an access-control guarantee.

Questions were sealed before replies, replies before scoring. The source author supplied the adjudicator questions, exclusively to that comparison. Of 48 claims, 18 had unambiguous evidence at the source, six required a version, six could be settled by more archive search, nine had unavailable information and nine exceeded source authority. The test measures availability of proof in active evidence, without testing a downstream editor's interpretation or publication behavior. Literal matching is sensitive to wording.

|Method|Full proofs|Narrower excerpts|Total modeled net value|
|---|---:|---:|---:|
|Additional archive retrieval|6|0|4.08|
|Generic prompt|0|0|−6.24|
|Specific prompt quoting the claim|24|0|17.76|
|Artifact request|15|0|8.76|
|Adjudicator question|24|0|17.76|
|Narrow to archived excerpt|0|36|13.92|
|Classify then route|24|0|17.76|
|Abstain|0|0|0|

- **H1 met.** On source-only cases the paired recovery difference was 24/24 versus 0/24. With replies withheld, generating specific prompts cost .48 units across all 48, yielding no new proof. The additional modeled value of receiving replies was 18.24 after source charges. A generic request retrieved a nondiagnostic note by construction.
- **H2 met under this matcher.** Artifact requests generated independently of the source author gained 15/48 over generic questions. They omitted version identifiers and missed all six collision cases plus three ordinary cases. One reader author wrote both question templates. This measures specificity under a supplied matching convention and cannot establish an advantage of separate minds.
- **H3 met as an extractive proxy.** Retaining the existing excerpt preserved 36/36 eligible narrower anchors at .01 per case versus .13 for prompting and reply. The excerpt already contained the wording. No creative rewriting or human judgment of usefulness was evaluated. With a narrower item valued above .507 of a full proof, this fallback overtakes specific prompting at these prices and prevalences.
- **H4 failed.** No visible wording triggered a different route. Classification gained zero utility. The test cannot estimate how a competent missing-evidence classifier would perform.
- **H5 inconclusive.** Neither frozen cap of 32 or 128 words truncated any record. A [post-test sweep](sensitivity.csv) retained 24 specific proofs at 15 words, 16 at 14, four at 13 and none at 12. At 15 words 44 packets were truncated. The latest reply was always first, so this measures the template's placement of the decisive sentence. The question and claim were excluded from the cap.

The policy charges and .4 narrower credit are assumptions. The first run used approximately 44 ms CPU to prepare questions, 39 ms for replies and 48 ms for scoring including process startup. Real waiting, source effort and human time remain unknown. These designed cases do not establish an empirical prevalence or general stopping rule. Compare expected marginal proof value net of acquisition cost against the best local fallback. A source without the right authority cannot substitute for a missing approval.

## Human study and replay

[Open the private four-brief study](../.local/fr13/editor.html). Each session samples four distinct FR-012 briefs uniformly without replacement and randomizes excerpt order. Record confidence, readiness, citations, missing evidence and an independently written next question. Elapsed time includes pauses. Choose Save private responses at the end and keep the JSON local. The study has no submission endpoint. It reads the original prompt and masked excerpt inputs only. Human questions have their own fields, with no supplied questions or verdicts shown. Existing masked packets remain unchanged. No human observations were collected. A synthetic offline browser test exercised all four decisions and the download, then discarded its test output.

Run `bash FR-013/replay.sh` from the project root with local inputs available. The isolated replay byte-matched the questions, transcripts, outcomes, sensitivity, diagnosis and study HTML. The source and transcript seals are local digests, without external attestation. No outreach, release or broadcast occurred.
