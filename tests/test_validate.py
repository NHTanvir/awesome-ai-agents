from __future__ import annotations

from pathlib import Path

import pytest
from common import normalize_url, slugify, tracking_params
from conftest import ENTRY, ROOT, entry, write_entry
from validate import main, validate


def test_seed_entries_are_valid() -> None:
    assert validate(ROOT) == []


def test_valid_entry_passes(repo: Path) -> None:
    assert validate(repo) == []


@pytest.mark.parametrize("key", ["name", "url", "kind", "category", "blurb", "pricing"])
def test_missing_required_field_fails(repo: Path, key: str) -> None:
    data = {k: v for k, v in ENTRY.items() if k != key}
    write_entry(repo, "gpt-researcher", data)
    assert validate(repo) == [f"entries/gpt-researcher.toml: missing required field '{key}'"]


def test_wrong_types_and_unknown_fields(repo: Path) -> None:
    write_entry(repo, "gpt-researcher", entry(open_source="yes", stars="10"))
    assert validate(repo) == ["entries/gpt-researcher.toml: unknown field(s) stars"]
    write_entry(repo, "gpt-researcher", entry(open_source="yes"))
    assert validate(repo) == ["entries/gpt-researcher.toml: 'open_source' must be true or false"]


def test_slug_must_equal_file_name(repo: Path) -> None:
    (repo / "entries" / "gpt-researcher.toml").unlink()
    write_entry(repo, "researcher", ENTRY)
    assert validate(repo) == [
        "entries/researcher.toml: file name must match the name; rename it to "
        "entries/gpt-researcher.toml"
    ]
    write_entry(repo, "GPT_Researcher", ENTRY)
    assert any("lowercase letters" in p for p in validate(repo))


def test_enums(repo: Path) -> None:
    write_entry(repo, "gpt-researcher", entry(kind="tool", category="coding", pricing="cheap"))
    problems = " | ".join(validate(repo))
    assert "kind must be one of product, framework, platform" in problems
    assert "unknown category 'coding'" in problems
    assert "pricing must be one of free, freemium, paid" in problems


def test_duplicate_url_after_normalization_fails(repo: Path) -> None:
    for i, url in enumerate(
        ["https://GPTR.dev/", "https://www.gptr.dev", "https://gptr.dev/#about"], start=1
    ):
        name = f"Copy {i}"
        write_entry(
            repo, slugify(name), entry(name=name, url=url, repo=f"https://github.com/x/y{i}")
        )
    problems = validate(repo)
    assert len(problems) == 3
    assert all("duplicate link gptr.dev" in p for p in problems)


def test_duplicate_repo_with_case_and_git_suffix(repo: Path) -> None:
    write_entry(
        repo,
        "other",
        entry(
            name="Other",
            url="https://other.example",
            repo="https://github.com/AssafElovic/GPT-Researcher.git",
        ),
    )
    problems = validate(repo)
    assert any("duplicate link github.com/assafelovic/gpt-researcher" in p for p in problems)


def test_duplicate_reported_on_the_changed_file_only(repo: Path) -> None:
    write_entry(repo, "copy", entry(name="Copy", repo="https://github.com/x/y"))
    problems = validate(repo, {"copy"})
    assert problems == [
        "entries/copy.toml: duplicate link gptr.dev (already in entries/gpt-researcher.toml); "
        "edit that file instead"
    ]


def test_blocked_domain_and_tracking_params_rejected(repo: Path) -> None:
    write_entry(repo, "gpt-researcher", entry(url="https://bit.ly/abc"))
    assert "'bit.ly' in 'url' is a shortener" in validate(repo)[0]
    write_entry(repo, "gpt-researcher", entry(url="https://gptr.dev/?utm_source=list&x=1"))
    assert validate(repo) == [
        "entries/gpt-researcher.toml: remove the tracking parameter(s) utm_source from 'url'"
    ]
    write_entry(repo, "gpt-researcher", entry(url="http://gptr.dev"))
    assert validate(repo) == ["entries/gpt-researcher.toml: 'url' must start with https://"]


def test_open_source_or_framework_requires_repo(repo: Path) -> None:
    data = {k: v for k, v in ENTRY.items() if k != "repo"}
    write_entry(repo, "gpt-researcher", data)
    assert "'repo' is required" in validate(repo)[0]
    write_entry(repo, "gpt-researcher", {**data, "open_source": False, "kind": "framework"})
    assert "'repo' is required" in validate(repo)[0]
    write_entry(repo, "gpt-researcher", {**data, "open_source": False})
    assert validate(repo) == []


def test_repo_must_be_github_root(repo: Path) -> None:
    write_entry(repo, "gpt-researcher", entry(repo="https://github.com/a/b/tree/main"))
    assert "GitHub repository root" in validate(repo)[0]


def test_blurb_and_pick_when_rules(repo: Path) -> None:
    write_entry(repo, "gpt-researcher", entry(blurb="A" * 140 + "."))
    assert "blurb is 141 characters" in validate(repo)[0]
    write_entry(repo, "gpt-researcher", entry(blurb="lowercase start."))
    assert "capital letter" in validate(repo)[0]
    write_entry(repo, "gpt-researcher", entry(pick_when="When you want reports."))
    assert "must start with 'You'" in validate(repo)[0]


def test_open_source_cannot_be_paid(repo: Path) -> None:
    write_entry(repo, "gpt-researcher", entry(pricing="paid"))
    assert "cannot have pricing 'paid'" in validate(repo)[0]


def test_bad_toml_is_reported_not_raised(repo: Path) -> None:
    (repo / "entries" / "broken.toml").write_text('name = "x\n', encoding="utf-8")
    assert validate(repo, {"broken"})[0].startswith("broken.toml: not valid TOML")


def test_helpers() -> None:
    assert slugify("OpenAI Agents SDK") == "openai-agents-sdk"
    assert normalize_url("https://WWW.Example.com/a/") == "example.com/a"
    assert tracking_params("https://x.dev/?ref=abc&utm_medium=x&page=2") == ["ref", "utm_medium"]


def test_main_with_missing_file(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["entries/does-not-exist.toml"]) == 1
    assert "file not found" in capsys.readouterr().out
