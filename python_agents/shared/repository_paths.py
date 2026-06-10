from pathlib import Path

def repo_root(path: str | Path) -> Path:
    return Path(path).resolve()

def tests_dir(repo: str | Path) -> Path:
    return repo_root(repo) / 'tests' / 'generated'

def pages_dir(repo: str | Path) -> Path:
    return repo_root(repo) / 'pages'

def page_objects_dir(repo: str | Path) -> Path:
    return repo_root(repo) / 'pageObjects'
