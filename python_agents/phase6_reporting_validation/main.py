from __future__ import annotations
import argparse, json
from rich.console import Console
from .reporting_agent import ReportingAgent

console = Console()

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True)
    args = parser.parse_args()
    report = ReportingAgent(args.repo).build_daily_report()
    console.print_json(json.dumps(report))

if __name__ == '__main__':
    main()
