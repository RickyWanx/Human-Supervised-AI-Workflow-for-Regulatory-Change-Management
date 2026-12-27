# 0008 — Human supervision and evidence for amendments

**Status** · Current project scope directed by the coordinator. The safeguards below are POC refinements. Public-source integration and the study design remain proposals. This extends ADRs 0002, 0005 and 0006 and preserves the consultation record.

## Decision

Use **Human-Supervised AI Workflow for Regulatory Change Management** as the working title. The contribution under study is how a reviewer resolves ambiguity, controls scope and checks the resulting language. A policy instruction may omit preferences, implementation constraints or stakeholder trade-offs. Search rank and model agreement cannot settle these choices.

Retain four decisions in one LangGraph workflow. Use the smallest relevant inputs for each role. Reject structural defects in code, including scope leakage, invented targets, sources that change after review and citations outside an amendment's approved evidence. The reviewer decides substantive policy issues. Keep reviewed proposals, validation and corrections available for comparison. Version both drafting and validation instructions.

## Alternatives and consequences

- An autonomous drafter is simpler to operate but may conceal unsupported policy choices. Comparing it with supervised review is a possible research extension. Supervision itself may add delay, bias and inconsistency.
- A single score threshold would be easy to implement. Similarity and model confidence do not establish that an obligation or exception is supported. Pilot rules for material omissions and conflicting evidence before considering a numerical cut-off.
- Editing ranked excerpts would remove a lookup but can splice provisions or miss exceptions. Verify a complete original against a fixed edition. This limits the initial corpus. A reliable resolver remains a prerequisite for public amendments.
- General model memory could retain style preferences across cases. Fixed guidance is easier to inspect and reproduce and avoids importing decisions from unrelated cases. Its drafting quality still needs testing.

The [plan](../reports/detailed-plan/Plan.md) describes the research questions. The [source contract](../Retrieval.md) keeps provider choices replaceable.
