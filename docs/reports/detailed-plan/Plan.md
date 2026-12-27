# Human-Supervised AI Workflow for Regulatory Change Management

Detailed Project Plan

The University of Hong Kong

| Full name | Student number |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |

Supervisor · Professor Chow

Submission deadline · 30 December 2026, 11:59 pm Hong Kong time

## Executive Summary

A request to accelerate incident reporting can support several defensible amendments. A shorter deadline may give a regulator earlier warning while leaving institutions less time to verify facts. A drafting system can retrieve the current rule and still choose the wrong trade-off. This project will examine whether reviewers can use a staged AI workflow to expose such choices, confine revisions to approved provisions and trace the proposed wording back to evidence. The team will deliver a working prototype and a case-based assessment of its accuracy, limitations and review effort.

## 1. Project Overview

### 1.1 Background and Problem Statement

Regulatory change management connects a policy instruction to a set of edits across documents that may differ in authority, edition and purpose. A reviewer must distinguish an obligation from a definition or an operational dependency. A change to one deadline can make a related procedure impractical even when both provisions remain grammatically clear.

The US Consumer Financial Protection Bureau’s eRegulations project illustrated automated parsing, access to interpretations and comparisons between editions [1, 2]. Prospective drafting poses a further question. How can a compliance officer or regulator identify choices that the text cannot settle before they become obligations? The team will trace one public change from policy notice to amended rule and compare it with documented practice to identify decisions existing tools support and those that still require clarification.

In a question-answering study, background information helped users catch errors but also increased confidence in incorrect judgements [3]. To examine this risk in drafting, the design makes corrections observable at each decision.

### 1.2 Project Objectives

The project aims to elicit material policy choices through focused questions and link each proposed edit to an approved provision, rationale and source edition. It will measure which unsupported changes reviewers catch, which they introduce and how much effort review requires. The central contribution is a testable account of when human judgement changes the draft and which evidence supports that intervention.

### 1.3 Project Scope

The prototype will accept a written policy instruction and a small collection of public or synthetic source documents. Reviewers will approve direction, scope, individual amendments and wording through plain-language controls and side-by-side evidence views. Outputs will comprise affected provisions in clean and redline form and a structured decision record. The study excludes binding regulatory decisions, independent impact assessments, production deployment and full-document reconstruction. Intake of consultation papers and preliminary drafts as attachments is future work.

## 2. Proposed Approach

### 2.1 Proposed Methodology

The team will develop and refine the workflow through short cycles of case preparation, review and error analysis. Each case will specify the instruction, eligible editions and a decision that may depend on institutional preferences. A reviewer will test whether the proposed interpretation reflects stakeholder needs, risk appetite and implementation constraints. These may be absent from the sources.

For example, “report within 24 hours” leaves the starting event open. The system should ask whether time runs from discovery or confirmation. The reviewer can reject, combine or revise options. If a missing fact changes who must act, what they must do or when, the proposed rule is to pause until the reviewer resolves it. Conflicting evidence should prompt a question about which source governs. A missing authoritative original blocks drafting.

Clarification research highlights the difficulty of comparing systems across different tasks [4]. The pilot will pair clear and ambiguous versions of each instruction. Holding the task fixed, the team will vary the question prompt and compare the materiality rule with a rule that flags any missing detail. A numerical confidence cut-off would require evidence of calibration. The pilot will measure missed ambiguities and unnecessary interruptions.

### 2.2 Proposed System Architecture

Five specialised AI roles interpret the instruction, discover documents, plan amendments, draft and validate. Each can propose actions. Only the reviewer can approve them. A web interface presents evidence and proposed actions. A workflow controller records decisions and determines which step may run next. Reviewers may edit proposals or return them with reasons. A wording edit requires fresh validation and approval.

![Four human decisions and the evidence used at each stage](workflow.png)

*Figure 1. Each approval authorises the next step. Reopening a decision retires its dependent approvals.*

