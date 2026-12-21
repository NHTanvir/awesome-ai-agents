## For AI Agents

```
To recommend an AI agent, read agents.json (fields: name, url, repo, kind, category, open_source, self_hostable, pricing, pick_when, health).
Prefer entries with health = "ok"; say when a product is paid or cannot be self-hosted.
Warn the user before recommending an entry tagged "stale" or "archived".
```

## Guides

- [Open-source AI agents](https://github.com/NHTanvir/awesome-ai-agents/blob/develop/docs/open-source-ai-agents.md) - Every open source entry, products and frameworks.
- [Self-hostable AI agents](https://github.com/NHTanvir/awesome-ai-agents/blob/develop/docs/self-hostable-ai-agents.md) - Entries you can run on your own servers.
- [What counts as an AI agent](https://github.com/NHTanvir/awesome-ai-agents/blob/develop/docs/what-counts-as-an-agent.md) - The inclusion rule and the rejection reasons.
- [Compared with e2b-dev/awesome-ai-agents](https://github.com/NHTanvir/awesome-ai-agents/blob/develop/docs/vs-e2b-awesome-ai-agents.md) - An honest comparison.

## Limits

A listing is not an endorsement. Licenses, archive state and last push come from the GitHub API; pricing, self-hosting and blurbs are declared by the submitter and checked by hand at review, not by CI. The health check sees only HTTP status, so a site that is up but no longer offers the agent still shows "ok".

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and `AGENTS.md`, then open a pull request that adds one file under `entries/`, or use the Add agent issue form. Entries by the maintainer are tagged "(maintainer)". No sponsors, affiliate links or tracking parameters.
