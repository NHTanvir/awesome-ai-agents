from __future__ import annotations

import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

ENTRY: dict[str, object] = {
    "name": "GPT Researcher",
    "url": "https://gptr.dev",
    "repo": "https://github.com/assafelovic/gpt-researcher",
    "kind": "product",
    "category": "research",
    "blurb": "Researches a question across many web sources and writes a cited report.",
    "pick_when": "You want deep research reports you can self-host.",
    "pricing": "free",
    "open_source": True,
    "self_hostable": True,
}


def toml_for(entry: dict[str, object]) -> str:
    lines = []
    for key, value in entry.items():
        if isinstance(value, bool):
            lines.append(f"{key} = {str(value).lower()}")
        else:
            escaped = str(value).replace("\\", "\\\\").replace('"', '\\"')
            lines.append(f'{key} = "{escaped}"')
    return "\n".join(lines) + "\n"


def entry(**overrides: object) -> dict[str, object]:
    return {**ENTRY, **overrides}


def write_entry(repo: Path, slug: str, data: dict[str, object]) -> Path:
    path = repo / "entries" / f"{slug}.toml"
    path.write_text(toml_for(data), encoding="utf-8")
    return path


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    shutil.copytree(ROOT / "data", tmp_path / "data", ignore=shutil.ignore_patterns("health.json"))
    (tmp_path / "entries").mkdir()
    write_entry(tmp_path, "gpt-researcher", ENTRY)
    return tmp_path