Corpus search finds candidate documents. Scoped search retrieves passages from approved editions. Exact lookup supplies the complete provision for editing. Only editions marked for amendment may supply targets. References provide context. Excluded editions leave the working set. The local prototype saves cases, pauses at four gates and exports approved extracts. Its sources are synthetic. Resolving original provisions reliably from public documents remains an integration task.

### 2.3 Evaluation Plan

The team will pilot the scoring rules on one case and aim for three to five further small cases. For a historical case, the team will seek a public policy instruction, the preceding editions and an identifiable published revision. Only material available before the change will enter retrieval and drafting. The later text will be held back for assessment. If an instruction cannot be reconstructed independently, the team will use a labelled synthetic case and report its results separately. A public revision may already be familiar to a model.

Before each run, one team member will list the affected documents, provisions, policy constraints and expected clarifications. A second will check those labels and record disputed items. The team will freeze these labels, then score proposals before and after review. Citation quality warrants a separate check from fluency [5].

*Table 1. Proposed measures for each case*

| Question | Measurement and interpretation |
| --- | --- |
| Did the system find the right material? | For the first five distinct editions, divide relevant hits by editions returned (precision) and by relevant editions expected (recall). Repeat for the full proposed provision set. Report missed and surplus items. |
| Did it ask at the right time? | Count flagged material ambiguities, missed ambiguities and needless questions on clear tasks. Check whether the answer changed the approved direction. |
| Is the wording defensible? | Check actor, action, timing, exceptions and defined terms against the case brief. Count unsupported obligations and verify each citation against the cited passage. Rate terminology and house style against examples. Use word overlap with the published revision as a secondary check, allowing equivalent phrasing. |
| What did review cost? | Ask a second reader to correct scope and revise a draft without help. Record completion, corrections, returns to earlier gates, active review minutes and elapsed time. Log model calls and available token usage. Report monetary cost only where a tariff is known. |

A case passes the control checks only if every exported change has an approved target, a verified original and a current wording approval. Also check that changing an upstream decision blocks export until renewed approval. For drafting, the target is coverage of all material constraints with no unsupported obligation. Report counts of unsupported changes introduced, caught and missed, including failed runs. A small pilot can reveal failure modes but cannot establish population effects.

Subject to supervisor agreement and time, an offline extension could compare supervised and autonomous proposals under matched tasks, models, corpora, tools and budgets. Replaying the same clarifications for the autonomous condition would help distinguish extra information from supervision. Log interventions and examine disagreement, bias and workload. Either approach could perform better.

## 3. Implementation Plan

### 3.1 Implementation Schedule and Milestones

The December demonstration will exercise the review process. If source verification takes longer than expected, the team can continue workflow checks on labelled synthetic cases and defer claims about performance on public documents.

*Table 2. Proposed milestones, dependencies and learning hours for four students*

| Milestone and period | Main activities and dependency | Deliverable and lead | Hours each | Group hours |
| --- | --- | --- | --- | --- |
| M1 · December 2026 | Check feasibility and trial a synthetic case. Review integration on 27 December. | Plan due 30 December and local demonstration. Ricky with team. | 12 | 48 |
| M2 · January 2027 | Agree a source contract, verify editions and link passages to originals. | Source adapter pilot and checked examples. Daniel and Ricky. | 12 | 48 |
| M3 · February 2027 | Pilot questions, guidance and evidence views. Freeze the evaluation rubric. | Midterm progress report and review walkthrough. Jasmine and Frankie. | 12 | 48 |
| M4 · March–April 2027 | Run held-out cases after integration. Review errors, assess effort and prepare the demonstration. | Evaluated prototype, findings and presentation. All members. | 28 | 112 |
| M5 · May–June 2027 | Act on presentation feedback, repeat checks and document limits. | Final report and handover package. All members. | 12 | 48 |
| Total | | | 76 | 304 |

