from __future__ import annotations
import argparse, json
from rich.console import Console
from .code_review_agent import CodeReviewAgent
from .execution_agent import ExecutionAgent

console = Console()

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True)
    parser.add_argument('--mode', choices=['review','execute'], required=True)
    parser.add_argument('--project', default='chromium')
    args = parser.parse_args()
    if args.mode == 'review':
        result = CodeReviewAgent(args.repo).review()
    else:
        result = ExecutionAgent(args.repo).run(project=args.project)
    console.print_json(json.dumps(result))
    if not result.get('ok', result.get('exit_code', 1) == 0):
        raise SystemExit(2)

if __name__ == '__main__':
    main()
