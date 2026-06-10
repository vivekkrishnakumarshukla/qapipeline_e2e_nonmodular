from __future__ import annotations
import subprocess, json
from pathlib import Path
from datetime import datetime
from python_agents.shared.artifacts import artifact_store

class ExecutionAgent:
    """No-LLM deterministic Playwright execution."""
    def __init__(self, repo_path: str | Path):
        self.repo_path = Path(repo_path).resolve()

    def run(self, project: str = 'chromium', shard: str | None = None) -> dict:
        cmd = ['pnpm', 'exec', 'playwright', 'test', f'--project={project}', '--reporter=json']
        if shard:
            cmd.append(f'--shard={shard}')
        proc = subprocess.run(cmd, cwd=str(self.repo_path), capture_output=True, text=True)
        result = {
            'timestamp': datetime.utcnow().isoformat(),
            'exit_code': proc.returncode,
            'project': project,
            'shard': shard,
            'stdout_tail': proc.stdout[-4000:],
            'stderr_tail': proc.stderr[-4000:],
        }
        artifact_store.write_json('execution/latest_execution.json', result)
        return result
