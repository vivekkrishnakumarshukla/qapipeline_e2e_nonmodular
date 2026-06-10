from __future__ import annotations
from pathlib import Path
import json, datetime
from python_agents.shared.artifacts import artifact_store
from .model_validation_matrix import matrix_as_dict

class ReportingAgent:
    def __init__(self, repo_path: str | Path):
        self.repo_path = Path(repo_path).resolve()

    def build_daily_report(self) -> dict:
        report = {
            'date': datetime.date.today().isoformat(),
            'repo': str(self.repo_path),
            'summary': 'Daily enterprise AI QA pipeline report',
            'kpis': {
                'architecture_validator': 'run python -m python_agents.phase3_generation.playwright_architecture_validator',
                'test_execution': 'see artifacts/execution/latest_execution.json',
                'model_validation_matrix': matrix_as_dict(),
            },
            'cost_controls': {
                'codex_cli_for_code': True,
                'direct_api_only_for_json_routing': True,
                'no_llm_for_execution_and_validation': True,
            }
        }
        artifact_store.write_json('reports/daily_report.json', report)
        return report
