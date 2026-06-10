from __future__ import annotations
import argparse, json
from pathlib import Path
from rich.console import Console
from .failure_classifier import classify_failure
from .self_healing_agent import SelfHealingAgent

console = Console()

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True)
    parser.add_argument('--results', required=False)
    parser.add_argument('--test-name', default='unknown-test')
    parser.add_argument('--error', default='No results file provided')
    args = parser.parse_args()
    error = args.error
    if args.results and Path(args.results).exists():
        error = Path(args.results).read_text(encoding='utf-8', errors='ignore')[:4000]
    fc = classify_failure('latest', args.test_name, error)
    console.print_json(fc.model_dump_json())
    if fc.auto_healable:
        heal = SelfHealingAgent(args.repo).heal_selector_failure(args.test_name, error)
        console.print_json(json.dumps(heal))

if __name__ == '__main__':
    main()
