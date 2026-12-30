# Human-Supervised Agentic Workflow for Regulatory Change Management

Detailed Project Plan

The University of Hong Kong

| Full name | Student number |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |

Word count · 1,479

Submission deadline · 30 December 2026

## Executive Summary

The proposed application will help regulators translate international standards into local rules and help regulated entities update internal policies. Artificial intelligence (AI) agents will locate relevant provisions and draft amendments. At four defined AI-assisted gates, reviewers will approve the policy direction, document scope, amendment plan and final wording. The pilot will assess whether the application finds the right provisions and preserves the intended obligations.

## 1. Project Overview

### 1.1 Background and Problem Statement

Emerging risks can prompt new rules or amendments to existing ones. Cyberattacks can disrupt essential services, while wider use of AI raises questions of accountability. International standards evolve through conferences, negotiations and public consultations. Each revision can require regulators to reassess several local rules and reconcile overlapping obligations. Regulated entities face a similar burden when local requirements change.

Large language models can ease this burden by comparing documents and drafting amendments. Anthropic’s Policy Redrafter, for example, proposes edits for a policy owner to review [1]. In regulatory drafting, a key decision often precedes the search itself. If an agent assumes a rule covers only large institutions, provisions governing smaller ones may never reach the reviewer.

Deciding what is proportionate requires local judgement. Even with the same evidence, regulators may weigh industry feedback, supervisory experience and compliance costs differently. Our workflow therefore requires a reviewer to approve the policy direction before the agent selects documents.

### 1.2 Project Objectives

This project proposes a human-supervised drafting application for regulators and regulated entities. Given a consultation paper or a new standard, it will identify the local provisions that may need revision and suggest wording that reflects the policy team’s decisions.

Three objectives guide the design. The application should reduce repetitive research and drafting, preserve human judgement over who must comply and on what terms, and allow reviewers to trace each proposed amendment to its source and the reasoning behind it.

### 1.3 Project Scope

Users will upload a consultation paper or standard through a web interface. The application will ask them to clarify policy choices that affect the draft. Reviewers will confirm the documents in scope, approve the amendment plan and check the wording. They can then export a clean draft of the affected provisions, a marked comparison and a record of decisions.

The pilot will focus on existing Hong Kong banking rules and guidance, including the Hong Kong Monetary Authority’s Supervisory Policy Manual. New regulatory frameworks and banks’ internal policies fall outside the pilot.

For example, an international body might recommend more frequent recovery tests. If the regulator limits the requirement to banks providing designated critical services, the application should flag a draft that extends it to all banks.

## 2. Proposed Approach

### 2.1 Proposed Methodology

The pilot will use public or synthetic material. The reviewer will distinguish consultation proposals, final standards and local requirements already in force. Each case will record the applicable editions and any local policy brief.

**Human–AI interaction.** The human-in-the-loop design requires approval at every gate. Reviewers will see each proposal alongside its sources and assumptions. In line with the guidelines of Amershi et al. [2], they can dismiss or correct suggestions directly in the review screen.

**Clarification seeking.** The agent should pause if missing or conflicting information could change who must act, what they must do or when. Rahmani et al. [3] highlight the difficulty of comparing clarification methods across tasks. We will use two versions of the same brief requiring a recovery test within six months. Only the version missing the start date should prompt a question about timing.

**Evaluation.** The case history will retain each initial proposal and the reviewer’s decision. We will check both against the same evidence to identify errors corrected, missed or introduced during review.

### 2.2 Proposed System Architecture

The application will use retrieval-augmented generation (RAG) to draft amendments from selected sources. Before drafting, the system will match each search result to the full provision in a verified edition. The drafting agent will use the approved plan and the original wording.

![Four review gates showing the AI proposal, an example of a clarification and the human decision at each gate. The arrow shows a return from Gate 3 to Gate 1.](workflow.png)

*Figure 1. Four AI-assisted review gates. The arrow shows one possible return to an earlier decision.*

As Figure 1 shows, the reviewer sets the policy direction at Gate 1. The application then searches local documents. At Gate 2, the reviewer selects which editions to amend, use as references or exclude. At Gate 3, the reviewer approves changes to specific provisions. At Gate 4, the reviewer checks the exact wording, defined terms and evidence before approval.

Before final approval, a reviewer can reopen an earlier decision. For example, if the reviewer reconsiders which banks to cover at Gate 3, they can return to Gate 1. The application cancels dependent approvals. Once the new direction is confirmed, the search and review resume. Wording edits trigger fresh checks. Only the latest approved draft can be exported.

### 2.3 Evaluation Plan

For the first historical case, we will select an amendment with a documented policy objective and a verified earlier edition. We will withhold the published revision from the reviewer and application until drafting is complete.

*Table 1. Two checks on the initial and reviewed proposals*

