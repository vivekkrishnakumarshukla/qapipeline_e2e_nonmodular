from __future__ import annotations
import argparse, json, re
from pathlib import Path
from python_agents.shared.schemas import FrameworkCatalog, FrameworkLocator, FrameworkMethod

LOCATOR_PATTERNS = [
    (r'(\w+)\s*\(\)\s*:\s*Locator\s*{\s*return\s+this\.page\.(getByTestId|getByRole|getByLabel|getByPlaceholder|locator)\((.*?)\)', 'method'),
    (r'(\w+)\s*=\s*this\.page\.(getByTestId|getByRole|getByLabel|getByPlaceholder|locator)\((.*?)\)', 'property'),
]
METHOD_PATTERN = re.compile(r'async\s+(\w+)\s*\(([^)]*)\)')


def page_name_from_file(path: Path) -> str:
    return path.stem.replace('Objects', '').replace('.objects', '')


def scan_page_object_file(path: Path, repo: Path) -> list[FrameworkLocator]:
    text = path.read_text(encoding='utf-8', errors='ignore')
    locators: list[FrameworkLocator] = []
    for pattern, _kind in LOCATOR_PATTERNS:
        for match in re.finditer(pattern, text, re.S):
            locators.append(FrameworkLocator(
                page_name=page_name_from_file(path),
                locator_name=match.group(1),
                file_path=str(path.relative_to(repo)),
                selector_expression=f'this.page.{match.group(2)}({match.group(3).strip()})',
                locator_type=match.group(2),
            ))
    return locators


def scan_page_file(path: Path, repo: Path) -> list[FrameworkMethod]:
    text = path.read_text(encoding='utf-8', errors='ignore')
    methods: list[FrameworkMethod] = []
    for m in METHOD_PATTERN.finditer(text):
        name = m.group(1)
        if name in {'goto'}:
            continue
        methods.append(FrameworkMethod(
            page_name=page_name_from_file(path),
            method_name=name,
            file_path=str(path.relative_to(repo)),
            signature=f'async {name}({m.group(2)})',
        ))
    return methods


def build_catalog(repo_path: str | Path) -> FrameworkCatalog:
    repo = Path(repo_path).resolve()
    catalog = FrameworkCatalog(repo_path=str(repo))
    for po in (repo / 'pageObjects').glob('*.ts'):
        locs = scan_page_object_file(po, repo)
        if locs:
            catalog.page_objects.setdefault(page_name_from_file(po), []).extend(locs)
    for page in (repo / 'pages').glob('*.ts'):
        if page.name == 'BasePage.ts':
            continue
        methods = scan_page_file(page, repo)
        if methods:
            catalog.page_methods.setdefault(page_name_from_file(page), []).extend(methods)
    specs = sorted(str(p.relative_to(repo)) for p in (repo / 'tests' / 'generated').glob('**/*.spec.ts'))
    catalog.specs = specs
    return catalog


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True)
    parser.add_argument('--out', default='artifacts/framework_catalog.json')
    args = parser.parse_args()
    catalog = build_catalog(args.repo)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(catalog.model_dump_json(indent=2), encoding='utf-8')
    print(f'Catalog written: {out} | pageObjects={len(catalog.page_objects)} pages={len(catalog.page_methods)} specs={len(catalog.specs)}')

if __name__ == '__main__':
    main()
