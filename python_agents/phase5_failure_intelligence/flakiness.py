from __future__ import annotations

def is_flaky(pass_count: int, fail_count: int, threshold: float = 0.15, min_runs: int = 5) -> bool:
    total = pass_count + fail_count
    if total < min_runs:
        return False
    return fail_count / total >= threshold
