from __future__ import annotations

import importlib.util
import subprocess
from pathlib import Path
from types import ModuleType
from xml.etree import ElementTree as ET

import pytest

ROOT = Path(__file__).resolve().parents[1]


def generator() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "delivery_diagrams", ROOT / "scripts/build_delivery_diagrams.py"
    )
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_source_drift_fails_closed(monkeypatch, tmp_path: Path) -> None:
    module = generator()
    monkeypatch.setattr(module, "OUTPUT", tmp_path)
    monkeypatch.setattr("sys.argv", ["build_delivery_diagrams.py"])
    assert module.main() == 0
    monkeypatch.setattr("sys.argv", ["build_delivery_diagrams.py", "--check"])
    assert module.main() == 0
    (tmp_path / "support-authority.drawio").write_text("<broken/>")
    with pytest.raises(SystemExit) as error:
        module.main()
    assert error.value.code == 1


def test_shadow_route_is_before_approval() -> None:
    tree = ET.fromstring(generator().authority())
    edges = {(cell.get("source"), cell.get("target")) for cell in tree.iter("mxCell") if cell.get("edge")}
    assert ("validate", "shadow") in edges
    assert ("approval", "shadow") not in edges
    assert ("shadow", "provider") not in edges
    assert ("approval", "dispatch") in edges
    assert ("ledger", "reconcile") in edges


def test_export_failure_preserves_existing_png(monkeypatch, tmp_path: Path) -> None:
    module = generator()
    source = tmp_path / "example.drawio"
    source.write_text("<mxfile/>")
    png = source.with_suffix(".png")
    png.write_bytes(b"existing render")

    def failed(*args, **kwargs):
        assert kwargs["timeout"] == 60
        return subprocess.CompletedProcess(args[0], 1, "", "renderer unavailable")

    monkeypatch.setattr(module.subprocess, "run", failed)
    with pytest.raises(RuntimeError, match="renderer unavailable"):
        module.render("drawio", source)
    assert png.read_bytes() == b"existing render"
