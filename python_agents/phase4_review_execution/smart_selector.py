from __future__ import annotations
from pathlib import Path


def affected_tests(changed_files: list[str]) -> list[str]:
    """No-LLM mapping from changed pages/src files to candidate specs."""
    tests: set[str] = set()
    for f in changed_files:
        p = Path(f)
        stem = p.stem.lower().replace('page', '')
        if 'pages' in p.parts or 'pageObjects' in p.parts:
            tests.add(f'tests/generated/{stem}.spec.ts')
        if str(f).endswith('.spec.ts'):
            tests.add(f)
    return sorted(tests)
