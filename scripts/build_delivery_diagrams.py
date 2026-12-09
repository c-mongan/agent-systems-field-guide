"""Maintain delivery diagrams through the shared field-guide diagram registry."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "diagrams"


def main() -> int:
    sys.path.insert(0, str(ROOT / "src"))
    from agent_field_guide.diagrams import (
        DELIVERY,
        assets_for,
        build_diagrams,
        check_diagrams,
        diagram_sheets,
    )

    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="verify the shared source and render manifest")
    mode.add_argument("--render", action="store_true", help="rebuild all source and render artifacts")
    args = parser.parse_args()
    if args.check:
        stale = check_diagrams(OUTPUT)
        if stale:
            parser.exit(1, "Stale diagram artifacts:\n" + "\n".join(stale) + "\n")
    elif args.render:
        try:
            build_diagrams(OUTPUT)
        except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
            parser.exit(1, f"{error}\n")
    else:
        sheets = diagram_sheets(assets_for(OUTPUT))
        OUTPUT.mkdir(parents=True, exist_ok=True)
        for name in DELIVERY:
            (OUTPUT / f"{name}.drawio").write_bytes(sheets[name].xml())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
