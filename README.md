# jiacheng-agent-docs-navigator

A three-layer Agent Skill stack that keeps Claude current with the live documentation of AI coding tools — by fetching the authoritative source every time instead of relying on stale training data.

## What It Does

When Claude Code, Codex, and Gemini change their commands, configs, and workflows (which they do constantly), outdated training data becomes a liability. This project solves that by building **the mechanism that keeps producing fresh answers** rather than the answer itself.

It works in three layers:

1. **Documentation Experts** — Three independent skills (`claude-code-docs`, `codex-docs`, `antigravity-docs`) that fetch live official docs and answer questions grounded in real content.
2. **Concept Alignment** — A knowledge base (`coding-agent-concept-mapping`) that maps the same concept across all three tools, showing how each one solves the same problem differently.
3. **Portable Skills** — Generators (`port-coding-agent-skill-generator`) that translate a project's configuration from one tool to another, automating repetitive migrations.

The design repeats one idea: **don't cache the answer; build the discoverer**.

## Quick Start

The entry point is the documentation experts. Inside Claude Code:

```
/claude-code-docs How do I set up a hook that runs after every file write?
/codex-docs How do I call the API directly without the Codex wrapper?
/antigravity-docs What permissions do I need for the Dataflow runner?
```

No Python env required. The skills handle everything.

## The Core Insight

When your tools move faster than your training data, the gap becomes a problem. Rather than chase each update manually, this project demonstrates a framework that works across *any* changing tool: discover the authoritative source (a docs page, an API endpoint, a config file), extract the structure, and encode it as a repeatable query. The same skeleton applies to code migrations, feature discovery, and cross-platform portability.

## What's Inside

- **`.claude/skills/`** — The three-layer stack (doc experts, concept mapper, port generators) and supporting scaffolding.
- **`.agents/skills/`** — Tool-neutral mirrors of the experts, demonstrating portability across Claude, OpenAI, and Google ecosystems.
- **`docs/`** — Project overview and architecture docs (4 sections, English only).
- **`tests/`** — Structural lint tests and fixture tests for the concept-mapping standard.

## License & Attribution

Built by Jiacheng Wu. The methodology is transferable — use the three-layer pattern wherever your tools change faster than your assumptions.
