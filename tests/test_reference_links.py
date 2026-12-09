from __future__ import annotations

import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_reference_links.py"
SPEC = importlib.util.spec_from_file_location("check_reference_links", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
links = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(links)


def test_reference_inventory_deduplicates_and_ignores_code(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text(
        "[one](https://example.com/a#one)\n"
        "[two](https://example.com/a#two)\n"
        "```md\n[placeholder](https://invalid.example)\n```\n"
        "![diagram](https://example.com/image.png)\n"
        "Bare https://example.com/bare.\n"
        "[reference]: https://example.com/reference\n"
    )
    (tmp_path / "diagrams").mkdir()
    (tmp_path / "diagrams/assets-manifest.json").write_text('{"source_url": "https://example.com/icon.svg"}')
    assert links.references(tmp_path) == {
        "https://example.com/a": ["README.md"],
        "https://example.com/bare": ["README.md"],
        "https://example.com/icon.svg": ["diagrams/assets-manifest.json"],
        "https://example.com/image.png": ["README.md"],
        "https://example.com/reference": ["README.md"],
    }


def test_missing_or_failed_checks_never_pass() -> None:
    report = {
        "links": [
            {"url": "https://example.com/ok", "status": 200, "error": None},
            {"url": "https://example.com/blocked", "status": 403, "error": "Forbidden"},
        ]
    }
    errors = links.check_coverage(
        report,
        {"https://example.com/ok", "https://example.com/blocked", "https://example.com/new"},
    )
    assert errors == [
        "not checked: https://example.com/new",
        "unresolved: https://example.com/blocked (403, Forbidden)",
    ]
