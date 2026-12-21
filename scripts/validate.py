"""Validate entries/*.toml. Exit 1 and print each problem if any fail.

Usage: python scripts/validate.py                       (every entry)
       python scripts/validate.py entries/a.toml ...    (only these files; duplicates still
                                                         checked against every entry)
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

from common import (
    KINDS,
    OPTIONAL,
    PRICING,
    REQUIRED,
    ROOT,
    SLUG,
    github_repo,
    host_of,
    load_blocked,
    load_categories,
    normalize_url,
    read_entry,
    slugify,
    tracking_params,
)

MAX_BLURB = 140
BOOLEANS = ("open_source", "self_hostable", "maintainer")
STRINGS = ("name", "url", "kind", "category", "blurb", "pick_when", "pricing", "repo")


def _check_link(label: str, key: str, url: str, blocked: set[str]) -> list[str]:
    if not url.startswith("https://"):
        return [f"{label}: '{key}' must start with https://"]
    problems = []
    host = host_of(url)
    if host in blocked or any(host.endswith(f".{domain}") for domain in blocked):
        problems.append(
            f"{label}: '{host}' in '{key}' is a shortener or directory; link the project itself"
        )
    params = tracking_params(url)
    if params:
        problems.append(
            f"{label}: remove the tracking parameter(s) {', '.join(params)} from '{key}'"
        )
    return problems


def check_entry(entry: dict[str, Any], categories: set[str], blocked: set[str]) -> list[str]:
    label = f"entries/{entry['slug']}.toml"
    fields = {k: v for k, v in entry.items() if k != "slug"}
    problems = [f"{label}: missing required field '{key}'" for key in REQUIRED if key not in fields]
    unknown = set(fields) - set(REQUIRED) - set(OPTIONAL)
    if unknown:
        problems.append(f"{label}: unknown field(s) {', '.join(sorted(unknown))}")
    if problems:
        return problems
    for key in STRINGS:
        if key in fields and (not isinstance(fields[key], str) or not fields[key].strip()):
            problems.append(f"{label}: '{key}' must be a non-empty string")
    for key in BOOLEANS:
        if key in fields and not isinstance(fields[key], bool):
            problems.append(f"{label}: '{key}' must be true or false")
    if problems:
        return problems
    if not SLUG.match(entry["slug"]):
        problems.append(f"{label}: file name must use lowercase letters, digits and hyphens")
    elif entry["slug"] != slugify(fields["name"]):
        problems.append(
            f"{label}: file name must match the name; rename it to "
            f"entries/{slugify(fields['name'])}.toml"
        )
    if fields["kind"] not in KINDS:
        problems.append(f"{label}: kind must be one of {', '.join(KINDS)}")
    if fields["category"] not in categories:
        problems.append(
            f"{label}: unknown category '{fields['category']}'; use an id from data/categories.toml"
        )
    if fields["pricing"] not in PRICING:
        problems.append(f"{label}: pricing must be one of {', '.join(PRICING)}")
    problems += _check_link(label, "url", fields["url"], blocked)
    if "repo" in fields:
        problems += _check_link(label, "repo", fields["repo"], blocked)
        if github_repo(fields["repo"]) is None:
            problems.append(
                f"{label}: 'repo' must be a GitHub repository root (https://github.com/owner/name)"
            )
    elif fields["open_source"] or fields["kind"] == "framework":
        problems.append(f"{label}: 'repo' is required when open_source = true or kind = framework")
    blurb = fields["blurb"]
    if not re.match(r"^[A-Z0-9]", blurb) or not blurb.endswith("."):
        problems.append(f"{label}: blurb must start with a capital letter and end with a period")
    if len(blurb) > MAX_BLURB:
        problems.append(f"{label}: blurb is {len(blurb)} characters; the limit is {MAX_BLURB}")
    if not re.match(r"^You(r)?\b", fields["pick_when"]) or not fields["pick_when"].endswith("."):
        problems.append(f"{label}: pick_when must start with 'You' and end with a period")
    if fields["open_source"] and fields["pricing"] == "paid":
        problems.append(f"{label}: an open source entry cannot have pricing 'paid'; use 'freemium'")
    return problems


def validate(root: Path = ROOT, only: set[str] | None = None) -> list[str]:
    """Check every entry, or only the slugs in `only` (duplicates are checked against all)."""
    categories = {str(c["id"]) for c in load_categories(root)}
    blocked = load_blocked(root)
    problems: list[str] = []
    seen: dict[str, str] = {}
    for path in sorted((root / "entries").glob("*.toml")):
        selected = only is None or path.stem in only
        entry, error = read_entry(path)
        if entry is None:
            if selected:
                problems.append(str(error))
            continue
        if selected:
            problems += check_entry(entry, categories, blocked)
        keys = {str(entry.get(k, "")) for k in ("url", "repo") if isinstance(entry.get(k), str)}
        for key in sorted({normalize_url(url) for url in keys}):
            other = seen.get(key)
            if other and other != entry["slug"] and (only is None or {other, path.stem} & only):
                culprit = path.stem if only is None or path.stem in only else other
                first = other if culprit == path.stem else path.stem
                problems.append(
                    f"entries/{culprit}.toml: duplicate link {key} (already in "
                    f"entries/{first}.toml); edit that file instead"
                )
            seen.setdefault(key, entry["slug"])
    return problems


def main(argv: list[str]) -> int:
    only = {Path(arg).stem for arg in argv} if argv else None
    if only is not None:
        missing = [
            arg for arg in argv if not (ROOT / "entries" / f"{Path(arg).stem}.toml").exists()
        ]
        for arg in missing:
            print(f"{arg}: file not found")
        if missing:
            return 1
    problems = validate(ROOT, only)
    for problem in problems:
        print(problem)
    checked = len(only) if only is not None else len(list((ROOT / "entries").glob("*.toml")))
    print(f"{checked} entries checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
