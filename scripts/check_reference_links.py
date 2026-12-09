#!/usr/bin/env python3
"""Check public source references without making offline validation use the network."""

from __future__ import annotations

import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urldefrag
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_URL = re.compile(r"""https?://[^\s<>`"')\]|]+""")


def references(root: Path) -> dict[str, list[str]]:
    result: dict[str, list[str]] = {}
    paths = [root / "README.md", root / "diagrams" / "assets-manifest.json"]
    for folder in ("docs", "patterns", "anti-patterns", "examples", ".agents", "sources", "diagrams"):
        paths.extend(sorted((root / folder).rglob("*.md")))
    for path in paths:
        if not path.is_file():
            continue
        text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.DOTALL)
        for match in PUBLIC_URL.finditer(text):
            url = urldefrag(match[0].rstrip(".,;:"))[0]
            locations = result.setdefault(url, [])
            location = path.relative_to(root).as_posix()
            if location not in locations:
                locations.append(location)
    return dict(sorted(result.items()))


def probe(url: str) -> dict[str, object]:
    request = Request(url, headers={"User-Agent": "Agent-Systems-Field-Guide-Link-Check/1.0"})
    try:
        with urlopen(request, timeout=20) as response:
            return {"url": url, "status": response.status, "final_url": response.url, "error": None}
    except HTTPError as exc:
        with exc:
            return {"url": url, "status": exc.code, "final_url": exc.url, "error": str(exc)}
    except (URLError, TimeoutError, OSError) as exc:
        return {"url": url, "status": None, "final_url": None, "error": str(exc)}


def check_coverage(report: dict[str, object], urls: set[str]) -> list[str]:
    rows = report["links"]
    if not isinstance(rows, list):
        raise ValueError("report links must be a list")
    recorded = {row["url"]: row for row in rows}
    errors = [f"not checked: {url}" for url in sorted(urls - recorded.keys())]
    for url in sorted(urls & recorded.keys()):
        row = recorded[url]
        status = row.get("status")
        if type(status) is not int or not 200 <= status < 300 or row.get("error"):
            errors.append(f"unresolved: {url} ({status}, {row.get('error')})")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--refresh", action="store_true", help="Make public GET requests and save results.")
    args = parser.parse_args(argv)
    urls = references(args.root)
    if args.refresh:
        with ThreadPoolExecutor(max_workers=4) as executor:
            rows = list(executor.map(probe, urls))
        for row in rows:
            row["referenced_by"] = urls[str(row["url"])]
        report: dict[str, object] = {
            "checked_at": datetime.now(UTC).isoformat(),
            "method": "HTTP GET, follow redirects, 20-second timeout, response headers only",
            "scope": (
                "HTTP URLs outside fenced code in README, docs, patterns, anti-patterns, "
                "examples, .agents, sources, diagrams, and the diagram asset manifest"
            ),
            "limits": "Does not validate fragments, execute examples, or prove that text supports a claim.",
            "links": rows,
        }
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    else:
        report = json.loads(args.report.read_text(encoding="utf-8"))
    errors = check_coverage(report, set(urls))
    for error in errors:
        print(error, file=sys.stderr)
    print(f"references={len(urls)} unresolved={len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
