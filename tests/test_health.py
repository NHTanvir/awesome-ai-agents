from __future__ import annotations

import json
import socket
import threading
from datetime import date
from pathlib import Path
from typing import Any

import pytest
from conftest import ENTRY, entry, write_entry
from health import (
    TIMEOUT,
    UNREACHABLE,
    RateLimitedError,
    apply_history,
    check_all,
    check_github,
    check_site,
    http_fetch,
    main,
)

TODAY = date(2026, 12, 21)
SLUG = "gpt-researcher"


def api(status: int = 200, **data: Any) -> Any:
    body = {
        "full_name": "assafelovic/gpt-researcher",
        "archived": False,
        "pushed_at": "2026-12-01T00:00:00Z",
        "license": {"spdx_id": "Apache-2.0"},
    }
    body.update(data)

    def fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
        return status, body

    return fetch


def test_healthy_repo() -> None:
    result = check_github("assafelovic/gpt-researcher", api(), TODAY)
    assert result == {"license": "Apache-2.0", "pushed_at": "2026-12-01T00:00:00Z", "state": "ok"}


def test_archived_and_stale() -> None:
    assert check_github("a/b", api(archived=True), TODAY)["state"] == "archived"
    old = check_github("a/b", api(pushed_at="2025-12-20T00:00:00Z", full_name="a/b"), TODAY)
    assert old["state"] == "stale" and old["note"] == "no push since 2025-12-20"
    recent = api(pushed_at="2025-12-22T00:00:00Z", full_name="a/b")
    assert check_github("a/b", recent, TODAY)["state"] == "ok"


def test_moved_repo_is_noted_not_broken() -> None:
    result = check_github("old/name", api(full_name="new/name"), TODAY)
    assert result["state"] == "ok" and result["moved_to"] == "https://github.com/new/name"


def test_github_refusals_are_unknown_and_404_fails() -> None:
    for status in (401, 403, 429, TIMEOUT):
        assert check_github("a/b", api(status), TODAY)["state"] == "unknown"
    assert check_github("a/b", api(404), TODAY) == {
        "state": "failed",
        "note": "repository HTTP 404",
    }


def test_site_states() -> None:
    assert check_site("https://x.test", lambda u, m: (200, {}))["state"] == "ok"
    assert check_site("https://x.test", lambda u, m: (403, {}))["state"] == "unknown"
    assert check_site("https://x.test", lambda u, m: (TIMEOUT, {}))["state"] == "unknown"
    assert check_site("https://x.test", lambda u, m: (404, {}))["state"] == "failed"
    gone = check_site("https://x.test", lambda u, m: (UNREACHABLE, {}))
    assert gone == {"state": "failed", "note": "could not connect"}


def test_dropped_connection_is_unreachable_not_a_crash() -> None:
    with socket.create_server(("127.0.0.1", 0)) as server:

        def drop() -> None:
            connection, _ = server.accept()
            connection.recv(4096)
            connection.close()

        thread = threading.Thread(target=drop, daemon=True)
        thread.start()
        url = f"http://127.0.0.1:{server.getsockname()[1]}/"
        assert http_fetch(url, "HEAD") == (UNREACHABLE, {})
        thread.join(timeout=5)


def test_site_retries_with_get_after_head_refused() -> None:
    calls: list[str] = []

    def fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
        calls.append(method)
        return (405, {}) if method == "HEAD" else (200, {})

    assert check_site("https://x.test", fetch)["state"] == "ok"
    assert calls == ["HEAD", "GET"]


def test_broken_only_after_two_failed_runs_in_a_row() -> None:
    failed = {"state": "failed", "note": "HTTP 404"}
    first = apply_history(failed, {})
    assert first["state"] == "unknown" and first["fails"] == 1
    assert apply_history(failed, first) == {"state": "broken", "note": "HTTP 404", "fails": 2}
    assert apply_history({"state": "ok"}, first) == {"state": "ok"}
    no_verdict = apply_history({"state": "unknown", "note": "HTTP 403"}, first)
    assert no_verdict["fails"] == 1
    assert apply_history(failed, no_verdict)["state"] == "broken"


def test_missing_license_flagged_for_open_source_only() -> None:
    entries = [{**ENTRY, "slug": SLUG}, {**ENTRY, "slug": "closed", "open_source": False}]
    health = check_all(entries, api(license=None), TODAY, {})
    assert health["entries"][SLUG]["license_missing"] is True
    assert "license_missing" not in health["entries"]["closed"]


def test_entries_without_repo_get_site_check() -> None:
    seen: list[str] = []

    def fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
        seen.append(url)
        return 200, {}

    closed = {k: v for k, v in ENTRY.items() if k != "repo"} | {"slug": "c", "open_source": False}
    assert check_all([closed], fetch, TODAY, {})["entries"]["c"] == {"state": "ok"}
    assert seen == ["https://gptr.dev"]


def test_rate_limit_exits_3_without_marking(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    def limited(url: str, method: str) -> tuple[int, dict[str, Any]]:
        raise RateLimitedError(url)

    assert main([], repo, limited) == 3
    assert "nothing was marked" in capsys.readouterr().err
    assert not (repo / "data" / "health.json").exists()


def test_main_two_weekly_runs_mark_broken(repo: Path) -> None:
    report = repo / "report.md"
    assert main(["--now", "2026-12-21", "--report", str(report)], repo, api(404)) == 1
    first = json.loads((repo / "data" / "health.json").read_text())["entries"][SLUG]
    assert first["state"] == "unknown" and "marked broken if the next run fails" in first["note"]
    assert main(["--now", "2026-12-28", "--report", str(report)], repo, api(404)) == 1
    second = json.loads((repo / "data" / "health.json").read_text())["entries"][SLUG]
    assert second["state"] == "broken"
    assert "- broken: entries/gpt-researcher.toml" in report.read_text()


def test_main_healthy_run_and_no_write(repo: Path) -> None:
    write_entry(repo, SLUG, entry())
    assert main(["--now", "2026-12-21", "--no-write"], repo, api()) == 0
    assert not (repo / "data" / "health.json").exists()
