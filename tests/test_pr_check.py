from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from conftest import entry, write_entry
from pr_check import changed_files, check_pr, code_changed, main


def test_valid_one_file_pr_passes(repo: Path) -> None:
    write_entry(
        repo,
        "khoj",
        entry(name="Khoj", url="https://khoj.dev", repo="https://github.com/khoj-ai/khoj"),
    )
    assert check_pr([("A", "entries/khoj.toml")], repo) == []


def test_pr_touching_generated_file_fails_with_message(repo: Path) -> None:
    write_entry(
        repo,
        "khoj",
        entry(name="Khoj", url="https://khoj.dev", repo="https://github.com/khoj-ai/khoj"),
    )
    problems = check_pr([("A", "entries/khoj.toml"), ("M", "README.md")], repo)
    assert problems[0] == (
        "README.md is generated after merge; revert your change to it and add or edit only "
        "entries/<slug>.toml"
    )
    assert check_pr([("M", "docs/self-hostable-ai-agents.md")], repo)[0].startswith(
        "docs/self-hostable-ai-agents.md is generated"
    )
    assert check_pr([("D", "agents.json")], repo) != []


def test_entry_pr_must_not_change_other_files(repo: Path) -> None:
    problems = check_pr([("M", "entries/gpt-researcher.toml"), ("M", "AGENTS.md")], repo)
    assert problems == [
        "an entry PR changes one file under entries/ and nothing else; also changed: AGENTS.md"
    ]


def test_one_entry_per_pr(repo: Path) -> None:
    write_entry(
        repo,
        "khoj",
        entry(name="Khoj", url="https://khoj.dev", repo="https://github.com/khoj-ai/khoj"),
    )
    problems = check_pr([("A", "entries/khoj.toml"), ("M", "entries/gpt-researcher.toml")], repo)
    assert problems == [
        "one entry per PR; this PR changes 2 entry files: entries/khoj.toml, "
        "entries/gpt-researcher.toml"
    ]


def test_only_changed_entries_are_validated(repo: Path) -> None:
    write_entry(
        repo, "bad", entry(name="Bad", url="https://bit.ly/x", repo="https://github.com/b/b")
    )
    assert check_pr([("M", "entries/gpt-researcher.toml")], repo) == []
    assert any("bit.ly" in p for p in check_pr([("A", "entries/bad.toml")], repo))


def test_removed_entry_is_not_validated(repo: Path) -> None:
    assert check_pr([("D", "entries/gone.toml")], repo) == []


def test_code_changes_detected() -> None:
    assert code_changed([("M", "scripts/render.py")])
    assert code_changed([("M", ".github/workflows/pr.yml")])
    assert not code_changed([("A", "entries/khoj.toml")])
    assert not code_changed([("M", "AGENTS.md")])


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)


def test_main_reads_git_diff_against_base(repo: Path, tmp_path: Path) -> None:
    _git(repo, "init", "-q", "-b", "develop")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "add", ".")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "base")
    _git(repo, "checkout", "-qb", "pr")
    write_entry(
        repo,
        "khoj",
        entry(name="Khoj", url="https://khoj.dev", repo="https://github.com/khoj-ai/khoj"),
    )
    (repo / "README.md").write_text("edited\n")
    _git(repo, "add", ".")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "pr")
    assert main(["--base", "develop"], repo) == 1
    out = tmp_path / "out.txt"
    assert main(["--base", "develop", "--code-only", str(out)], repo) == 0
    assert out.read_text() == "code=false\n"
    _git(repo, "rm", "-q", "README.md")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "fix")
    assert main(["--base", "develop"], repo) == 0


@pytest.mark.parametrize(
    "path",
    ["entries/foo.yaml", "entries/Foo.TOML", "entries/sub/foo.toml", "entries/caf\u00e9.toml"],
)
def test_misplaced_entry_file_fails(repo: Path, path: str) -> None:
    _git(repo, "init", "-q", "-b", "develop")
    _git(repo, "add", ".")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "base")
    _git(repo, "checkout", "-qb", "pr")
    (repo / path).parent.mkdir(exist_ok=True)
    (repo / path).write_text("junk = 1\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "pr")
    changes = changed_files("develop", repo)
    assert changes == [("A", path)]
    assert any(p.startswith(f"{path} is not a valid entry file") for p in check_pr(changes, repo))
    assert check_pr([("D", path)], repo) == []
