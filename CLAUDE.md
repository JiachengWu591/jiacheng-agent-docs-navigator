## What This Project Does

`jiacheng-agent-docs-navigator` is a three-layer Agent Skill stack that discovers, 
organizes, and teaches Claude how to learn from the *official* documentation of AI 
coding agents — rather than relying on outdated training data or assumptions.

Because tools like Claude Code, Gemini, and Codex change their commands, config,
and workflows frequently, this project provides a repeatable discovery-and-learning 
workflow that produces accurate, grounded, source-verified answers. It currently 
targets Claude Code, Google Gemini (antigravity), and OpenAI Codex.

**The Three Layers:**
1. **Documentation Experts** — Three independent doc experts (claude-code-docs, codex-docs, antigravity-docs) that fetch and answer questions from live docs.
2. **Concept Alignment** — A knowledge base that maps the same concept across all three tools, showing how each one solves the same problem differently.
3. **Portable Skills** — Skill generators that translate a project's configuration from one tool to another.

## Development Setup

**Package Manager:** uv (via mise)

**Core Configuration Files:**
- `mise.toml` - Project tasks and tool versions (Python 3.12, uv)
- `pyproject.toml` - Dependencies and project metadata
- `.venv/` - Virtual environment directory

**Available Tasks:**
- `mise run venv-create` - Create Python virtual environment
- `mise run venv-remove` - Remove virtual environment
- `mise run inst` - Install Python dependencies
