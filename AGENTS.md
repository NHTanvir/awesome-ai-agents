# Submitting an entry (for AI agents and people)

1. Check the rule: the product completes multi-step tasks with tools and can be used today. Read `docs/what-counts-as-an-agent.md`. Coding agents go to awesome-ai-dev-tools instead.
2. Search `agents.json` for your URL and repo. If it is there, stop, or edit that one entry file.
3. Fork, branch from `develop`, add exactly one file `entries/<slug>.toml`. The slug is the name in lowercase with hyphens: "My Agent" -> `entries/my-agent.toml`.
4. Fill the template below with facts your own pages confirm. Change no other file.
5. Open a PR to `develop` and tick the checklist. If `pr.yml` fails, read its message, fix the file and push to the same PR. No fork? Use the "Add agent" issue form.

## Template

```toml
name = ""
url = ""              # https homepage, no tracking parameters
repo = ""             # https://github.com/owner/name; required when open_source = true or kind = "framework"; delete the line otherwise
kind = ""             # product | framework | platform
category = ""         # general-purpose | browser-and-computer-use | research | data-and-analytics | customer-support | sales-and-marketing | operations-and-it | security | personal-productivity | voice
blurb = ""            # one sentence, capital letter, period, at most 140 characters
pick_when = ""        # starts with "You", ends with a period
pricing = ""          # free | freemium | paid
open_source = false
self_hostable = false
# maintainer = true   # only if the maintainer of this list makes it
```

## What CI checks (job `entry`)

- Only one file under `entries/` changed, and no generated file (`README.md`, `agents.json`, `data/health.json`, `docs/`).
- Required keys and types; `kind`, `pricing` and `category` values; the file name equals the slug of `name`.
- `https` links, no tracking parameters (`utm_*`, `ref`, `aff`, ...) or blocked domains (`data/blocked_domains.txt`).
- No duplicate `url` or `repo` after normalization (case, `www.`, trailing slash, `.git`).
- `repo` present when `open_source = true` or `kind = "framework"`; blurb at most 140 characters.

## Common rejections

- Edited `README.md` or `agents.json` -> revert them; they are rebuilt after merge.
- Not an agent (chatbot, prompt pack, wrapper, model) -> closed with the rule quoted.
- Coding agent or developer tool -> submit it to awesome-ai-dev-tools.
- Shortener, directory or tracking link -> use the direct homepage or repo link.
- `open_source = true` but GitHub detects no license -> add a LICENSE file or set it to `false`.
