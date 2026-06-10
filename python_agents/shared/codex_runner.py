from __future__ import annotations
import subprocess
from pathlib import Path
from .config import settings
from .schemas import CodexRunResult

class CodexRunner:
    """Enterprise-safe Codex CLI wrapper.

    Uses non-interactive `codex exec` for automation. The default sandbox is
    workspace-write, which lets Codex edit files only inside the workspace.
    Do not use danger-full-access unless the runner is already isolated by a VM/container.
    """
    def __init__(self, workspace: Path, model: str | None = None):
        self.workspace = Path(workspace).resolve()
        self.model = model or settings.codex_model

    def run(self, prompt: str, timeout_seconds: int | None = None, output_name: str = 'codex_last_message.md') -> CodexRunResult:
        self.workspace.mkdir(parents=True, exist_ok=True)
        output_path = self.workspace / '.codex' / output_name
        output_path.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            'codex', 'exec',
            '--cd', str(self.workspace),
            '--ask-for-approval', settings.codex_approval,
            '--sandbox', settings.codex_sandbox,
            '--model', self.model,
            '--output-last-message', str(output_path),
            prompt,
        ]
        result = subprocess.run(
            cmd,
            cwd=str(self.workspace),
            text=True,
            capture_output=True,
            timeout=timeout_seconds or settings.codex_timeout_seconds,
        )
        return CodexRunResult(
            ok=result.returncode == 0,
            exit_code=result.returncode,
            stdout=result.stdout,
            stderr=result.stderr,
            final_message_path=str(output_path) if output_path.exists() else None,
        )
