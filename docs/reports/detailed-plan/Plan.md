# Human-Supervised AI Workflow for Regulatory Change Management

Detailed Project Plan

The University of Hong Kong

| Full name | Student number |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |

Word count · 1,550

Submission deadline · 30 December 2026

## Executive Summary

Emerging risks often prompt regulators to reconsider existing rules. This project proposes an AI workflow to help local regulators turn international proposals and standards into draft rules, and to help banks and other regulated entities update their own policies. Reviewers decide the policy direction, select the documents in scope, agree on the changes and approve the wording. Each proposed amendment shows the evidence and reasoning behind it, so people retain responsibility for legal and policy decisions.

## 1. Project Overview

### 1.1 Background and Problem Statement

A cyberattack can expose weaknesses in how essential services recover. Wider use of AI can raise questions about who is accountable for automated decisions. As risks emerge, authorities may open consultations or revise standards. Local teams then have to work out what should change in their own rules, often while the proposals themselves are still evolving.

A consultation invites comment. Even a final international standard may leave local authorities to decide which organisations it covers and when it takes effect. Staff must compare successive versions with existing rules and guidance. If the reasons for a local decision stay in meeting notes, a drafter may inadvertently extend a duty to organisations the regulator meant to exclude.

AI tools already support parts of this work. Anthropic’s Claude for Legal describes tools that compare regulatory changes with internal policies, track gaps and propose revised wording [1]. For a local regulator, a key question remains. How can reviewers check that a choice made during consultation survives every edit to the draft?

### 1.2 Project Objectives

We aim to reduce repeated searches and drafting work while keeping each amendment faithful to the local policy decision. We will examine which errors reviewers catch or introduce, whether they can trace each edit to its source and how much review time the process takes.

### 1.3 Project Scope

Suppose an international consultation proposes more frequent tests of how quickly essential services can recover. A Hong Kong regulator is considering a change to the Supervisory Policy Manual (SPM). The reviewer would work through four questions.

1. Who should the change cover? Confirm which banks and services are in scope.

2. Which texts matter? Identify the SPM provisions to edit and the sources to consult.

3. What needs to change? Agree on the testing schedule and any exceptions.

4. Does the draft match? Compare the original and revised wording side by side.

The first study will use banking documents to test this process. Research and comparison will support the draft. Reviewers will receive clean and marked copies of the proposed amendment and a record of their decisions.

## 2. Proposed Approach

### 2.1 Proposed Methodology

We will start with a short brief drawn from the consultation and the relevant local text. In the recovery testing example, the reviewer might decide that only banks providing a particular service should test more frequently. The team will check whether the draft preserves that limit and leaves unrelated requirements unchanged.

If the brief mentions a transition period but gives no start date, the workflow should ask when the new schedule begins before proposing a deadline. If a later standard changes the timetable, the reviewer can revisit the decision and check the affected wording again.

Rahmani et al. [2] describe how clarification tasks vary across datasets. To make our comparison easier to interpret, we will use two versions of the same brief. One will specify the start date and the other will leave it open. We can then check for both missed questions and unnecessary interruptions.

### 2.2 Proposed System Architecture

Five AI roles help interpret the brief, find documents, plan changes, draft text and check it. The reviewer sees the evidence alongside each proposal and can accept, revise or return it. The workflow records these decisions and pauses at each of the four gates below. If the wording changes, it must be checked and approved again.

![Four review gates](workflow.png)

*Figure 1. The four review gates. Revisiting an earlier decision reopens the approvals that depend on it.*

The system first searches for relevant documents, then looks for passages in the editions the reviewer selects. A consultation paper can inform the draft, but only documents approved for amendment can be edited. The system needs the complete original provision before it can show a comparison. The current offline example uses synthetic incident-reporting rules to demonstrate these steps. The next task is to verify provisions in public documents.

### 2.3 Evaluation Plan

We plan to try the assessment on one case, then use three to five further cases if suitable material is available. For a historical example, we will give the workflow the consultation brief and the local rules available at the time. We will set aside the later published revision for comparison. A different choice of words can still meet the same policy objective.

One team member will identify the expected sources, affected provisions and open questions. A second will check the list and note disagreements. Following Gao et al. [3], we will check both whether a citation supports the claim and whether all claims needing evidence have support. We will compare the draft before and after review.

*Table 1. Proposed measures for each case*

