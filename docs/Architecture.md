# Human-Supervised AI Workflow for Regulatory Change Management

The system separates evidence retrieval, proposals and decisions. [ADR 0008](decisions/0008-human-supervision-and-evidence.md) explains the research focus and limits of model authority.

The 17 December [consultation record](meetings/2026-12-17/minutes.pdf) described document, section, policy and draft review in that order. [ADR 0001](decisions/0001-langgraph-orchestration.md) originally described three review points. On 20 December 2026 Ricky approved the following sequence for POC planning. It puts the policy decision before discovery. Full team ratification and production technology choices remain open.

```mermaid
flowchart TD
    P[Policy interpretation] --> A{G1 Policy direction}
    A -->|Approve| D[Discover documents]
    D --> B{G2 Document roles and evidence}
    B -->|Approve| M[Plan exact provision changes]
    M --> C{G3 Amendment plan and rationale}
    C -->|Approve| W[Draft wording]
    W --> V[Check scope and citations, compute diff, review substance]
    V --> F{G4 Exact validated wording}
    F -->|Edit| V
    F -->|Request revision| W
    F -->|Approve| E[Exportable proposed amendment]
    B & C & F -. Reopen G1 .-> P
    C & F -. Reopen G2 .-> D
    F -. Reopen G3 .-> M
```

A reviewer can request clarification or a replacement proposal at any pending stage. Each approval binds the reviewed version and its upstream decisions. Reopening immediately retires the target and every later approval. Earlier artifacts stay in history. Each wording edit needs new validation and approval. Unresolved structural errors block approval. Policy concerns require human attention. No stage publishes or modifies source documents.

## Integration boundaries

Ricky leads the integrated POC, including the initial review interface and guidance. The following boundaries allow independent contributions without changing the approval sequence.

| Component | Extension point |
| --- | --- |
| Orchestration | Ricky maintains case state, routing, approval checks and workflow integration. |
| Retrieval | Daniel can supply ranked provision keys for the reviewed lookup. |
| Guidance | Jasmine can refine the versioned Markdown instructions and propose test examples. |
| Interface | Frankie can extend the web controls and investigate provider options using the same case operations. |

See [the decision records](decisions/), [project scope](Proposal.md) and [run instructions](../README.md). The README distinguishes verified software behaviour from proposed integration.

## Local implementation

[Workflow](../src/workflows/graph.py) builds a synchronous StateGraph. The five role nodes generate structured proposals, using one shared human-interrupt node at each gate. On resume LangGraph runs the interrupt node from its start. Keeping model calls before the pause avoids regenerating proposals on ordinary review. The backend checks the request before resuming, then the trusted handler checks it again against the checkpoint before applying it. A single cached service serializes review operations within one process.

[Case state](../src/workflows/state.py) holds the intake, current proposal, active approvals, draft, validation and explicit history. A case UUID is the thread ID. The review version identifies the pending artifact. Approval records include the reviewer, time, corrected value and upstream version map. The draft identifies its source approvals and skill version. The validation and G4 decision refer to that exact draft version. Before approval and export, the backend rechecks G2 roles, G3 sources, citations for each amendment, the full draft and current validation against history. This catches inconsistent state within the application. A person able to rewrite the database could also rewrite its history.

| Return target | Active decisions retained | Work to repeat |
| --- | --- | --- |
| G1 | None | Direction, discovery, planning, drafting and validation |
| G2 | G1 | Discovery, planning, drafting and validation |
| G3 | G1 and G2 | Planning, drafting and validation |
| Wording edit at G4 | G1 through G3 | Diff, validation and approval |

History remains in the same case. Checkpoints support recovery and do not substitute for the explicit event list. Cases with no eligible amendment remain at review. The POC has no separate no-change outcome.

### Review limits

