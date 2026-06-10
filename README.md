# Enterprise AI QA Pipeline - Phase-wise Modular Source Code

This repository is an enterprise-ready starter implementation for an AI/LLM-powered QA automation pipeline using:

- **Codex CLI as the LLM brain** for repository-aware code generation, patching, review, POM updates and k6 generation.
- **Direct API** only when the system needs structured JSON for routing decisions, validation, classification or reporting payloads.
- **No LLM** for deterministic orchestration, execution, transport, registry, validation, health checks, CI gates and data movement.

The pipeline is intentionally modular. Each phase can be developed by a separate team as long as the shared event contracts, artifact contracts and exit gates are respected.

---

## 0. Enterprise Playwright Reusability Rule

The generated Playwright tests must always follow this architecture:

```text
tests/generated/<feature>.spec.ts
        ↓ calls only page methods
pages/<PageName>.ts
        ↓ calls only locators from page object file
pageObjects/<PageName>.ts
        ↓ owns all locator definitions
```

Strict rules:

1. `spec.ts` files must not contain raw selectors, `page.locator`, `getByRole`, `getByText`, `getByTestId`, XPath or CSS locators.
2. `spec.ts` files must import only from `pages/*`, never from `pageObjects/*`.
3. `pages/<PageName>.ts` files contain business actions and assertions. They must reuse existing page methods before creating new ones.
4. `pageObjects/<PageName>.ts` files own locators only. Locator priority is:
   `getByTestId` → `getByRole` → `getByLabel` → `getByPlaceholder` → stable CSS → XPath only as a last resort.
5. During generation, the repo scanner creates a framework catalog. Codex must read that catalog and reuse available locators/methods first.
6. The architecture validator blocks any generated test violating this contract.

---

## 1. Phase-wise modules

| Phase | Module | LLM Mode | Purpose |
|---|---|---|---|
| Phase 1 | Foundation & Contracts | No LLM | Docker services, event bus, schema contracts, DB, config, health checks |
| Phase 2 | Requirement Intake & RAG | Direct API + No LLM | Ingest Jira/SRS/PDF/Confluence, quality gate, scenario normalization, vector indexing |
| Phase 3 | Framework Intelligence & Test Generation | Codex CLI + No LLM | Scan framework, generate reusable Playwright code, validate architecture |
| Phase 4 | Review, PR & Execution | Codex CLI + No LLM | Static review, PR creation, sharded execution, smart test selection |
| Phase 5 | Failure Intelligence & Self-Healing | Direct API + Codex CLI + No LLM | Failure classification, selector healing, RCA, flakiness quarantine |
| Phase 6 | Reporting, Model Validation & Governance | Direct API + No LLM | Dashboards, Slack/Confluence/PDF, model validation matrix, cost governance |

---

## 2. Quick Start on Windows

Recommended: Windows + WSL2 Ubuntu for Linux-native Python/Node tooling.

### Step 1: Install base tools

```bash
# Node 20+
node -v

# pnpm
npm install -g pnpm

# Python 3.11/3.12
python --version

# Codex CLI: use official installer or your enterprise managed installer.
codex doctor
```

### Step 2: Configure secrets

Copy environment template:

```bash
cp .env.example .env
```

Minimum required for local phase 1-4:

```bash
OPENAI_API_KEY=...
REDIS_URL=redis://localhost:6379
DATABASE_URL=postgresql+psycopg://qa:qa_secret@localhost:5432/qa_pipeline
CHROMA_HOST=localhost
CHROMA_PORT=8000
BASE_URL=https://your-staging-app-url
PLAYWRIGHT_REPO_PATH=./qa-framework
```

Optional enterprise integrations:

