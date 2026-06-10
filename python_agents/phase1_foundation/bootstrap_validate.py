from __future__ import annotations
import sys
from pathlib import Path
from rich.console import Console
from python_agents.shared.bus import AgentBus
from python_agents.shared.db import init_db
from python_agents.shared.config import settings

console = Console()

def validate_paths() -> None:
    settings.artifact_root.mkdir(parents=True, exist_ok=True)
    console.print(f'[green]Artifact root OK:[/] {settings.artifact_root.resolve()}')


def validate_redis() -> None:
    bus = AgentBus()
    if not bus.health():
        raise RuntimeError('Redis ping failed')
    console.print('[green]Redis OK[/]')


def validate_db() -> None:
    init_db()
    console.print('[green]Postgres schema OK[/]')


def validate_codex_optional() -> None:
    import subprocess
    result = subprocess.run(['codex', 'doctor'], capture_output=True, text=True)
    if result.returncode != 0:
        console.print('[yellow]Codex doctor did not pass. Phase 3 will fail until Codex is authenticated/configured.[/]')
        console.print(result.stdout[-1000:] or result.stderr[-1000:])
    else:
        console.print('[green]Codex doctor OK[/]')


def main() -> None:
    try:
        validate_paths()
        validate_redis()
        validate_db()
        validate_codex_optional()
        console.print('[bold green]Phase 1 foundation validation complete.[/]')
    except Exception as e:
        console.print(f'[bold red]Foundation validation failed:[/] {e}')
        sys.exit(1)

if __name__ == '__main__':
    main()
