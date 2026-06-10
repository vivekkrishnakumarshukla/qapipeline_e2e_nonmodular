# Model Validation Matrix

| Validation Area | Agent | LLM Mode | Dataset | Metric | Gate |
|---|---|---|---|---|---|
| Requirement quality scoring | Requirements Agent | Direct API | 50 approved + 50 rejected stories | Precision/recall vs manual quality labels | >= 85% agreement |
| Scenario normalization | Requirements Agent | Direct API/No LLM | Jira/SRS/PDF examples | Valid schema + traceability | 100% schema valid |
| Playwright architecture compliance | Generator Agent | Codex CLI + No LLM validator | 30 generated features | No direct locator in spec, correct imports, typecheck | 100% validator pass |
| Locator reuse | Generator Agent | Codex CLI | Existing framework catalog | Existing locator/method reused when available | >= 90% reuse |
| Failure classification | Failure Analysis | Direct API | Golden set of failed traces/screenshots | Classification accuracy | >= 80% |
| Self-healing | Self-Healing | Direct API + Codex CLI | Selector-failure sample set | Auto-fix pass rate | >= 70% |
| RCA | Root Cause Agent | Direct API + No LLM | Known regression commits | Correct regression commit | >= 75% |
| Reporting | Reporting Agent | Direct API + No LLM | Historical execution data | Metric correctness | 100% deterministic metric accuracy |
| Cost guard | All LLM agents | No LLM policy | Simulated high-volume run | Budget breach blocked | 100% blocked |
