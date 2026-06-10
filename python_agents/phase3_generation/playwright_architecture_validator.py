from __future__ import annotations
import argparse, re, sys
from pathlib import Path
from rich.console import Console
from python_agents.shared.schemas import ValidationIssue, ValidationReport

console = Console()

RAW_SELECTOR_PATTERNS = [
    r'\.locator\(', r'\.getByRole\(', r'\.getByText\(', r'\.getByTestId\(', r'\.getByLabel\(',
    r'xpath\s*=', r'css\s*=', r'//\w+', r'\$\(',
]


def rel(path: Path, repo: Path) -> str:
    try:
        return str(path.relative_to(repo))
    except Exception:
        return str(path)


def validate_spec(path: Path, repo: Path) -> list[ValidationIssue]:
    text = path.read_text(encoding='utf-8', errors='ignore')
    issues: list[ValidationIssue] = []
    r = rel(path, repo)
    if '../pageObjects' in text or 'pageObjects/' in text:
        issues.append(ValidationIssue(severity='error', file_path=r, message='Spec must not import pageObjects directly.'))
    for pat in RAW_SELECTOR_PATTERNS:
        if re.search(pat, text):
            issues.append(ValidationIssue(severity='error', file_path=r, message=f'Spec contains raw selector/API pattern: {pat}'))
    if 'waitForTimeout' in text:
        issues.append(ValidationIssue(severity='error', file_path=r, message='waitForTimeout is forbidden.'))
    if 'test.only' in text:
        issues.append(ValidationIssue(severity='error', file_path=r, message='test.only is forbidden.'))
    if re.search(r'\bpage\.(?!close|context)', text):
        issues.append(ValidationIssue(severity='warning', file_path=r, message='Spec appears to call Playwright page directly; prefer page class methods.'))
    return issues


def validate_page(path: Path, repo: Path) -> list[ValidationIssue]:
    text = path.read_text(encoding='utf-8', errors='ignore')
    issues: list[ValidationIssue] = []
    r = rel(path, repo)
    if path.name == 'BasePage.ts':
        return []
    if '../pageObjects' not in text and 'pageObjects/' not in text:
        issues.append(ValidationIssue(severity='error', file_path=r, message='Page class must import its pageObjects file.'))
    for pat in RAW_SELECTOR_PATTERNS:
        if re.search(pat, text):
            issues.append(ValidationIssue(severity='error', file_path=r, message=f'Page class must not define raw locators; found pattern: {pat}'))
    return issues


def validate_page_object(path: Path, repo: Path) -> list[ValidationIssue]:
    text = path.read_text(encoding='utf-8', errors='ignore')
    issues: list[ValidationIssue] = []
    r = rel(path, repo)
    if 'Locator' not in text:
        issues.append(ValidationIssue(severity='warning', file_path=r, message='PageObject file has no Locator definitions.'))
    if re.search(r'async\s+\w+\s*\(', text):
        issues.append(ValidationIssue(severity='error', file_path=r, message='PageObject must not contain async business methods. Use pages/<PageName>.ts.'))
    return issues


def validate_repo(repo_path: str | Path) -> ValidationReport:
    repo = Path(repo_path).resolve()
    issues: list[ValidationIssue] = []
    for spec in (repo / 'tests' / 'generated').glob('**/*.spec.ts'):
        issues.extend(validate_spec(spec, repo))
    for page in (repo / 'pages').glob('*.ts'):
        issues.extend(validate_page(page, repo))
    for po in (repo / 'pageObjects').glob('*.ts'):
        issues.extend(validate_page_object(po, repo))
    ok = not any(i.severity == 'error' for i in issues)
    return ValidationReport(ok=ok, issues=issues)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True)
    args = parser.parse_args()
    report = validate_repo(args.repo)
    if report.ok:
        console.print('[bold green]Architecture validation passed.[/]')
    else:
        console.print('[bold red]Architecture validation failed.[/]')
    for issue in report.issues:
        color = 'red' if issue.severity == 'error' else 'yellow'
        console.print(f'[{color}]{issue.severity.upper()}[/] {issue.file_path}: {issue.message}')
    print(report.model_dump_json(indent=2))
    sys.exit(0 if report.ok else 2)

if __name__ == '__main__':
    main()