- **G1** accepts text. In the offline example, missing or conflicting hours and starting events trigger separate questions. A pending question clears the default selection. The backend checks the chosen direction for a single positive duration and, for a clarification, one recognised event. It binds the questions and approved wording to the current decision. The optional model route requires an answer for each question it raises. Only the reviewer’s instructions and answers go into the effective direction. Reopening G1 retires the earlier answers with the approval.
- **Limitations** · The mock recognises a few English expressions. It cannot adjudicate exceptions, negation or evidence conflicts in general. The model can omit a question and text checks cannot determine whether each answer is substantively adequate. Neither route has calibrated confidence thresholds. Use the [pilot protocol](Evaluation.md) to measure missed questions and avoidable interruptions. Policy document uploads remain future work.
- **G2 and G3** use a bounded snapshot. Role changes require renewed G2 approval. Scoped hits are checked against that snapshot before exact lookup. References can inform review but cannot be targets. Each G3 panel pairs the original and selected evidence with the planned change and rationale. A single approval covers every selected row. The 12-passage cap remains. Test reviewer fatigue and omissions separately from software correctness.
- **G4** presents original and proposed wording side by side, with affected findings at the provision and a summary above. The reviewer can edit multiple rows and submit them for one fresh validation. A pending edit disables approval. A reviewer can acknowledge findings, request revision or reopen an earlier decision. Structural errors cannot be acknowledged away. Completed cases are read-only. Large-document Word editing remains future work.

### Review interface

Construct one `Workflow(database)` using the local SQLite path. Omitting the path selects in-memory checkpoints for tests. The [Streamlit example](../streamlit_app.py) keeps only presentation inputs and the selected case in the session. Use the backend state returned by each operation.

| Operation | Inputs and result |
| --- | --- |
| `create_case` | Keyword arguments `intent`, optional `preferred`, `constraints`, `mode` and `consent`. Returns the first review or blocked state. |
| `get_case(case_id)` | A copy of state including `gate`, `version`, `status`, allowed `actions`, proposal, approvals, sources within artifacts, draft, validation, history and any error |
| `submit_review` | Keyword arguments `case_id`, `gate`, `version`, `reviewer`, `action`, `payload`. Use the ticket from the displayed review. Invalid submissions raise ValueError before consuming the pause. |
| `reopen_gate` | Same case, gate, version and reviewer plus earlier `target` and optional `feedback`. Returns the replacement review or a blocked stage. |
| `resume_case(case_id)` | Loads the saved case, continuing interrupted computation when needed. Pending reviews still require a decision. |
| `export_case(case_id)` | Returns a JSON-compatible proposed amendment only after backend checks of current G4 approval. |

[Word export](../src/workflows/word.py) takes an approved case snapshot from `get_case`. `approved_documents(state)` applies the backend approval checks and returns clean and visual redline DOCX bytes from the same draft. Both are affected-provision extracts. If text cannot be represented in Word, JSON remains available. See [ADR 0009](decisions/0009-word-proposals.md) for Track Changes, reconciliation and renewed validation.

Approval payloads carry `direction` at G1 (plus `answers` in question order when the model asks for clarification), `documents` at G2, `entries` at G3 and `acknowledge` at G4. A revision takes `feedback`, an edit takes a `wording` map keyed by planned provision ID and retry takes an empty object. See the [boundary models](../src/workflows/state.py) and [review handler](../src/workflows/review.py). Only the handler creates approvals. No model receives case operations or full state.

### Source and role contracts

- [Sources](../src/retrieval/sources.py) supports `search_corpus(query, limit)`, `search_documents(query, documents, limit)` and `fetch_provision(document, edition, provision)`. In the synthetic catalog, `INC@1` identifies a document edition and `INC@1:2.1` identifies an exact provision and citation. Results include title, source, location and text. A stage can search once and resolve up to 12 hits per attempt. The mock uses complete passages. The optional `ReviewedSources` adapter resolves ranked keys against a checked list of originals. The [integration contract](Retrieval.md) describes the provider mapping still required for public PDFs. The separate `search_index` bridge exposes existing excerpts for discovery only.
- [Roles](../src/agents/roles.py) consumes stage-specific fields, returning only a validated proposal. Interpretation gets the intake, discovery gets a direction and evidence, planning gets scoped originals and references, drafting gets approved changes, source context, document roles, revision feedback and guidance. Validation sees the approved context and current draft. The mock checks the reporting period, starting event, mandatory duty, materiality and related escalation timing. These rules apply only to the synthetic example. Code checks the planned target set, evidence IDs, original text and version dependencies. Only substantive findings are delegated to the validation role.
- The graph selects trusted [drafting](../src/agents/drafting.md) and [validation](../src/agents/validation.md) instructions and records their SHA-256 identifiers. The model receives the content separately from untrusted excerpts. Mock responses use fixed rules and do not measure the effect of those instructions.
- The graph limits each invocation to ten steps. Exhausted attempts block progress. An explicit retry can make another bounded set of calls. Credentials, service clients and model tools stay outside case state. Do not enable external tracing for case content.
