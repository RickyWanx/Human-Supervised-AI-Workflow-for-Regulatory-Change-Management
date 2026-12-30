# Human-Supervised Agentic Workflow for Regulatory Change Management

Emerging risks can prompt changes to rules across sectors. The proposed workflow helps regulators translate consultations and standards into new or revised local provisions. Banks and other regulated entities can use the same four review gates to update internal policies when local requirements change. The local prototype demonstrates amendments to existing provisions. A reviewer decides policy direction, document roles, the provision plan and the exact wording. The pilot will assess whether the workflow selects the same provisions as the Hong Kong Monetary Authority and drafts changes that match the wording and effect of its published amendments to the Supervisory Policy Manual. [Detailed Project Plan](docs/reports/detailed-plan/Detailed-Project-Plan.pdf) · [Editable source](docs/reports/detailed-plan/Plan.md)

**Use public or synthetic material only.** The default demonstration uses a scripted incident-reporting example. It works offline after installation. It requires no API key, embedding model, PDF corpus or vector database.

## Run locally

Use Python 3.12 from the repository root. On macOS or Linux, run

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-poc.txt
python -m streamlit run streamlit_app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false
```

On Windows PowerShell, use `py -3.12 -m venv .venv` and `.\.venv\Scripts\Activate.ps1` for the first two commands. If the project environment already exists, activate it and continue with installation.

Open [the local review app](http://127.0.0.1:8501). Keep it on localhost. One process and a trusted reviewer are assumed. The reviewer label records attribution without authenticating anyone.

## Walk through a case

1. **Create.** Set the reviewer label. Keep **Offline mock**, use the prefilled 24-hour reporting example and choose **Start review**. Copy the full case ID from the sidebar. For multiple options, try “Improve incident reporting” instead.
2. **G1 · Policy direction.** Inspect assumptions and questions. When a question appears, select an option or enter a direction resolving it. Approval starts discovery.
3. **G2 · Document scope.** Add or remove items in **Documents under review**, expand evidence and correct classifications and reasons. Keep Incident reporting as **amend** and Operational response as **reference** for the sample. Only amendment documents can be edited. Excluded documents stay out of drafting.
4. **G3 · Amendment plan.** Review each selected original, proposed change and rationale. Include the target and all evidence needed for each change. Approve the plan to generate wording and run validation.
5. **G4 · Draft approval.** Check the original, replacement, diff, rationale, citations and findings. The sample flags a 48-hour internal escalation deadline. Inspect that issue before deciding. Use **Edit wording**, leave the text field and choose **Save edits and validate**. Alternatively, open **Request revision or clarification**, enter “use shall” and choose **Request revision**. Each revision creates a new version.
6. **Return and resume.** Before final approval, open **Return to an earlier gate**, select G1 and confirm **Return to G1**. Reapprove the affected decisions. Expand **Review and draft history** to inspect earlier versions. To test recovery, stop the server with Ctrl+C, rerun the Streamlit command, paste the case ID and choose **Resume case**. Only submitted actions persist.
7. **Export.** Resolve or explicitly acknowledge findings, then choose **Approve exact draft** and **Export approved proposal**. The JSON contains the current approvals, source records, wording, diff and validation. Download clean and visual redline DOCX extracts of the same version. Full review history stays local. Completed cases are read-only. No authoritative document is changed.

## Optional model execution

The OpenAI route uses the same synthetic sources. It sends role-specific inputs that may include intent, decisions, approved text, feedback and proposed wording. Use it only with authorization for all case material. Network access and API charges are possible.

Install the SDK with `python -m pip install "openai>=2,<3"`. Set `OPENAI_API_KEY` through your private environment and `OPENAI_MODEL` to an available model supporting structured Responses API outputs. Restart the app, choose **OpenAI** and consent for that case, including later retries and revisions. Never enter credentials in a case. The case records the model name and consent. Resuming requires the same model configuration to make further calls.

The default is two attempts per role including the initial call. Set `POC_ATTEMPTS` to 1–3 before launch. Each SDK request has a 30-second timeout and no automatic SDK retries. `POC_MAX_OUTPUT_TOKENS` defaults to 3500 and accepts 256–8000. Repeated human requests can incur additional costs. There is no billing cap. Failed stages pause with retry and applicable return actions.

## Verification and status

With `requirements-poc.txt` installed, run

```sh
python -m unittest src.evaluations.test_workflow src.evaluations.test_sources src.evaluations.test_word
```

For the separate PDF retrieval prototype and all tests, also run

```sh
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s src/evaluations
python -m src.workflows.rag --help
```

- **Implemented** · LangGraph pauses at four gates, records corrections, invalidates dependent approvals and saves cases in SQLite. Approved proposals export to JSON and Word. Redlining is visual. Word edits cannot be imported.
- **Verified offline** · 62 tests with both dependency sets, including 20 legacy RAG tests. Streamlit AppTest exercised clarification, reapproval, revision, editing, resumption and all three download controls. External model calls used stubs. The minimal install skips three optional checks.
- **Open** · The scripted example uses four documents and five provisions. Public-source integration, model quality, usable scale and formal evaluation remain open. The [retrieval CLI](src/workflows/rag.py) may download a model. Its inferred headings and excerpts cannot establish an amendment baseline. External answering requires `--send-to-openai`.

Case data lives in the Git-ignored `data/poc.sqlite3` and SQLite sidecar files. Protect these local files and downloaded exports. Storage has no tamper-proof audit or production access controls. Schema and scope checks cannot establish policy correctness, citation relevance or immunity to prompt injection. Formal AI evaluation and production deployment are deferred.

## Project documents

- [Proposal, milestones and responsibilities](docs/Proposal.md)
- [Workflow, interface contracts and safety boundaries](docs/Architecture.md)
- [Retrieval integration contract](docs/Retrieval.md)
- [Technical decisions](docs/decisions/)
- [Meeting agendas and minutes](docs/meetings/)
