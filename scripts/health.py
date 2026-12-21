"""Check every entry and write data/health.json.

Usage: python scripts/health.py [--no-write] [--report PATH] [--now YYYY-MM-DD]
Exit codes: 0 nothing to report, 1 something to report, 3 rate limited (nothing written).
Entries with a repo get the GitHub API check; the rest get the HTTP status of `url`.
A failing entry is `unknown` on its first failed run and `broken` after two runs in a row.
Set GITHUB_TOKEN to raise the API limit.
"""

from __future__ import annotations

import http.client
import json
import os
import sys
import urllib.error
import urllib.request
from collections.abc import Callable
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

from common import ROOT, github_repo, load_entries, load_health

STALE_AFTER = timedelta(days=365)
REFUSED = (401, 403, 429)
TIMEOUT = -1
UNREACHABLE = 0
Fetch = Callable[[str, str], tuple[int, dict[str, Any]]]


class RateLimitedError(Exception):
    """The GitHub API refused; no verdict can be given."""


def http_fetch(url: str, method: str) -> tuple[int, dict[str, Any]]:
    """HTTP status and JSON body (API only). TIMEOUT or UNREACHABLE instead of raising."""
    is_api = url.startswith("https://api.github.com/")
    headers = {"User-Agent": "awesome-ai-agents-health", "Accept": "application/json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and is_api:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            body = response.read() if method == "GET" and is_api else b""
            return response.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as exc:
        remaining = exc.headers.get("X-RateLimit-Remaining")
        if is_api and (exc.code == 429 or (exc.code == 403 and remaining == "0")):
            raise RateLimitedError(url) from exc
        return exc.code, {}
    except TimeoutError:
        return TIMEOUT, {}
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, TimeoutError):
            return TIMEOUT, {}
        return UNREACHABLE, {}
    except (http.client.HTTPException, OSError):
        # Raised while reading the response, for example when the server closes the connection.
        return UNREACHABLE, {}


def _describe(status: int) -> str:
    if status == TIMEOUT:
        return "timed out"
    if status == UNREACHABLE:
        return "could not connect"
    return f"HTTP {status}"


def check_github(repo: str, fetch: Fetch, today: date) -> dict[str, Any]:
    status, data = fetch(f"https://api.github.com/repos/{repo}", "GET")
    if status in REFUSED or status == TIMEOUT:
        return {"state": "unknown", "note": f"GitHub API {_describe(status)}"}
    if status != 200:
        return {"state": "failed", "note": f"repository {_describe(status)}"}
    license_info = data.get("license") or {}
    result: dict[str, Any] = {
        "license": license_info.get("spdx_id"),
        "pushed_at": data.get("pushed_at"),
    }
    canonical = str(data.get("full_name", repo))
    if canonical.lower() != repo.lower():
        result["moved_to"] = f"https://github.com/{canonical}"
    if data.get("archived"):
        return {**result, "state": "archived", "note": "repository is archived"}
    pushed = datetime.fromisoformat(str(data["pushed_at"]).replace("Z", "+00:00")).date()
    if today - pushed > STALE_AFTER:
        return {**result, "state": "stale", "note": f"no push since {pushed}"}
    return {**result, "state": "ok"}


def check_site(url: str, fetch: Fetch) -> dict[str, Any]:
    status, _ = fetch(url, "HEAD")
    if status in (*REFUSED, 404, 405, 501, TIMEOUT, UNREACHABLE) or status >= 500:
        status, _ = fetch(url, "GET")
    if 200 <= status < 400:
        return {"state": "ok"}
    if status in REFUSED or status == TIMEOUT:
        return {"state": "unknown", "note": f"{_describe(status)}: no verdict"}
    return {"state": "failed", "note": _describe(status)}


def check_entry(entry: dict[str, Any], fetch: Fetch, today: date) -> dict[str, Any]:
    repo = github_repo(str(entry.get("repo", "")))
    result = check_github(repo, fetch, today) if repo else check_site(str(entry["url"]), fetch)
    if entry["open_source"] and repo and result.get("state") != "failed":
        if "license" in result and result["license"] is None:
            result["license_missing"] = True
    return result


def apply_history(result: dict[str, Any], previous: dict[str, Any]) -> dict[str, Any]:
    """First failure -> `unknown`, second in a row -> `broken`; a no-verdict run keeps the count."""
    if result["state"] == "unknown" and previous.get("fails"):
        return {**result, "fails": previous["fails"]}
    if result["state"] != "failed":
        return result
    fails = int(previous.get("fails", 0)) + 1
    if fails >= 2:
        return {**result, "state": "broken", "fails": fails}
    note = f"{result['note']}; marked broken if the next run fails too"
    return {**result, "state": "unknown", "note": note, "fails": fails}


def check_all(
    entries: list[dict[str, Any]], fetch: Fetch, today: date, previous: dict[str, Any]
) -> dict[str, Any]:
    results: dict[str, Any] = {}
    old = previous.get("entries", {})
    for entry in entries:
        results[entry["slug"]] = apply_history(
            check_entry(entry, fetch, today), old.get(entry["slug"], {})
        )
    return {"checked": today.isoformat(), "entries": dict(sorted(results.items()))}


def report(health: dict[str, Any]) -> str:
    lines = []
    for slug, info in health["entries"].items():
        if info["state"] in ("broken", "archived", "stale") or info.get("fails"):
            lines.append(f"- {info['state']}: entries/{slug}.toml ({info.get('note', '')})")
        if info.get("license_missing"):
            lines.append(f"- no license detected by GitHub: entries/{slug}.toml (open_source)")
        if info.get("moved_to"):
            lines.append(f'- moved: entries/{slug}.toml, set repo = "{info["moved_to"]}"')
    if not lines:
        return f"All entries are healthy (checked {health['checked']}).\n"
    return "\n".join([f"Link health, checked {health['checked']}:", "", *lines]) + "\n"


def main(argv: list[str], root: Path = ROOT, fetch: Fetch = http_fetch) -> int:
    today = (
        date.fromisoformat(argv[argv.index("--now") + 1])
        if "--now" in argv
        else datetime.now(UTC).date()
    )
    try:
        health = check_all(load_entries(root), fetch, today, load_health(root))
    except RateLimitedError as exc:
        print(f"rate limited ({exc}); nothing was marked", file=sys.stderr)
        return 3
    text = report(health)
    print(text, end="")
    if "--report" in argv:
        Path(argv[argv.index("--report") + 1]).write_text(text, encoding="utf-8")
    if "--no-write" not in argv:
        path = root / "data" / "health.json"
        path.write_text(json.dumps(health, indent=2) + "\n", encoding="utf-8")
    return 0 if text.startswith("All entries are healthy") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
