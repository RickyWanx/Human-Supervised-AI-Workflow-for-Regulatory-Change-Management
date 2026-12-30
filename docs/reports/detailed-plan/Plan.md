# Human-Supervised Agentic Workflow for Regulatory Change Management

Detailed Project Plan

The University of Hong Kong

| Full name | Student number |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |

Word count · 1,769

Submission deadline · 30 December 2026

## Executive Summary

The proposed application will help regulators translate international standards into local rules and help regulated entities update internal policies. Artificial intelligence (AI) agents will locate affected provisions and draft amendments. At four defined AI-assisted gates, reviewers will approve the policy direction, document scope, amendment plan and final wording. Each proposed edit will link back to the relevant source and the reviewer’s decision.

## 1. Project Overview

### 1.1 Background and Problem Statement

Emerging risks can prompt new rules or amendments to existing ones. A rise in cyberattacks, for example, may lead international bodies to strengthen standards for operational resilience. Local regulators must then decide how to give effect to those standards in their jurisdictions. Banks and other regulated entities must, in turn, adapt their internal policies and procedures to the revised local rules.

Before a team can draft an amendment, it must identify which provisions the change affects. Large language models (LLMs) can ease the drafting burden once those provisions are known. Anthropic’s Policy Redrafter, for example, proposes edits for a policy owner to review [1]. However, it starts with an identified gap, a rule and a policy already selected for revision. Its instructions do not require a reviewer to confirm the local policy direction before that selection. If the initial interpretation excludes a relevant document, even a careful review of the draft may fail to reveal the omission.

Regulatory drafting requires local judgement because the same standard can be implemented in several ways. In deciding who should comply and how soon, regulators may weigh industry feedback, supervisory experience and compliance costs differently. The same evidence can therefore support several defensible approaches. The regulator’s choice among them determines which provisions need to change and what the new wording must achieve.

### 1.2 Project Objectives

This project proposes a human-supervised drafting application for regulators and regulated entities. Its central feature is that a reviewer must confirm the policy intent before the application searches for relevant provisions. That decision will guide both the selection of documents and the amendments the agent proposes.

The project has three objectives. First, the application should preserve local judgement by referring unresolved policy choices to the reviewer. Second, it should reduce repetitive work by locating relevant provisions and proposing new or revised wording. Third, it should allow reviewers to trace each amendment to its source and rationale.

### 1.3 Project Scope

The proposed web application will guide a policy team from an initial proposal to a set of draft amendments. To start a case, the reviewer will upload a consultation paper or standard together with any local policy instructions. The application will summarise the proposed change and flag any choices left open.

Once the reviewer confirms the policy direction, the application will search the existing rules or internal policies. From the results, the reviewer will select the documents to amend. The application will then recommend changes to individual provisions and, with the reviewer’s approval, draft the new wording. After checking it against the original, the reviewer can approve the draft and export a clean copy, a marked comparison and a decision record.

The Basel Framework illustrates why the policy decision comes first. It caps a global systemically important bank’s exposure to another such bank at 15% of its Tier 1 capital. For exposures between domestic systemically important banks, however, it encourages jurisdictions to consider tighter limits [2]. The application would therefore ask whether to tighten the domestic limit and by how much. The answer would determine which domestic provisions to include in the amendment plan.

We will test this approach on existing provisions of the Supervisory Policy Manual (SPM) issued by the Hong Kong Monetary Authority (HKMA). Focusing the pilot on one set of supervisory documents allows us to compare the workflow’s output with amendments made in practice.

## 2. Proposed Approach

### 2.1 Proposed Methodology

We will combine a language model with an agent framework. The model will interpret source material and propose text, while the framework will determine when the agent must seek guidance or wait for approval.

**Human–AI interaction.** In a human-in-the-loop design, reviewers need enough information to judge whether a proposal reflects their intent. Drawing on Amershi et al. [3], we will present each proposal alongside its sources and assumptions so that reviewers can correct or reject it before the agent proceeds.

**Clarification seeking.** An assumption made early in a case can affect every subsequent edit. If the brief leaves it unclear who must act, what they must do or when, the agent will ask a focused question [4]. The reviewer’s answer will become part of the instructions for the rest of the case.

**Evaluation.** A published amendment shows which provisions the regulator changed and how it expressed the new requirement. We will use it as a benchmark to assess how closely the completed workflow reproduces both aspects of the change.

### 2.2 Proposed System Architecture

The workflow coordinates five agent roles covering interpretation, retrieval, planning, drafting and validation. At Gate 1, the reviewer confirms the agent’s interpretation of the policy brief.

The approved interpretation guides the search for local rules. As part of retrieval-augmented generation (RAG), a search tool ranks passages and the agent explains their relevance. At Gate 2, the reviewer selects the documents and editions to amend or cite.

![Four human approvals, from policy direction and document scope to the amendment plan and final wording. Unresolved choices about coverage, editions, exemptions or terms prompt clarification. A return arrow leads from Gate 3 to Gate 1.](workflow.png)

*Figure 1. Four review gates with an example of a return from Gate 3 to Gate 1.*

At Gate 3, the reviewer approves what to change and why. The agent drafts and checks each edit against the approved plan and the original clause. At Gate 4, the reviewer checks the amendments together, including cross-references, and approves the exact wording.

Reusable instructions, called skills, guide drafting and validation. Case memory links each edit to the decisions behind it. If a reviewer reopens a decision, the application withdraws the approvals that depend on it.

