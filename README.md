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

**50 agents.** Links last checked on 2026-12-28.

## Contents

- [General-Purpose Agents](#general-purpose-agents)
- [Browser and Computer Use](#browser-and-computer-use)
- [Research](#research)
- [Data and Analytics](#data-and-analytics)
- [Customer Support](#customer-support)
- [Sales and Marketing](#sales-and-marketing)
- [Security](#security)
- [Personal Productivity](#personal-productivity)
- [Frameworks](#frameworks)
- [Platforms](#platforms)
- [For AI Agents](#for-ai-agents)
- [Guides](#guides)
- [Limits](#limits)

## General-Purpose Agents

Agents that take a goal in plain language and work through many kinds of tasks.

- [Manus](https://manus.im) - General agent that plans and runs long tasks in its own cloud computer. Pick it when you want to hand off a multi-step task and get files back. closed source, freemium.
- [Octuo](https://tutuo.ai/en/octuo/) - Coordinator that runs Claude Code, Codex and other agents you already use from one place, especially for long tasks. Pick it when you want one entry point to delegate work across multiple agent products and accounts and follow up until it is done. closed source, paid.
- [OpenManus](https://github.com/FoundationAgents/OpenManus) - Open-source general agent that plans and uses browser, code and file tools. Pick it when you want a Manus-style agent on your own machine. MIT, self-hostable, free.
- [Orkas](https://orkas.ai/) - A desktop agent team that turns project goals and files into research, briefings, and editable documents. Pick it when you want a lead agent to coordinate specialists on a project and keep the workspace on your computer. MIT, self-hostable, freemium.
- [remio](https://www.remio.ai/) - Desktop AI agent that uses files, meetings, and connected sources to create editable documents, spreadsheets, and presentations. Pick it when you want an agent to research across your existing work and produce editable Office files. closed source, freemium.

## Browser and Computer Use

Agents that drive a web browser or a desktop: click, type, read the screen.

- [Comet](https://www.perplexity.ai/comet) - Perplexity's web browser with a built-in assistant that acts on pages. Pick it when you want an agent built into your everyday browser. closed source, freemium.
- [Nanobrowser](https://nanobrowser.ai) - Chrome extension that runs multi-agent web tasks with your own model keys. Pick it when you want a browser agent inside your own Chrome profile. Apache-2.0, self-hostable, free.
- [Skyvern](https://www.skyvern.com) - Automates browser workflows such as forms and downloads using vision and a model. Pick it when you need to automate forms on many different websites. AGPL-3.0, self-hostable, freemium.

## Research

Agents that search, read many sources and write a cited report.

- [Agon](https://github.com/AutoResearch-Factory/Agon) - Runs omnidisciplinary research loops with 18 agent roles as a Claude Code plugin, from literature reading to experiments. Pick it when you want an autonomous research loop across multiple fields using reusable Claude Code prompts. MIT, self-hostable, free.
- [GPT Researcher](https://gptr.dev) - Researches a question across many web sources and writes a cited report. Pick it when you want deep research reports you can self-host. Apache-2.0, self-hostable, free.

## Data and Analytics

Agents that query, clean, chart and explain data.

- [Improvado AI Agent](https://improvado.io/products/ai-agent) - Analyzes connected marketing data, compares campaign results, and turns findings into charts and reports. Pick it when you want to investigate a change in campaign spend or results across several connected ad and analytics sources. closed source, paid.
- [Julius AI](https://julius.ai) - Analyzes spreadsheets and databases from plain questions and makes charts. Pick it when you want analysis and charts without writing code. closed source, freemium.

## Customer Support

Agents that answer and resolve customer tickets, chats and emails.

- [Communicate](https://communicate.so) - AI support agent that answers customer questions from your own docs. Pick it when you want customer questions answered from your documentation. closed source, paid.
- [Decagon](https://decagon.ai) - Enterprise customer support agents for chat, email and voice. Pick it when you run large-scale enterprise support. closed source, paid.
- [Fin](https://fin.ai) - Intercom's customer service agent that resolves questions across channels. Pick it when you need a support agent that plugs into an existing help desk. closed source, paid.
- [Sierra](https://sierra.ai) - Platform for branded customer experience agents for large companies. Pick it when you want a managed customer-facing agent for a big brand. closed source, paid.

## Sales and Marketing

Agents that research prospects, write outreach and run campaigns.

- [11x](https://www.11x.ai) - Digital workers for outbound sales prospecting and phone calls. Pick it when you want outbound sales work handled by an agent. closed source, paid.
- [Autotouch AI](https://www.autotouch.ai) - AI sales agent and outbound automation platform that researches accounts, drafts sequences, and syncs CRM with human-in-the-loop approval. Pick it when you want AI sales agents to research prospects and draft outreach while keeping human approval before every message goes out. closed source, paid.
- [FirstSales](https://firstsales.io) - AI SDR for cold email that researches each lead, then writes and sends a personal email. Pick it when you want an agent to research leads and send cold email from unlimited mailboxes with warm-up. closed source, paid.
- [Sofia](https://www.sofia-post.com/en) - Turns photos into network-specific social posts, schedules them after approval and reports how they performed. Pick it when you want to send a product photo over WhatsApp, review the caption and schedule it in the same conversation. closed source, freemium.

## Security

Agents that triage alerts, investigate incidents or test systems.

- [Dropzone AI](https://www.dropzone.ai) - Autonomous SOC analyst that investigates security alerts. Pick it when your security team cannot keep up with alert triage. closed source, paid.
- [PentestGPT](https://github.com/GreyDGL/PentestGPT) - Guides and automates penetration testing steps with a model. Pick it when you run authorized pentests and want an AI co-pilot. MIT, self-hostable, free.

## Personal Productivity

Agents that handle email, calendars, notes and errands for one person.

- [Khoj](https://khoj.dev) - Personal research assistant over your notes and the web, with scheduled tasks. Pick it when you want a self-hosted assistant for your own documents. AGPL-3.0, self-hostable, freemium.
- [Lille](https://github.com/Townsvilledh/free-agent) - Free open-source Android agent with persistent chats, visible-browser tasks and a capped companion wallet. Pick it when you want an autonomous agent on your Android phone with no API key to buy and hard wallet caps, and you have or will create a Fluid crypto wallet to sign in with your Fluid username via WalletConnect. open source, free.
- [Lindy](https://www.lindy.ai) - Assistant agents that handle email, meetings and scheduling. Pick it when you want an agent to triage your inbox and calendar. closed source, freemium.

## Frameworks

Libraries and SDKs for building your own agents.

- [Agent Development Kit](https://google.github.io/adk-docs/) - Google's code-first toolkit for building, evaluating and deploying agents. Pick it when you deploy on Google Cloud or use Gemini models. Apache-2.0, self-hostable, free.
- [Agno](https://docs.agno.com) - Python framework and runtime for agents with memory, knowledge and multi-agent teams. Pick it when you want one package for agents plus a runtime to serve them. Apache-2.0, self-hostable, freemium.
- [Browser Use](https://browser-use.com) - Library that lets a model control a real browser to complete web tasks. Pick it when you need an agent to work through websites without an API. MIT, self-hostable, freemium.
- [CAMEL](https://docs.camel-ai.org/) - Framework for multi-agent role-play, simulations and synthetic data. Pick it when you study agent societies or generate data with many agents. Apache-2.0, self-hostable, free.
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) - Python SDK that runs the agent loop behind Claude Code with your own tools. Pick it when you want Claude's tool loop, file access and permissions in your own app. MIT, self-hostable, free.
- [CrewAI](https://crewai.com) - Python framework for teams of role-based agents that hand tasks to each other. Pick it when you think of the job as several roles working together. MIT, self-hostable, freemium.
- [LangGraph](https://github.com/langchain-ai/langgraph) - Builds stateful agents as graphs with checkpoints, human review steps and streaming. Pick it when you need explicit control over each step and want to pause and resume runs. MIT, self-hostable, free.
- [Letta](https://docs.letta.com/) - Server and SDK for stateful agents with long-term memory that they edit themselves. Pick it when your agent must remember users across many sessions. Apache-2.0, self-hostable, freemium.
- [LiveKit Agents](https://docs.livekit.io/agents) - Framework for real-time voice and video agents over WebRTC and phone calls. Pick it when you need low-latency voice agents you can host yourself. Apache-2.0, self-hostable, freemium.
- [LlamaIndex](https://developers.llamaindex.ai) - Framework for agents and workflows over your own documents and data. Pick it when your agent mainly needs retrieval over private documents. MIT, self-hostable, freemium.
- [Mastra](https://mastra.ai) - TypeScript framework for agents, workflows, memory and evals. Pick it when you build in TypeScript and want agents and workflows in one library. custom license, self-hostable, freemium.
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) - Microsoft's framework for single and multi-agent workflows in Python and .NET. Pick it when you want the successor to AutoGen and Semantic Kernel agents. MIT, self-hostable, free.
- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) - Lightweight Python SDK for agents with tools, handoffs, guardrails and tracing. Pick it when you want a small API and already use OpenAI models. MIT, self-hostable, free.
- [Pipecat](https://pipecat.ai) - Python framework for voice and multimodal conversational agents as pipelines. Pick it when you want to swap speech, model and transport vendors freely. BSD-2-Clause, self-hostable, free.
- [Pydantic AI](https://pydantic.dev/pydantic-ai) - Type-safe Python agent framework with validated structured output and dependency injection. Pick it when you want typed inputs and outputs and already use Pydantic. MIT, self-hostable, free.
- [Semantic Kernel](https://learn.microsoft.com/semantic-kernel/) - Microsoft SDK for adding agents and plugins to C#, Python and Java apps. Pick it when your stack is .NET or Java and you need enterprise support. MIT, self-hostable, free.
- [smolagents](https://huggingface.co/docs/smolagents) - Small library for agents that write and run Python code as their actions. Pick it when you want a minimal code-acting agent that works with open models. Apache-2.0, self-hostable, free.
- [Stagehand](https://stagehand.dev) - Browser automation SDK that mixes plain code with natural-language actions. Pick it when you want scripted browser automation that survives page changes. MIT, self-hostable, free.

## Platforms

Hosted or self-hosted platforms for building, running and managing agents.

- [60db](https://60db.ai) - Voice AI platform with a voice agents API, text to speech and speech to text on its own models. Pick it when you want to build phone voice agents on one API for speech and calls. closed source, freemium.
- [Dify](https://dify.ai) - Visual platform for building agents, workflows and RAG apps with a built-in API. Pick it when you want a self-hosted visual builder with knowledge bases. custom license, self-hostable, freemium.
- [Langflow](https://www.langflow.org) - Visual editor for agent and RAG flows that you can serve as an API. Pick it when you want to prototype agent flows by dragging components. MIT, self-hostable, free.
- [n8n](https://n8n.io) - Workflow automation platform with AI agent nodes and hundreds of integrations. Pick it when your agent must act across many business apps. closed source, self-hostable, freemium.
- [Relevance AI](https://relevanceai.com) - No-code platform for building teams of AI agents for sales and operations. Pick it when you want business agents without writing code. closed source, freemium.
- [Retell AI](https://www.retellai.com) - Platform for building and deploying phone call agents. Pick it when you want hosted call-center voice agents. closed source, paid.
- [Vapi](https://vapi.ai) - Developer platform for voice agents that answer and make phone calls. Pick it when you need phone voice agents through an API. closed source, paid.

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
