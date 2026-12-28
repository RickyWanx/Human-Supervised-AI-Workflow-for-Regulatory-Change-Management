# Human-Supervised AI Workflow for Regulatory Change Management

Detailed Project Plan

The University of Hong Kong

| Full name | Student number |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |

Word count · 1,671

Submission deadline · 30 December 2026

## Executive Summary

The project will develop an artificial intelligence (AI) workflow to help regulators adapt international standards to local conditions and help banks and other regulated entities update their internal policies. Reviewers approve the policy direction, the documents in scope, the proposed changes and the final wording. Each amendment links back to its sources and the decisions behind it. The study will examine how well this process preserves policy intent and how much effort it requires.

## 1. Project Overview

### 1.1 Background and Problem Statement

Emerging risks can prompt rapid changes in regulation. A cyberattack may expose weaknesses in essential services, while wider use of AI can raise concerns about accountability. Local regulators must assess whether international proposals or standards warrant changes to existing rules.

Proportionality requires local judgement. A regulator may weigh the benefits of more frequent recovery testing against the burden on banks that provide few critical services. Industry feedback and supervisory experience inform this choice. Even when an AI model has access to the same evidence, the regulator remains responsible for deciding which banks the requirement should cover.

A key design choice is when to involve the reviewer. Anthropic’s Policy Redrafter proposes edits to internal policies for the policy owner to review [1]. Our workflow requires approval of the policy direction, document scope and amendment plan before drafting. Reviewers can then check the wording against those recorded decisions.

### 1.2 Project Objectives

**Clarify policy intent.** Identify choices that the source text leaves open and help reviewers explain how local circumstances inform their decisions.

**Support regulatory drafting.** Locate the relevant provisions and propose amendments that reflect the approved policy, with evidence for each change.

**Evaluate human supervision.** Examine which errors reviewers catch, miss or introduce at each stage and measure the time they spend on review.

### 1.3 Project Scope

The initial study focuses on amendments to existing banking rules and guidance. In a hypothetical case, a Hong Kong regulator considers an international proposal for more frequent recovery tests. The reviewer limits the duty to banks providing designated critical services, selects the relevant provisions of the Supervisory Policy Manual and approves the planned amendments. A draft that requires “all banks” to comply would exceed the approved scope.

Research and comparison inform the proposed amendment. Reviewers receive a clean draft, a copy showing changes to the original text and a decision record. Only the responsible authority can adopt the amendment.

## 2. Proposed Approach

### 2.1 Proposed Methodology

Each case will start with a written brief and a collection of local documents. The brief will summarise a consultation paper or standard and state the local policy objective. It will distinguish proposals from requirements already in force. In the recovery testing example, evidence of service disruptions and industry estimates of testing costs could support different choices about which banks to include.

The workflow should seek clarification when a missing detail could change who must act, what they must do or when a duty takes effect. For example, a transition period without a start date leaves the first test deadline uncertain. The reviewer should resolve that issue before approving the policy direction. If the choice changes during drafting, the reviewer can reopen the decision.

Rahmani et al. [2] identify inconsistent tasks and evaluation methods as obstacles to comparing clarification studies. We will test two versions of the same brief, varying only whether the start date is given. Both require human approval. Only the incomplete brief should prompt a question about timing.

### 2.2 Proposed System Architecture

The system will use retrieval-augmented generation to draft amendments from selected source passages. Five AI roles interpret the brief, find documents, plan amendments, draft text and check the result. The application pauses at the four review gates in Figure 1. Reviewers use a web interface to inspect evidence, correct a proposal, request a revision or approve the next step.

![Four review gates for direction, document scope, the amendment plan and final wording](workflow.png)

*Figure 1. Four review gates. Reopening a decision invalidates the approvals that depend on it.*

After the reviewer confirms the policy direction, the system searches for candidate documents. The reviewer identifies which editions may be amended, which provide context and which to exclude. Before drafting, the system must retrieve the full original text of each selected provision. Once the draft is ready, the application checks that each edit targets an approved provision and cites only permitted sources. The reviewer judges whether those sources support the wording.

The system records each decision against a specific version. Editing the wording triggers fresh checks. Returning to an earlier gate requires renewed approval of the affected decisions before export.

### 2.3 Evaluation Plan

We plan to pilot the assessment on one case and then evaluate three to five additional cases. For historical cases, we will use only the brief and documents available before the change. We will withhold the published revision until we compare the affected provisions and wording. Different phrasing can express the same obligation. We will report synthetic and historical results separately.

Before each run, one team member will list the expected sources, affected provisions, material ambiguities and policy constraints. A second will check the list and record reasonable alternatives. Where the brief permits discretion, the reviewer’s approved choice will guide the assessment. Following Gao et al. [3], we will check both the accuracy and completeness of citations.

*Table 1. Proposed measures for each case*