### 2.3 Evaluation Plan

We will test whether the workflow can reproduce a published SPM amendment from its policy objective and the earlier SPM editions. The brief will describe the intended change without identifying the modules or sections to amend.

We will withhold the HKMA’s revision until the draft is complete. We will then compare the two sets of edits to the same original text, so that unchanged passages do not inflate the apparent similarity.

*Table 1. Comparison with the published SPM amendment*

| Question | Assessment |
| --- | --- |
| Same modules and sections? | Check whether the search found the modules the HKMA amended and whether the draft changes the same sections. |
| Similar wording and effect? | Read the proposed and published edits side by side. Compare the duties, institutions covered, deadlines and exceptions. |

We will count matches, omissions and additions by module and section. For each matched section, we will record whether the wording is identical, differs only in phrasing or changes what a bank must do.

## 3. Implementation Plan

### 3.1 Implementation Schedule and Milestones

We will prepare the cases in January so that we can evaluate the full application in February. In March, we will document the findings and retest any changes made in response.

*Table 2. Project milestones and estimated learning hours*

| Milestone | Main activities | Deliverables | Hours each | Team hours |
| --- | --- | --- | --- | --- |
| M1<br>December 2026 | Demonstrate the four review gates in late December. | Project plan and demonstration | 40 | 160 |
| M2<br>January 2027 | Build the review interface. Test interpretation, clarification and retrieval. Prepare the SPM cases. | Gates 1 and 2 ready for use, with briefs and verified SPM editions | 64 | 256 |
| M3<br>February 2027 | Integrate planning, drafting and validation at Gates 3 and 4. Run the historical cases and compare the results with published amendments. | Working application with draft exports and evaluation results | 72 | 288 |
| M4<br>March 2027 | Document the design and results. Refine the application as needed and retest affected cases. | Project webpage, interim report and presentation | 60 | 240 |
| M5<br>April 2027 | Explain the findings and limitations in the project report. | Complete draft of the project report | 52 | 208 |
| M6<br>May 2027 | Submit the project report. Sit the oral examination in early May. | Project report and oral examination | 20 | 80 |
| M7<br>Mid-May 2027 | Address the examiners’ comments and check the revisions. | Revised project report | 12 | 48 |
| Total |  |  | 320 | 1,280 |

### 3.2 Estimated Learning Hours

The plan allocates 320 learning hours per student, or 1,280 hours in total. At each milestone, students will check their recorded hours against the 300-hour minimum.

### 3.3 Team Responsibilities

**Daniel** will build the RAG pipeline and test retrieval by module, edition and section.

**Frankie** will develop the review interface and connect it to the LLM through an API.

**Jasmine** will design drafting and validation skills and define the contents of case memory.

**Ricky** will implement the agent workflow, approval gates and rules for seeking clarification.

We will review progress with the supervisor approximately every two weeks and give one week’s notice of each meeting.

## 4. Project Feasibility

The pilot is feasible on a small scale because we can reconstruct selected changes from public records. The HKMA’s consultation materials explain the policy objective, while successive SPM editions show how the guidance changed. Together, these sources provide the inputs for drafting and a basis for comparison. In addition, a single LLM can perform all five roles, allowing the team to focus on integrating and testing the workflow.

### 4.1 Risks and Limitations

The main limitation of using public records is that they may omit the reasons for a policy choice. A difference from the published text could therefore reflect information missing from the brief.

Even with a clear brief, a draft can misstate a requirement if it relies on an outdated rule or overlooks an exception. Both errors can be difficult to spot when the wording seems convincing.

A close match also warrants caution. If the model encountered an amendment during training, its performance on that case may overstate how well it handles new requirements.

### 4.2 Mitigation Measures

*Table 3. Risks and planned safeguards*

| Risk | Planned response |
| --- | --- |
| Incomplete brief | Choose cases with a published policy rationale. Flag differences that the available evidence cannot explain. |
| Wrong edition | Check the effective date and full text of each provision against the official edition in force before the change. |
| Missed exception | Show the original and proposed clauses together. Check that the draft retains every exception the policy leaves in place. |
| Familiar test cases | In a separate test, change one requirement in the brief and check whether the draft follows the new instruction. |

## 5. Conclusion

The project aims to reduce repetitive research and drafting while keeping policy decisions with regulators and regulated entities. By linking each proposed amendment to both the source and the approved interpretation, the application will help policy teams explain why a rule changed and revisit that decision as risks evolve.

## References

[1] Anthropic (2026). Claude for Legal. [Policy Redrafter workflow](https://github.com/anthropics/claude-for-legal/blob/210fd7a6cffaa86a2f8c0fee12a7d155c37ef23c/regulatory-legal/skills/policy-redraft/SKILL.md). GitHub, commit 210fd7a.

[2] Basel Committee on Banking Supervision. Basel Framework, [LEX40. Large exposure rules for global systemically important banks](https://www.bis.org/basel_framework/chapter/LEX/40.htm), paras. 40.1–40.2.

[3] Amershi, S. et al. (2019). [Guidelines for Human-AI Interaction](https://doi.org/10.1145/3290605.3300233). Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems, pp. 1–13.

[4] Rahmani, H. A., Wang, X., Feng, Y., Zhang, Q., Yilmaz, E. and Lipani, A. (2023). [A Survey on Asking Clarification Questions Datasets in Conversational Systems](https://doi.org/10.18653/v1/2023.acl-long.152). Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics, Vol. 1, pp. 2698–2716.