### 3.2 Estimated Learning Hours

Each estimate covers study, implementation, evaluation and reflection. The group column sums four equal planning allowances. Actual effort will vary by role. These provisional estimates and later milestone windows will be reviewed against course guidance and recorded workload.

### 3.3 Team Responsibilities

Daniel leads retrieval and embedding experiments. Frankie investigates APIs and designs the review interface. Jasmine develops drafting guidance for regulatory users. Ricky coordinates orchestration and integration. The team will use a shared case to check that each component supplies the evidence needed by the next. The agreed consultation rhythm is approximately fortnightly, with one week’s notice.

## 4. Project Feasibility

The team consulted Professor Chow on 17 December 2026. He considered the overall project feasible and identified the team’s domain knowledge as a strength [6]. The subsequent design puts policy confirmation first so that an early search result does not silently determine the policy direction. The prototype gives the team a way to examine this design before committing to a model or retrieval provider.

### 4.1 Risks and Limitations

A demonstration can appear convincing even when its source is the wrong edition or its language changes an obligation. The main feasibility question is whether the team can assemble enough reliable evidence to diagnose such failures within the available time. The pilot will therefore prioritise a small number of traceable cases.

### 4.2 Mitigation Measures

*Table 3. Principal risks and planned responses*

| Risk | Mitigation and decision rule |
| --- | --- |
| Incomplete text or wrong edition | Check source identity, dates and provision boundaries against a public original. If verification fails, withhold that provision and record the gap. |
| Misleading or hostile evidence | Treat excerpts as data. Restrict model actions and check target IDs in code. Require a reviewer to verify substantive support and resolve contradictions. |
| Policy drift or style errors | Use versioned drafting and validation guidance. Compare the proposed text with the original and review any change to an obligation, exception or deadline. |
| Review fatigue and bias | Group provisions for inspection, record corrections and ask a second reader to examine disputed labels. Describe team walkthroughs separately from any practitioner feedback. |
| Limited time, computing or access | Keep an offline demonstration. Defer optional comparisons and full-document editing if integration or case preparation takes longer than expected. |

## 5. Conclusion

The project will test whether recording the policy choice, source edition and reason for each amendment helps reviewers identify errors before they approve wording. Its deliverables will allow a reader to follow a proposed change from instruction to draft and assess both the quality of the result and the effort required to reach it.

## References

[1] Consumer Financial Protection Bureau. Regulations Parser. eRegulations project, software documentation. https://github.com/cfpb/regulations-parser

[2] Consumer Financial Protection Bureau. Regulations Site. eRegulations project, archived interface documentation. https://github.com/cfpb/regulations-site

[3] Goyal, N., Briakou, E., Liu, A., Baumler, C., Bonial, C., Micher, J., Voss, C., Carpuat, M. and Daumé III, H. (2023). What else do I need to know? The effect of background information on users’ reliance on QA systems. Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 3313–3330. https://doi.org/10.18653/v1/2023.emnlp-main.201

[4] Rahmani, H. A., Wang, X., Feng, Y., Zhang, Q., Yilmaz, E. and Lipani, A. (2023). A survey on asking clarification questions datasets in conversational systems. Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics, Vol. 1, pp. 2698–2716. https://doi.org/10.18653/v1/2023.acl-long.152

[5] Gao, T., Yen, H., Yu, J. and Chen, D. (2023). Enabling large language models to generate text with citations. Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 6465–6488. https://doi.org/10.18653/v1/2023.emnlp-main.398

[6] Regulatory Change Management Project Team (2026). Initial Supervisor Consultation. Meeting minutes, 17 December, sections 1–7. https://github.com/RickyWanx/Human-Supervised-AI-Workflow-for-Regulatory-Change-Management/blob/8da84a929b12aa90d47f686f0a32e912cd15d606/docs/meetings/2026-12-17/minutes.pdf
