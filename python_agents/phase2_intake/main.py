from __future__ import annotations
import argparse
from rich.console import Console
from .document_loader import load_requirement
from .requirements_agent import ingest_requirement

console = Console()

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    story = load_requirement(args.input)
    scenario = ingest_requirement(story)
    if scenario:
        console.print(f'[green]Ingested scenario:[/] {scenario.title} | score={scenario.quality_score.overall}')
    else:
        console.print('[yellow]Requirement skipped due to low quality.[/]')

if __name__ == '__main__':
    main()
