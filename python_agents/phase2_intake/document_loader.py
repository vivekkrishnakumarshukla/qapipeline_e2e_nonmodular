from __future__ import annotations
import json
from pathlib import Path
from typing import Any


def load_requirement(path: str | Path) -> dict[str, Any]:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(p)
    if p.suffix.lower() == '.json':
        return json.loads(p.read_text(encoding='utf-8'))
    if p.suffix.lower() in ['.txt', '.md']:
        text = p.read_text(encoding='utf-8')
        return {'source_id': p.stem, 'title': p.stem.replace('_', ' '), 'description': text, 'acceptance_criteria': text}
    raise ValueError(f'Unsupported input format: {p.suffix}. Add PDF/DOCX parser adapter here for enterprise rollout.')
