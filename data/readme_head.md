# Awesome AI Agents [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of AI agent products and frameworks, checked weekly. Vendor-neutral, one file per entry, merged within 48 hours.

AI agents you can run today: products, frameworks and platforms that complete multi-step tasks with tools. Each entry says what it does, when to pick it, its license, whether you can self-host it and what it costs. Coding agents and developer tools live in [awesome-ai-dev-tools](https://github.com/NHTanvir/awesome-ai-dev-tools).

**Add your agent:** fork, add ONE file `entries/<slug>.toml` like this, open a PR to `develop`. Never edit README.md or agents.json. Rules: [AGENTS.md](AGENTS.md).

```toml
name = "Your Agent"
url = "https://example.com"   # add: repo = "https://github.com/owner/name" if public
kind = "product"              # product | framework | platform
category = "research"         # id from data/categories.toml
blurb = "One plain sentence: what it does."
pick_when = "You want one plain sentence: when to choose it."
pricing = "free"              # free | freemium | paid
open_source = false
self_hostable = false
```
