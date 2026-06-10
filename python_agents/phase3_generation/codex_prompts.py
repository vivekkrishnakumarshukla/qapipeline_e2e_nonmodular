from __future__ import annotations
import json
from python_agents.shared.schemas import FrameworkCatalog, TestScenario


def generation_prompt(scenario: TestScenario, catalog: FrameworkCatalog) -> str:
    return f'''
You are the Codex CLI coding brain for an enterprise Playwright TypeScript framework.

MISSION:
Generate or update Playwright test automation for the scenario below, but DO NOT generate isolated scripts.
You must enforce the enterprise reusable architecture:

    tests/generated/<feature>.spec.ts -> pages/<PageName>.ts -> pageObjects/<PageName>.ts

SCENARIO JSON:
{scenario.model_dump_json(indent=2)}

CURRENT FRAMEWORK CATALOG JSON:
{catalog.model_dump_json(indent=2)}

MANDATORY RULES:
1. First inspect only the relevant files from the catalog. Do not blindly read the whole repository.
2. Reuse existing page methods from pages/<PageName>.ts when they already satisfy the Gherkin step.
3. Reuse existing locators from pageObjects/<PageName>.ts if matching locators already exist.
4. If a locator is missing, add it ONLY to pageObjects/<PageName>.ts.
5. If a reusable business action/assertion is missing, add it ONLY to pages/<PageName>.ts.
6. test.spec.ts must call page methods only. It must not call page.locator/getByRole/getByText/getByTestId directly.
7. test.spec.ts must not import pageObjects.
8. pages/<PageName>.ts must import from pageObjects/<PageName>.ts and call locator getters from that class.
9. pageObjects/<PageName>.ts must contain locator getters only; no business workflow methods.
10. Selector priority: getByTestId > getByRole > getByLabel > getByPlaceholder > stable CSS > XPath only if unavoidable.
11. Never use waitForTimeout, test.only, test.skip.
12. Include traceability comment: // Source: {scenario.source_id}
13. Use tags from the scenario where appropriate.
14. After editing, run:
    pnpm --filter @qa/sample-framework typecheck
    python -m python_agents.phase3_generation.playwright_architecture_validator --repo qa-framework
15. If validation fails, fix the files until validation passes.

EXPECTED OUTPUT:
- Updated/created pageObjects files.
- Updated/created pages files.
- Updated/created tests/generated spec file.
- TypeScript validation passes.
- Architecture validation passes.
'''


def repair_prompt(validation_report_json: str) -> str:
    return f'''
The generated Playwright code violated the enterprise architecture rules.
Fix only the reported issues and keep the same scenario coverage.

VALIDATION REPORT:
{validation_report_json}

Rules to restore:
- spec.ts -> pages.ts -> pageObjects.ts
- no selectors in spec files
- no pageObjects imports in spec files
- no raw selectors in pages files
- locators belong in pageObjects only
- run typecheck and architecture validator after repairs
'''
