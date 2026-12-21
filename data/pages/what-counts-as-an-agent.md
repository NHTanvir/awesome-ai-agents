# What counts as an AI agent in this list?

An entry is in when it **completes multi-step tasks with tools and can be used today**. The model must decide the next step, call a tool (a browser, code, an API, a phone line), read the result and continue until the task is done.

## In

- Products that do the work for you: research reports, support tickets, browser tasks, data analysis, phone calls.
- Frameworks and SDKs for building such agents (`kind = "framework"`, with a public repo).
- Platforms that build, host or run agents (`kind = "platform"`).

## Out

- Chatbots that only answer in text, prompt packs and wrappers without their own product.
- Models, papers, courses, news and directories.
- Coding agents and developer tooling: they belong in [awesome-ai-dev-tools](https://github.com/NHTanvir/awesome-ai-dev-tools).
- Waitlists and products that cannot be used yet.

## Rejection reasons and the fix

| Reason | Fix |
| --- | --- |
| Edited `README.md`, `agents.json` or `docs/` | Revert them; they are rebuilt after merge. |
| Not an agent | None; the PR is closed with this page quoted. |
| Coding agent or developer tool | Submit it to awesome-ai-dev-tools. |
| Shortener, directory or tracking link | Link the homepage or repo directly. |
| `open_source = true` but GitHub detects no license | Add a LICENSE file or set `open_source = false`. |
| More than 3 entries from one maker, or one product under two names | Keep one entry per product. |
