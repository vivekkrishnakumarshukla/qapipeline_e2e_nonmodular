# Phase Integration Guide

## Phase 1: Foundation & Contracts

**Owner:** Platform developer / DevOps engineer  
**LLM mode:** No LLM  
**Goal:** Bring up the deterministic backbone.

Inputs:
- `.env`
- Docker runtime
- Postgres, Redis, ChromaDB

Outputs:
- Running infrastructure
- Validated schema version
- Event bus connectivity
- Artifact folder

Exit gate:

```bash
python -m python_agents.phase1_foundation.bootstrap_validate
```

No downstream phase should start unless this passes.

---

## Phase 2: Requirement Intake & RAG

**Owner:** Requirement/RAG developer  
**LLM mode:** Direct API only for structured quality scoring; No LLM for parsing, validation and storage.

Rules:
- Every requirement must become a normalized `TestScenario`.
- Low quality stories are skipped or marked `ingest_with_warning`.
- No test code is generated in this phase.
- Publish only structured events.

Outputs:
- `artifacts/normalized_scenarios/*.json`
- ChromaDB scenario entries
- `RequirementIngested` event

Exit gate:

```bash
python -m python_agents.phase2_intake.main --input samples/requirements/login_story.json
```

---

## Phase 3: Framework Intelligence & Test Generation

**Owner:** Playwright automation + AI agent developer  
**LLM mode:** Codex CLI for code generation; No LLM for scanning and validation.

Rules:
- Scan existing framework first.
- Generate `artifacts/framework_catalog.json`.
- Codex must reuse existing locators/methods first.
- Generated code must follow `spec -> pages -> pageObjects`.
- Architecture validator must pass before review.

Exit gate:

```bash
python -m python_agents.phase3_generation.main --scenario samples/requirements/login_story.json --repo qa-framework
```

---

## Phase 4: Review, PR & Execution

**Owner:** CI/CD + QA platform developer  
**LLM mode:** Codex CLI for review summaries and safe patch suggestions; No LLM for execution.

Rules:
- No Playwright retries in config. Failure analysis owns reruns.
- PR cannot be raised if architecture validator fails.
- Generated tests below quality threshold are blocked.

Exit gate:

```bash
python -m python_agents.phase4_review_execution.main --repo qa-framework --mode review
python -m python_agents.phase4_review_execution.main --repo qa-framework --mode execute --project chromium
```

---

## Phase 5: Failure Intelligence & Self-Healing

**Owner:** AI reliability + QA platform developer  
**LLM mode:** Direct API for classification; Codex CLI for repository patching; No LLM for quarantine/rerun decisions.

Rules:
- Classify failure before healing.
- Only selector-related test failures go to self-healing.
- Self-healing patches pageObjects only unless a human approves page method changes.
- Chronically unstable selectors must become PRs asking product team to add `data-testid`.

---

## Phase 6: Reporting, Model Validation & Governance

**Owner:** Platform/reporting/AI governance developer  
**LLM mode:** Direct API for executive summaries; No LLM for metrics computation.

Rules:
- Reports must be metric-grounded.
- Model validation matrix must run on golden datasets.
- Cost usage must be tracked by phase, agent and provider.
