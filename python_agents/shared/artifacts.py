from pathlib import Path
from .config import settings
import json
from typing import Any

class ArtifactStore:
    def __init__(self, root: Path | None = None):
        self.root = Path(root or settings.artifact_root)
        self.root.mkdir(parents=True, exist_ok=True)

    def write_json(self, relative: str, data: Any) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')
        return path

    def read_json(self, relative: str) -> Any:
        return json.loads((self.root / relative).read_text(encoding='utf-8'))

artifact_store = ArtifactStore()
