# Architecture Decisions

## ADR-001: Codex CLI as primary code-generation brain

Decision: Use Codex CLI for all repository-aware file generation/editing.

Reason:
- It can inspect, edit and run commands in the workspace.
- It avoids passing large file context repeatedly through direct API calls.
- It is cheaper for code generation loops because the repo context is managed locally and only focused prompts are sent.

Used for:
- Playwright test generation
- Page object creation/update
- Self-healing patches
- Code review summaries
- k6 script generation

## ADR-002: Direct API only for structured routing decisions

Decision: Use Direct API only when the orchestrator needs deterministic JSON/Pydantic output.

Used for:
- Requirement quality score
- Failure classification
- Drift decision
- Report payload generation
- Model validation commentary

## ADR-003: No LLM for deterministic modules

Decision: No LLM for orchestration, execution, health checks, transport, registry, validation and dedup.

Reason:
- Lower cost
- Higher determinism
- Easier auditability
- Lower compliance risk

## ADR-004: Event contracts between phases

Decision: All phases communicate through typed events and artifact references instead of passing large payloads.

Reason:
- Decouples team development
- Makes replay possible
- Reduces token/context cost
- Keeps artifacts auditable

## ADR-005: Playwright layered reusability contract

Decision: Generated code must follow `spec -> pages -> pageObjects` with validators.

Reason:
- Prevents isolated/generated scripts
- Keeps maintainability high
- Supports self-healing in one location
- Improves reuse across enterprise test suites
