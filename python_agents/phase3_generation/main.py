from __future__ import annotations
import argparse, json
from pathlib import Path
from rich.console import Console
from python_agents.shared.schemas import TestScenario, QualityScore
from python_agents.phase2_intake.requirements_agent import normalize_to_scenario
from python_agents.phase2_intake.document_loader import load_requirement
from .generator_agent import TestGenerationAgent

console = Console()

def load_scenario(path: str) -> TestScenario:
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if 'quality_score' in data and 'source_id' in data and 'gherkin' in data:
        return TestScenario.model_validate(data)
    return normalize_to_scenario(data)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--scenario', required=True)
    parser.add_argument('--repo', required=True)
    args = parser.parse_args()
    scenario = load_scenario(args.scenario)
    console.print(f'[cyan]Generating reusable Playwright automation for:[/] {scenario.title}')
    TestGenerationAgent(args.repo).generate(scenario)
    console.print('[bold green]Phase 3 generation completed.[/]')

if __name__ == '__main__':
    main()
