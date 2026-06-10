from __future__ import annotations
import subprocess
from pathlib import Path
from python_agents.shared.codex_runner import CodexRunner
from python_agents.phase3_generation.playwright_architecture_validator import validate_repo

class CodeReviewAgent:
    def __init__(self, repo_path: str | Path):
        self.repo_path = Path(repo_path).resolve()

    def review(self) -> dict:
        report = validate_repo(self.repo_path)
        if not report.ok:
            return {'ok': False, 'reason': 'architecture_validation_failed', 'issues': [i.model_dump() for i in report.issues]}
        lint = subprocess.run(['pnpm', '--filter', '@qa/sample-framework', 'typecheck'], capture_output=True, text=True)
        if lint.returncode != 0:
            return {'ok': False, 'reason': 'typecheck_failed', 'stdout': lint.stdout, 'stderr': lint.stderr}
        prompt = '''
Review the generated Playwright files changed in qa-framework.
Focus on maintainability, flaky patterns, page-object reuse, assertions, and traceability.
Do not edit files in this review step. Produce a concise review summary with PASS/BLOCK decision.
'''
        codex = CodexRunner(workspace=Path('.').resolve())
        result = codex.run(prompt, output_name='code_review.md')
        return {'ok': result.ok, 'summary_path': result.final_message_path, 'stdout': result.stdout[-2000:]}
