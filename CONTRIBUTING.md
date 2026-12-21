# Contributing

The steps and the template are in [AGENTS.md](AGENTS.md). This page is the selection policy.

## Selection criteria

- The entry completes multi-step tasks with tools and can be used today (see `docs/what-counts-as-an-agent.md`).
- Links go to the product's own homepage or repository. No shorteners, directories, affiliate links or tracking parameters.
- The blurb and `pick_when` are in your own words and describe facts your own pages confirm.
- One entry per product, at most 3 entries per maker.
- `open_source = true` only when GitHub detects a license in `repo`.

## Review

- Every PR goes to `develop`. A correct one-file PR passes `pr.yml`; review target is 48 hours.
- Merges use a merge commit, never squash, so your commit stays in history.
- After merge, `render.yml` rebuilds `README.md`, `agents.json` and `docs/`.
- A weekly job checks each entry: archived repo, no push for 12 months (`stale`), HTTP failures (`broken` after two failed weeks in a row) and missing licenses. Results go to one "Link health" issue.

## Removal

Entries that stay `broken` or `archived` are removed by the maintainer. A maker may ask for removal at any time.

## Maintainer setup (once)

```sh
gh api -X PUT repos/NHTanvir/awesome-ai-agents/actions/permissions/fork-pr-contributor-approval \
  -f approval_policy=first_time_contributors_new_to_github
```

Merge only when `pr.yml` is green. Do not make it a required check, because `render.yml` pushes generated files straight to `develop`.

## Development

```sh
uv sync
uv run ruff check . && uv run mypy && uv run pytest
uv run python scripts/validate.py
uv run python scripts/render.py
```
