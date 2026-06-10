from __future__ import annotations
from dataclasses import dataclass, asdict

@dataclass
class ValidationGate:
    area: str
    agent: str
    llm_mode: str
    metric: str
    threshold: str
    owner: str
    status: str = 'not_run'


def default_matrix() -> list[ValidationGate]:
    return [
        ValidationGate('Requirement quality', 'Requirements Agent', 'Direct API', 'manual agreement', '>=85%', 'RAG Lead'),
        ValidationGate('Architecture compliance', 'Generation Agent', 'Codex CLI + No LLM validator', 'validator pass', '100%', 'Playwright Lead'),
        ValidationGate('Locator reuse', 'Generation Agent', 'Codex CLI', 'reuse existing when available', '>=90%', 'Playwright Lead'),
        ValidationGate('Failure classification', 'Failure Analysis', 'Direct API', 'golden-set accuracy', '>=80%', 'AI Reliability Lead'),
        ValidationGate('Self healing', 'Self-Healing Agent', 'Direct API + Codex CLI', 'auto-fix pass rate', '>=70%', 'AI Reliability Lead'),
        ValidationGate('Cost guard', 'All LLM agents', 'No LLM policy checks', 'budget breach blocked', '100%', 'Platform Lead'),
    ]


def matrix_as_dict() -> list[dict]:
    return [asdict(x) for x in default_matrix()]