| Question | Assessment |
| --- | --- |
| Right documents and sections? | Compare the proposed amendment targets with those changed for the same policy in the published revision. Count matches, omissions and extra selections separately for documents and sections. |
| Same meaning? | Check coverage, duties, deadlines and exceptions against the published text and approved policy. Count obligations preserved, omitted, altered or added. Accept equivalent wording. |

Drawing on Gao et al. [4], we will check whether the cited passages support each edit. The reviewer’s recorded reasons will help us distinguish justified differences from errors.

## 3. Implementation Plan

### 3.1 Implementation Schedule and Milestones

*Table 2. Proposed milestones and estimated learning hours for four team members*

| Milestone | Main activities | Deliverable and lead | Hours each | Group hours |
| --- | --- | --- | --- | --- |
| M1<br>December 2026 | Run a synthetic case through all four gates on 27 December. | Plan and demonstration<br>Ricky and team | 12 | 48 |
| M2<br>January 2027 | Select a case and link search results to verified provisions. | Verified source examples<br>Daniel and Ricky | 12 | 48 |
| M3<br>February 2027 | Test the integrated workflow, clarification prompts and review controls. | Progress report and walkthrough<br>Jasmine and Frankie | 12 | 48 |
| M4<br>Mar–Apr 2027 | Assess selections and drafts against published amendments. | Presentation and findings<br>All members | 28 | 112 |
| M5<br>May–Jun 2027 | Address feedback, repeat checks and document limitations. | Final report and handover<br>All members | 12 | 48 |
| Total |  |  | 76 | 304 |

### 3.2 Estimated Learning Hours

We estimate 76 hours per member and 304 hours in total. At each milestone, we will compare recorded hours with these estimates and adjust the remaining work.

### 3.3 Team Responsibilities

Daniel leads retrieval and verifies source passages. Frankie designs the review interface and assesses options for AI integration. Jasmine develops drafting guidance and checks terminology. Ricky coordinates the agents and integrates the components.

We will test the workflow on a shared case and meet the supervisor approximately every two weeks, with one week’s notice.

## 4. Project Feasibility

The prototype demonstrates the four gates with scripted responses and synthetic documents. The next step is to connect PDF search results to verified provisions and test AI drafting on public material. If integration is delayed, we can supply verified extracts and assess drafting alone.

### 4.1 Risks and Limitations

A historical case may lack the policy brief or industry feedback that informed the published amendment. Even with identical evidence, drafters may express the same obligation in different terms or place it in different provisions.

An agent can cite an outdated rule or extend a duty beyond its intended scope. A reviewer may accept a fluent draft too readily, especially if an earlier approval creates false confidence.

The small sample limits generalisation. A model may have seen published amendments during training. A close match alone cannot establish that it used the supplied evidence. Measuring time savings would require a separate comparison with manual drafting.

### 4.2 Mitigation Measures

*Table 3. Risks and planned safeguards*

| Risk | Planned response |
| --- | --- |
| Missing context | If the original policy objective cannot be verified, label the case as a reconstruction. Report it separately from historical cases. |
| Misjudging valid alternatives | Compare the effect of each provision with the approved direction. Record unresolved differences when the evidence is incomplete. |
| Source or policy error | Check the edition and full original text before drafting. Block edits to unverified provisions or documents outside the approved scope. |
| Overreliance on AI | Compare the original and proposed wording side by side. Check coverage, exceptions and changes from “may” to “must”. |
| Limited sample and prior exposure | Use unpublished synthetic variations to test changed instructions. Report results by case and avoid claims about other sectors. |

## 5. Conclusion

The pilot will test whether the workflow finds the affected provisions and carries a local policy decision through to the final wording. In the recovery testing example, the draft must preserve the regulator’s decision about which banks are covered. The review history will show where that decision was applied, missed or corrected.

## References

[1] Anthropic (2026). Claude for Legal. [Policy Redrafter workflow](https://github.com/anthropics/claude-for-legal/blob/210fd7a6cffaa86a2f8c0fee12a7d155c37ef23c/regulatory-legal/skills/policy-redraft/SKILL.md). GitHub, commit 210fd7a.

[2] Amershi, S. et al. (2019). [Guidelines for Human-AI Interaction](https://doi.org/10.1145/3290605.3300233). Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems, pp. 1–13.

[3] Rahmani, H. A., Wang, X., Feng, Y., Zhang, Q., Yilmaz, E. and Lipani, A. (2023). [A Survey on Asking Clarification Questions Datasets in Conversational Systems](https://doi.org/10.18653/v1/2023.acl-long.152). Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics, Vol. 1, pp. 2698–2716.

[4] Gao, T., Yen, H., Yu, J. and Chen, D. (2023). [Enabling Large Language Models to Generate Text with Citations](https://doi.org/10.18653/v1/2023.emnlp-main.398). Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 6465–6488.