```bash
ANTHROPIC_API_KEY=...       # Direct API structured classification/reporting
GITHUB_TOKEN=...            # PR creation
JIRA_URL=...
JIRA_USERNAME=...
JIRA_API_TOKEN=...
CONFLUENCE_URL=...
SLACK_BOT_TOKEN=...
BROWSERSTACK_USERNAME=...
BROWSERSTACK_ACCESS_KEY=...
PERCY_TOKEN=...
SNYK_TOKEN=...
LANGFUSE_PUBLIC_KEY=...
LANGFUSE_SECRET_KEY=...
```

### Step 3: Start infrastructure

```bash
docker compose -f infra/docker/docker-compose.yml up -d
```

### Step 4: Install dependencies

```bash
python -m venv .venv
source .venv/bin/activate   # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt

pnpm install
pnpm --filter @qa/sample-framework install
pnpm --filter @qa/sample-framework exec playwright install chromium
```

### Step 5: Validate phase 1

```bash
python -m python_agents.phase1_foundation.bootstrap_validate
```

### Step 6: Ingest requirements - phase 2

```bash
python -m python_agents.phase2_intake.main --input samples/requirements/login_story.json
```

### Step 7: Generate reusable Playwright tests - phase 3

```bash
python -m python_agents.phase3_generation.main \
  --scenario samples/requirements/login_story.json \
  --repo qa-framework
```

This will:

1. Scan `qa-framework/pages`, `qa-framework/pageObjects`, and existing specs.
2. Build `artifacts/framework_catalog.json`.
3. Invoke Codex CLI with strict reuse rules.
4. Validate that `spec.ts -> pages.ts -> pageObjects.ts` is followed.
5. Run TypeScript compile and Playwright architecture validation.

### Step 8: Review and execute - phase 4

```bash
python -m python_agents.phase4_review_execution.main --repo qa-framework --mode review
python -m python_agents.phase4_review_execution.main --repo qa-framework --mode execute --project chromium
```

### Step 9: Failure analysis and healing - phase 5

```bash
python -m python_agents.phase5_failure_intelligence.main --repo qa-framework --results qa-framework/test-results/results.json
```

### Step 10: Reporting and validation - phase 6

```bash
python -m python_agents.phase6_reporting_validation.main --repo qa-framework
```

---

## 3. Enterprise licensing notes

This repository intentionally uses best-in-class enterprise tools where appropriate:

- Docker Desktop may need a paid subscription for larger commercial organizations. Procurement should confirm company eligibility before enterprise rollout.
- BrowserStack, Percy, Snyk, Slack, Jira/Confluence, Langfuse Cloud and GitHub Enterprise may require paid plans depending on usage and organization type.
- The code does not replace those tools with alternatives; it exposes adapters and environment variables so enterprise admins can enable official services.
- For Docker runtime in CI/Kubernetes, use your organization-approved Docker subscription, Docker Engine/Linux nodes, or enterprise container platform according to your procurement policy.

---

## 4. Important commands

```bash
# Generate framework catalog only
python -m python_agents.phase3_generation.repo_scanner --repo qa-framework --out artifacts/framework_catalog.json

# Validate architecture only
python -m python_agents.phase3_generation.playwright_architecture_validator --repo qa-framework

# Run all tests
pnpm --filter @qa/sample-framework test

# Run TypeScript validation
pnpm --filter @qa/sample-framework typecheck
```

---

## 5. What is production-ready vs extension point?

Included production-ready patterns:

- Typed cross-phase event contracts.
- Strict Playwright architecture validator.
- Codex CLI non-interactive runner.
- Phase-wise entry points.
- Redis event bus wrapper.
- Requirement quality gate.
- Framework scanner and reusable catalog.
- Test execution wrapper with retry disabled.
- Model validation matrix skeleton.

Extension points to connect in your enterprise:

- Real Jira/Confluence ingestion.
- Real GitHub PR creation using organization rules.
- Real Slack/Confluence/PDF reporting templates.
- Real BrowserStack/Percy/Snyk credentials.
- Real Datadog/Splunk/Grafana dashboards.
- Real model evaluation dataset and golden failure set.
