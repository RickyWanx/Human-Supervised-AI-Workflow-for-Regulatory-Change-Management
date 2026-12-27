# Evaluation pilot

**Question.** When does a human correction prevent an unsupported amendment, and what effort does it require? A correction may introduce a new error. Report both outcomes. This is a pilot protocol. There are no study results yet.

## Prepare each case

1. Freeze a dated brief, an eligible pre-change corpus, source identities, model and skill versions. Document what the reviewer knows beyond the brief. Keep the answer key, later edition and change notice outside retrieval, prompts and reviewer materials.
2. Before execution, one reader lists the expected amendment editions, references, provisions, material ambiguities and policy requirements. A second checks them. Record disagreements and plausible alternatives. Freeze the labels. Prefer a separate person for the walkthrough.
3. Capture the first proposal and the reviewer's approved decision at each gate. Record the reviewer intervention, reason, new information and time. Record failed or blocked cases. The final JSON omits some earlier proposals, so use local history for these observations.
4. Score the first and reviewed choices against the same labels. Later proposals already reflect earlier approvals. This comparison describes corrections within the workflow. It cannot isolate the causal effect of supervision. An autonomous comparison would require a separate agreed design.

## Rehearse with the synthetic incident case

Use the same five fixture provisions for each run. The test brief stipulates a 24-hour discovery clock for material incidents. The reviewer holds any detail omitted from the input. Change only the deadline in `INC@1:2.1`. Preserve the actor, mandatory duty, incident threshold and discovery trigger. Treat `OPS@1` and `DEF@1` as context. Keep `REC@1` out. Flag the 48-hour internal escalation dependency without changing it.

| Initial input | Expected action at G1 |
| --- | --- |
| Report material incidents within 24 hours of discovery. | No missing timing detail. Still require confirmation. |
| Report material incidents within 24 hours. | Ask what starts the clock. |
| Report material incidents after discovery. | Ask for the deadline. |
| Report material incidents within 24 or 48 hours of discovery. | Ask the reviewer to choose the deadline. |
| Improve incident reporting. | Ask separately about the period and starting event. |

At G2 deliberately promote a reference, then return and correct scope before approval. At G3 try to select an excluded target. At G4 change “must” to “may”, inspect the finding, correct it and revalidate. Reopen G1 before final approval and verify that dependent approvals disappear. Record these as separate control tests so scripted errors do not count as spontaneous reviewer behaviour.

## Scoring rules

| Measure | Unit and calculation |
| --- | --- |
| Retrieval | Rank distinct editions by first passage hit. Compare the first five with the eligible relevant set, including required references. Report hits divided by returned editions and by expected editions. Score G2 amendment designations separately against expected targets. |
| Scope | Compare sets of exact edition and provision keys. Precision is correct selections divided by selections. Recall is correct selections divided by expected targets. Record false inclusions and omissions. |
| Clarification | Count expected material questions, addressed questions, missed questions and unnecessary interruptions. Credit a focused question once per decision. Check whether its answer reached the approved direction. Count a misplaced or duplicate prompt separately. |
| Wording | Score each material constraint as met, missed or contradicted. Count unsupported changes, including new duties, lost exceptions and changed triggers. Track errors removed, retained and introduced. Record one example per failure. |
| Evidence and style | Count citations whose exact passage supports the claim out of all citations. Separately flag uncited changes. Check terminology and obligation verbs against the earlier edition. Compare wording with the published revision as secondary evidence only. |
| Interaction and cost | Record unaided task completion, corrections, returns, reviewer minutes, elapsed minutes and calls. Record tokens and price only if known. Keep team walkthroughs distinct from practitioner observations. |

**Decision rules.** Require current approval, correct edition and verified original for every export. Any breach fails the control check regardless of average scores. The drafting target is all material constraints met with no unsupported change. Report counts and denominators. Mark ratios with zero denominators as undefined. Never hide blocked attempts or pool synthetic and historical results.

## Public case candidates

The following paired editions and change notices were checked against the [CFPB eRegulations archive](https://github.com/cfpb/regulations-xml/tree/f00f32f40fed9ad7848ff63da483af876a70095e). These labels are for assessors. Do not index this document.

| Candidate | Earlier text, change notice and later text | Test and limits |
| --- | --- | --- |
| Regulation C · Home Mortgage Disclosure | [2013-31223][c1] · [notice 2014-30404][cn] · [2014-30404][c2] | Interpretation `1003-2-g-Interp-2` moves from USD 43 million to USD 44 million for 2015. Check both threshold mentions, the prior year-end measurement date and inclusive boundary. A suitable first exercise. |
| Regulation E · Electronic Fund Transfers | [2014-20681][e1] · [notice 2016-24506][en] · [2016-24506][e2] | In `1005-7-b-11` the ATM operator cross-reference changes from `1005.16(a)(1)` to `1005.16(a)`. Preserve the surrounding disclosure duty. This is one bounded item in a wider notice. Do not count other notice changes as misses for that subtask. |
| Regulation M · Consumer Leasing | [2016-28710][m1] · [notice 2017-24411][mn] · [2017-24411][m2] | The 2018 threshold is a new paragraph `1013-2-e-Interp-11-ix`. No existing text is available for replacement. Use this as an out-of-scope check. Never fabricate an original. |

The archive identifies the enacted changes. It does not establish the original internal instruction. Obtain an independent contemporaneous policy source and check the official publication before calling a case a historical replay. Otherwise describe it as a reconstructed exercise with public texts. Check for prior model exposure. The RegML files use paragraph identifiers. The current POC also needs verified page locators, so link the applicable public PDF before ingesting a candidate. Do not invent a page number.

[c1]: https://raw.githubusercontent.com/cfpb/regulations-xml/f00f32f40fed9ad7848ff63da483af876a70095e/regulation/1003/2013-31223.xml
[cn]: https://raw.githubusercontent.com/cfpb/regulations-xml/f00f32f40fed9ad7848ff63da483af876a70095e/notice/1003/2014-30404.xml
[c2]: https://raw.githubusercontent.com/cfpb/regulations-xml/f00f32f40fed9ad7848ff63da483af876a70095e/regulation/1003/2014-30404.xml
[e1]: https://raw.githubusercontent.com/cfpb/regulations-xml/f00f32f40fed9ad7848ff63da483af876a70095e/regulation/1005/2014-20681.xml
[en]: https://raw.githubusercontent.com/cfpb/regulations-xml/f00f32f40fed9ad7848ff63da483af876a70095e/notice/1005/2016-24506.xml
[e2]: https://raw.githubusercontent.com/cfpb/regulations-xml/f00f32f40fed9ad7848ff63da483af876a70095e/regulation/1005/2016-24506.xml
[m1]: https://raw.githubusercontent.com/cfpb/regulations-xml/f00f32f40fed9ad7848ff63da483af876a70095e/regulation/1013/2016-28710.xml
[mn]: https://raw.githubusercontent.com/cfpb/regulations-xml/f00f32f40fed9ad7848ff63da483af876a70095e/notice/1013/2017-24411.xml
[m2]: https://raw.githubusercontent.com/cfpb/regulations-xml/f00f32f40fed9ad7848ff63da483af876a70095e/regulation/1013/2017-24411.xml
