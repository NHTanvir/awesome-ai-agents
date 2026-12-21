from __future__ import annotations

import json
from pathlib import Path

from common import ROOT
from conftest import ENTRY, entry, write_entry
from render import item, main, outputs

SLUG = "gpt-researcher"
E = {**ENTRY, "slug": SLUG}
HEALTH = {"checked": "2026-12-21", "entries": {SLUG: {"state": "ok", "license": "Apache-2.0"}}}


def test_render_is_deterministic(repo: Path) -> None:
    assert outputs(repo) == outputs(repo)


def test_real_data_renders() -> None:
    files = outputs(ROOT)
    readme = files[ROOT / "README.md"]
    assert readme.startswith("# Awesome AI Agents")
    assert "## Frameworks" in readme and "## Platforms" in readme


def test_agents_json_fields(repo: Path) -> None:
    rows = json.loads(outputs(repo)[repo / "agents.json"])
    assert rows["count"] == 1
    assert list(rows["agents"][0]) == [
        "slug", "name", "url", "repo", "kind", "category", "open_source", "license",
        "self_hostable", "pricing", "maintainer", "health", "blurb", "pick_when",
    ]  # fmt: skip
    assert rows["agents"][0]["health"] == "unchecked"


def test_item_line() -> None:
    line = item(E, HEALTH)
    assert line == (
        "- [GPT Researcher](https://gptr.dev) - Researches a question across many web sources "
        "and writes a cited report. Pick it when you want deep research reports you can "
        "self-host. Apache-2.0, self-hostable, free."
    )


def test_tags_for_closed_custom_stale_and_maintainer() -> None:
    closed = {**E, "open_source": False, "self_hostable": False, "pricing": "paid"}
    assert item(closed, {}).endswith("closed source, paid.")
    custom = {"entries": {SLUG: {"state": "stale", "license": "NOASSERTION"}}}
    assert item(E, custom).endswith("custom license, self-hostable, free, stale.")
    assert item({**E, "maintainer": True}, HEALTH).endswith("free, (maintainer).")


def test_products_by_category_then_frameworks_then_platforms(repo: Path) -> None:
    write_entry(
        repo,
        "zed-framework",
        entry(
            name="Zed Framework",
            url="https://z.example",
            repo="https://github.com/z/z",
            kind="framework",
        ),
    )
    write_entry(
        repo,
        "alpha-platform",
        entry(
            name="Alpha Platform",
            url="https://a.example",
            repo="https://github.com/a/a",
            kind="platform",
        ),
    )
    write_entry(
        repo,
        "voice-bot",
        entry(
            name="Voice Bot",
            url="https://v.example",
            repo="https://github.com/v/v",
            category="voice",
        ),
    )
    readme = outputs(repo)[repo / "README.md"]
    order = [readme.index(h) for h in ("## Research", "## Voice", "## Frameworks", "## Platforms")]
    assert order == sorted(order)
    assert "## Security" not in readme
    toc = readme.split("## Contents", 1)[1].split("\n## ", 1)[0]
    assert "- [Voice](#voice)" in toc and "- [Frameworks](#frameworks)" in toc


def test_docs_pages(repo: Path) -> None:
    write_entry(
        repo,
        "closed",
        entry(
            name="Closed",
            url="https://c.example",
            open_source=False,
            self_hostable=False,
            pricing="paid",
            repo="https://github.com/c/c",
        ),
    )
    files = outputs(repo)
    open_page = files[repo / "docs" / "open-source-ai-agents.md"]
    assert "GPT Researcher" in open_page and "[Closed]" not in open_page
    assert "1 entries" in files[repo / "docs" / "self-hostable-ai-agents.md"]
    prose = files[repo / "docs" / "what-counts-as-an-agent.md"]
    assert prose.startswith("# What counts as an AI agent") and "Do not edit by hand" in prose


def test_check_flag_detects_drift(repo: Path) -> None:
    assert main([], repo) == 0
    assert main(["--check"], repo) == 0
    write_entry(repo, SLUG, entry(blurb="Writes reports."))
    assert main(["--check"], repo) == 1
