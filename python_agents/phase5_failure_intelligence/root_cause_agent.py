from __future__ import annotations
import subprocess
from pathlib import Path

class RootCauseAgent:
    """Programmatic RCA skeleton.

    Direct API can summarize RCA, but git/test loops remain deterministic.
    """
    def __init__(self, repo_path: str | Path):
        self.repo_path = Path(repo_path).resolve()

    def last_commits(self, count: int = 10) -> list[str]:
        out = subprocess.run(['git', 'log', f'-{count}', '--pretty=%H'], cwd=self.repo_path, capture_output=True, text=True)
        return [x for x in out.stdout.splitlines() if x]
