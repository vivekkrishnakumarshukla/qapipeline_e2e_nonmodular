from __future__ import annotations
import json
from pathlib import Path
from python_agents.shared.codex_runner import CodexRunner
from python_agents.shared.schemas import TestScenario, AgentMessage
from python_agents.shared.event_names import EventNames
from python_agents.shared.bus import AgentBus
from python_agents.shared.config import settings
from python_agents.shared.artifacts import artifact_store
from .repo_scanner import build_catalog
from .codex_prompts import generation_prompt, repair_prompt
from .playwright_architecture_validator import validate_repo

class TestGenerationAgent:
    def __init__(self, repo_path: str | Path, bus: AgentBus | None = None):
        self.repo_path = Path(repo_path).resolve()
        self.bus = bus or AgentBus()

    def generate(self, scenario: TestScenario) -> None:
        catalog = build_catalog(self.repo_path)
        catalog_path = artifact_store.write_json('framework_catalog.json', catalog.model_dump())
        prompt = generation_prompt(scenario, catalog)
        runner = CodexRunner(workspace=Path('.').resolve())
        result = runner.run(prompt, output_name=f'generate_{scenario.source_id}.md')
        if not result.ok:
            raise RuntimeError(f'Codex generation failed: {result.stderr[-2000:]}')

        report = validate_repo(self.repo_path)
        attempts = 1
        while not report.ok and attempts < settings.max_codex_invocations_per_feature:
            repair = runner.run(repair_prompt(report.model_dump_json(indent=2)), output_name=f'repair_{scenario.source_id}_{attempts}.md')
            if not repair.ok:
                raise RuntimeError(f'Codex repair failed: {repair.stderr[-2000:]}')
            report = validate_repo(self.repo_path)
            attempts += 1

        artifact_store.write_json(f'validation_reports/{scenario.source_id}.json', report.model_dump())
        self.bus.publish('stream:phase3', AgentMessage(
            event_name=EventNames.GENERATION_DONE,
            phase='phase3_generation',
            agent_id='test-generation-agent',
            type='done' if report.ok else 'error',
            payload={
                'scenario_id': scenario.id,
                'source_id': scenario.source_id,
                'catalog_path': str(catalog_path),
                'validation_ok': report.ok,
                'issues': [i.model_dump() for i in report.issues],
            }
        ))
        if not report.ok:
            raise RuntimeError('Generation completed but architecture validation failed. See artifacts/validation_reports.')