| Question | What we will check |
| --- | --- |
| Right location? | For documents and provisions, report the share of selections that are relevant and the share of expected items found. List omissions and unnecessary selections. |
| Right time? | Check whether the system asks before a missing detail affects the draft. Count missed or unnecessary questions and trace each answer to the wording. |
| Defensible wording? | Check duties, deadlines, exceptions and defined terms against the brief and approved choices. Flag unsupported edits and missing or misleading citations. Check terminology against the original. |
| Review effort? | Record active review time, corrections and returns to earlier gates. Note where a second reader needs help to complete the review. |

At each gate we will compare the initial proposal with the reviewed version and count errors removed, retained or introduced. We will distinguish new information from judgements based on existing evidence. A draft meets the target if it satisfies every material constraint and introduces no unsupported change.

To explore whether the timing of review matters, we plan to repeat one case with all policy clarifications supplied at the outset and no interim review. With the model, source documents and drafting guidance held constant, we will assess both drafts against the wording criteria in Table 1 before final review. A single comparison cannot establish a general advantage.

We will test the approval controls separately. Reopening a decision before final approval must block export until reviewers renew the affected approvals. A wording edit must trigger fresh checks. After final approval, the case must remain read-only.

## 3. Implementation Plan

### 3.1 Implementation Schedule and Milestones

The team will demonstrate all four stages and submit the project plan by 30 December. Evaluation on public documents will depend on verifying the source editions and complete original provisions. Dates after December are provisional.

*Table 2. Proposed milestones and learning hours for four students*

| Milestone | Main activities | Deliverable and lead | Hours each | Group hours |
| --- | --- | --- | --- | --- |
| M1<br>December 2026 | Run a synthetic case on 27 December to test integration. | Plan and demonstration<br>Ricky and team | 12 | 48 |
| M2<br>January 2027 | Verify document editions and match extracts to full provisions. | Verified source examples<br>Daniel and Ricky | 12 | 48 |
| M3<br>February 2027 | Pilot clarification questions, review tasks and scoring criteria. | Progress report and walkthrough<br>Jasmine and Frankie | 12 | 48 |
| M4<br>Mar–Apr 2027 | Evaluate new cases, analyse errors and measure review effort. | Presentation and findings<br>All members | 28 | 112 |
| M5<br>May–Jun 2027 | Address feedback, repeat affected checks and document limitations. | Final report and handover<br>All members | 12 | 48 |
| Total |  |  | 76 | 304 |

### 3.2 Estimated Learning Hours

The plan allocates 76 hours to each student, for a total of 304 hours. These estimates cover study, development, testing and reflection. We will compare them with recorded hours at each milestone and adjust the remaining work as needed.

### 3.3 Team Responsibilities

Daniel leads document retrieval and checks the editions and passages returned. Frankie designs the review interface and evaluates connections to AI services. Jasmine develops drafting guidance and checks regulatory terminology. Ricky coordinates the review stages and integrates the components.

The team will use a shared case to check that the components work together. We plan to discuss outstanding issues with the supervisor approximately every two weeks, with one week’s notice.

## 4. Project Feasibility

The offline prototype demonstrates all four gates and exports approved amendments using a scripted incident-reporting example. The team can test approval controls while developing a way to retrieve complete provisions from public documents. Assessing AI drafting quality requires separate tests with a language model.

### 4.1 Risks and Limitations

A fluent draft can conceal a change in legal meaning or reliance on an outdated source. Reviewers may also overlook errors after repeated checks. The small number of cases and the model’s possible familiarity with published revisions limit the conclusions we can draw about performance on new material.

### 4.2 Mitigation Measures

*Table 3. Principal risks and planned responses*

| Risk | Planned response |
| --- | --- |
| Wrong edition | Verify the source, date and complete provision against the original. Withhold the amendment if verification fails. |
| Conflicting sources | Identify which text governs. Keep consultation proposals separate from rules in force and record the reviewer’s reasoning. |
| Changes in meaning | Compare the draft with the original and approved plan. Check duties, exceptions, deadlines and terms such as “must” and “may”. |
| Review fatigue | Group related provisions and ask a second reader to examine disputed decisions. |
| Limited time or access | Use public or synthetic material only. If source verification is delayed, continue testing the controls on labelled synthetic cases. |

## 5. Conclusion

The practical test is whether a reviewer can trace a policy decision to the exact words that give it effect. Reporting the errors caught, those that remain and the time spent at each gate will help identify where human review adds value and where the workflow needs revision.

## References

[1] Anthropic (2026). Claude for Legal. [Policy Redrafter workflow](https://github.com/anthropics/claude-for-legal/blob/210fd7a6cffaa86a2f8c0fee12a7d155c37ef23c/regulatory-legal/skills/policy-redraft/SKILL.md). Version of 12 May 2026.

[2] Rahmani, H. A., Wang, X., Feng, Y., Zhang, Q., Yilmaz, E. and Lipani, A. (2023). A survey on asking clarification questions datasets in conversational systems. Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics, Vol. 1, pp. 2698–2716.
https://doi.org/10.18653/v1/2023.acl-long.152

[3] Gao, T., Yen, H., Yu, J. and Chen, D. (2023). Enabling large language models to generate text with citations. Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 6465–6488.
https://doi.org/10.18653/v1/2023.emnlp-main.398
