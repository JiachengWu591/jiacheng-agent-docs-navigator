import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
REF_DIR = REPO_ROOT / ".claude" / "skills" / "coding-agent-concept-mapping" / "ref"

# 00-context-index.md is the generated rollup, not a detail file, and has a
# different table shape (no Porting-in notes row, no Sources section) -- it
# is deliberately excluded, same as the generator's own SKILL.md in
# test_no_placeholders.py.
CONCEPT_FILES = [
    "01-project-prompt.md",
    "02-project-settings.md",
    "03-skills.md",
    "04-custom-commands.md",
    "05-hooks.md",
    "06-mcp-servers.md",
    "07-subagents.md",
    "08-permissions.md",
]

SOURCES_HEADING_RE = re.compile(r"^## \d+\. Sources$", re.MULTILINE)
TABLE_ROW_RE = re.compile(r"^\|.+\|$")

FIXED_COLUMNS = ["Claude Code", "Codex", "Antigravity"]


def _table_blocks(content):
    blocks = []
    current = []
    for line in content.splitlines():
        if TABLE_ROW_RE.match(line.strip()):
            current.append(line.strip())
        elif current:
            blocks.append(current)
            current = []
    if current:
        blocks.append(current)
    return blocks


def _row_cells(row):
    return [cell.strip() for cell in row.strip("|").split("|")]


@pytest.mark.parametrize("filename", CONCEPT_FILES)
def test_has_sources_section(filename):
    content = (REF_DIR / filename).read_text(encoding="utf-8")
    assert SOURCES_HEADING_RE.search(content), (
        f"{filename} is missing a numbered '## N. Sources' heading"
    )


@pytest.mark.parametrize("filename", CONCEPT_FILES)
def test_tables_have_fixed_column_order(filename):
    content = (REF_DIR / filename).read_text(encoding="utf-8")
    blocks = _table_blocks(content)
    assert blocks, f"{filename} has no comparison tables"
    for block in blocks:
        header_cells = _row_cells(block[0])
        assert header_cells[1:4] == FIXED_COLUMNS, (
            f"{filename}: table header {block[0]!r} does not use the fixed "
            f"Claude Code / Codex / Antigravity column order"
        )


@pytest.mark.parametrize("filename", CONCEPT_FILES)
def test_tables_end_with_porting_in_notes(filename):
    content = (REF_DIR / filename).read_text(encoding="utf-8")
    blocks = _table_blocks(content)
    assert blocks, f"{filename} has no comparison tables"
    for block in blocks:
        last_row_cells = _row_cells(block[-1])
        assert last_row_cells[0] == "Porting-in notes", (
            f"{filename}: table starting {block[0]!r} does not end with a "
            f"'Porting-in notes' row"
        )