| Question | What we will check |
| --- | --- |
| Right location? | Compare the documents, editions and provisions found with the expected list. Count missing items and irrelevant results. |
| Right time? | Did the workflow ask before a decision affected the draft? Count missed questions and unnecessary interruptions. |
| Defensible wording? | Check who must act, what they must do, when and under which exceptions. Flag unsupported obligations and missing or misleading citations. |
| Review effort? | Record time spent, corrections and returns to earlier decisions. Ask a second reader to complete the review and note where help was needed. |

We will also try changing an earlier decision after the reviewer approves a draft. Export should remain blocked until the reviewer renews the affected approvals. Each exported amendment must have a verified original, an approved target and approval of the latest wording.

We will report errors that reviewers caught, missed or introduced. Public revisions may already be familiar to the model, so agreement alone cannot establish that it reasoned from the supplied evidence. We will report synthetic cases separately. A small study can identify recurring problems but cannot establish how much time every team would save.

## 3. Implementation Plan

### 3.1 Implementation Schedule and Milestones

We will start with a shared example and move to public sources once we can verify the original wording. Later dates may change as the team learns how much preparation each case needs.

*Table 2. Proposed milestones and learning hours for four students*

| Milestone | Main activities | Deliverable and lead | Hours each | Group hours |
| --- | --- | --- | --- | --- |
| M1<br>December 2026 | Test a synthetic case and check integration on 27 December. | Plan and demonstration by 30 December<br>Ricky and team | 12 | 48 |
| M2<br>January 2027 | Verify editions and match extracts to original provisions. | Checked source examples<br>Daniel and Ricky | 12 | 48 |
| M3<br>February 2027 | Test clarification questions and agree how to assess drafts. | Progress report and walkthrough<br>Jasmine and Frankie | 12 | 48 |
| M4<br>Mar–Apr 2027 | Run new cases, review errors and measure effort. | Findings and presentation<br>All members | 28 | 112 |
| M5<br>May–Jun 2027 | Address feedback, repeat checks and document limitations. | Final report and handover<br>All members | 12 | 48 |
| Total |  |  | 76 | 304 |

### 3.2 Estimated Learning Hours

We estimate 76 hours per student, or 304 hours across the team. This includes study, development, testing and reflection. We will revisit these estimates as we record the time spent on each activity.

### 3.3 Team Responsibilities

Daniel leads document search and tests how well it finds relevant passages. Frankie designs the review interface and explores ways to connect it to other services. Jasmine develops drafting guidance. Ricky coordinates the workflow and brings the components together. The team plans to meet the supervisor roughly every two weeks, with one week’s notice.

## 4. Project Feasibility

The team can already run a synthetic example offline, pause for all four decisions and export the approved extracts. This gives us a way to test the review process while we work on the harder task of matching public documents to the correct edition and provision.

### 4.1 Risks and Limitations

The main risk is that a draft may read well while relying on an outdated source or changing the meaning of a requirement. We will start with cases that a second reader can check from beginning to end. Testing with public and synthetic texts also limits what we can conclude about confidential bank policies.

### 4.2 Mitigation Measures

*Table 3. Principal risks and planned responses*

| Risk | Planned response |
| --- | --- |
| Wrong edition | Check dates, status and wording against the original. Withhold any amendment whose source cannot be verified. |
| Misleading sources | Treat retrieved text as evidence. Ask the reviewer to resolve conflicts and confirm which source governs. |
| Changes in meaning | Compare each draft with the original and highlight changes to duties, deadlines and exceptions. |
| Review fatigue | Group related provisions and ask a second reader to examine disputed decisions. |
| Limited time or access | Continue testing offline with clearly labelled examples. Limit findings about public rules to verified cases. |

## 5. Conclusion

The test is whether a reader can follow a local decision all the way to the words it changes. In the recovery testing example, the reader should be able to tell which banks are covered, when the new schedule starts and why the reviewer chose that wording.

## References

[1] Anthropic. Claude for Legal. Regulatory workflows, Policy Diff, Gap Tracker and Policy Redrafter.
https://github.com/anthropics/claude-for-legal

[2] Rahmani, H. A., Wang, X., Feng, Y., Zhang, Q., Yilmaz, E. and Lipani, A. (2023). A survey on asking clarification questions datasets in conversational systems. Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics, Vol. 1, pp. 2698–2716.
https://doi.org/10.18653/v1/2023.acl-long.152

[3] Gao, T., Yen, H., Yu, J. and Chen, D. (2023). Enabling large language models to generate text with citations. Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pp. 6465–6488.
https://doi.org/10.18653/v1/2023.emnlp-main.398
