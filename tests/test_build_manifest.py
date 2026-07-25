import importlib.util
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
BUILD_MANIFEST_PATH = (
    REPO_ROOT
    / ".claude"
    / "skills"
    / "antigravity-docs-index-builder"
    / "scripts"
    / "build_manifest.py"
)


def _load_build_manifest():
    spec = importlib.util.spec_from_file_location("build_manifest", BUILD_MANIFEST_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


build_manifest = _load_build_manifest()


def test_find_bundle_name_happy_path():
    html = '<html><head><script defer src="main-abc123XYZ.js"></script></head></html>'
    assert build_manifest.find_bundle_name(html) == "main-abc123XYZ.js"


def test_find_bundle_name_missing_bundle_exits():
    html = '<html><head><script src="other-abc123.js"></script></head></html>'
    with pytest.raises(SystemExit):
        build_manifest.find_bundle_name(html)


# One record has its keys in non-canonical order (tests the "tolerant of key
# order" claim in the docstring); the last record shares a (path, filename)
# key with the one before it and must be dropped by the dedup logic.
STRUCTURE_JS = (
    'var x=[{section:"IDE",path:"editor",slug:"editor/rules",filename:"ide-rules"},'
    '{filename:"ide-hooks",slug:"editor/hooks",path:"editor",section:"IDE"},'
    '{section:"CLI",path:"cli",slug:"cli/settings",filename:"cli-settings"},'
    '{section:"CLI",path:"cli",slug:"cli/settings-dup",filename:"cli-settings"}];'
)


def test_parse_structure_happy_path_tolerates_key_order_and_dedupes():
    result = build_manifest.parse_structure(STRUCTURE_JS)
    keys = [(r["path"], r["filename"]) for r in result]
    assert keys == [
        ("editor", "ide-rules"),
        ("editor", "ide-hooks"),
        ("cli", "cli-settings"),
    ]


def test_parse_structure_missing_exits():
    with pytest.raises(SystemExit):
        build_manifest.parse_structure("var x = {}; // no matching records here")


LLMS_TXT_SAMPLE = (
    "# Antigravity docs\n"
    "\n"
    "- [Getting started](https://antigravity.google/docs/get-started): how to install and run\n"
    "- [IDE rules](https://antigravity.google/docs/editor/rules): configure project rules\n"
    "- [Trailing slash slug](https://antigravity.google/docs/trailing/): normalizes trailing slash\n"
    "This line is not a valid entry and should be skipped.\n"
    "- [Broken entry missing colon](https://antigravity.google/docs/broken)\n"
)


def test_parse_llms_happy_path():
    result = build_manifest.parse_llms(LLMS_TXT_SAMPLE)
    assert result == {
        "get-started": {
            "title": "Getting started",
            "description": "how to install and run",
        },
        "editor/rules": {
            "title": "IDE rules",
            "description": "configure project rules",
        },
        "trailing": {
            "title": "Trailing slash slug",
            "description": "normalizes trailing slash",
        },
    }
