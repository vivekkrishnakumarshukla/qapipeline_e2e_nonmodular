from __future__ import annotations
from pathlib import Path
from python_agents.shared.codex_runner import CodexRunner
from python_agents.phase3_generation.playwright_architecture_validator import validate_repo

class SelfHealingAgent:
    """Codex patches only pageObjects by default.

    This prevents uncontrolled changes in spec files and keeps healing centralized.
    """
    def __init__(self, repo_path: str | Path):
        self.repo_path = Path(repo_path).resolve()

    def heal_selector_failure(self, test_name: str, error: str, screenshot_path: str | None = None) -> dict:
        prompt = f"""
A Playwright selector failure occurred.

Test: {test_name}
Error: {error}
Screenshot path: {screenshot_path}

Patch policy:
1. Inspect the relevant spec only to identify which page method failed.
2. Inspect the relevant pages/<PageName>.ts to identify which pageObject locator is used.
3. Patch ONLY pageObjects/<PageName>.ts unless impossible.
4. Prefer getByTestId > getByRole > getByLabel > getByPlaceholder > stable CSS > XPath last.
5. Do not add raw selectors to specs or pages.
6. Run:
   pnpm --filter @qa/sample-framework typecheck
   python -m python_agents.phase3_generation.playwright_architecture_validator --repo qa-framework
7. If the app needs a data-testid and no reliable selector exists, create a TODO comment in the pageObject and stop. Do not fake a locator.
"""
        result = CodexRunner(workspace=Path('.').resolve()).run(prompt, output_name='self_heal.md')
        report = validate_repo(self.repo_path)
        return {'ok': result.ok and report.ok, 'codex': result.model_dump(), 'validation': report.model_dump()}
