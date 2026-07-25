from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

PORT_SKILL_NAMES = [
    "port-antigravity-to-claude-code",
    "port-antigravity-to-claude-code-checker",
    "port-antigravity-to-codex",
    "port-antigravity-to-codex-checker",
    "port-claude-code-to-antigravity",
    "port-claude-code-to-antigravity-checker",
    "port-claude-code-to-codex",
    "port-claude-code-to-codex-checker",
    "port-codex-to-antigravity",
    "port-codex-to-antigravity-checker",
    "port-codex-to-claude-code",
    "port-codex-to-claude-code-checker",
]


@pytest.mark.parametrize("skill_name", PORT_SKILL_NAMES)
def test_no_unresolved_placeholders(skill_name):
    skill_md = REPO_ROOT / ".claude" / "skills" / skill_name / "SKILL.md"
    assert skill_md.exists(), f"missing {skill_md}"
    content = skill_md.read_text(encoding="utf-8")
    assert "{{" not in content, f"{skill_md} still has an unresolved placeholder"
