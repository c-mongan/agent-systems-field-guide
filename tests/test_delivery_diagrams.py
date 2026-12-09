from __future__ import annotations

import importlib.util
import shutil
import subprocess
from pathlib import Path
from types import ModuleType
from xml.etree import ElementTree as ET

import pytest

from agent_field_guide import diagrams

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
    output = shutil.copytree(ROOT / "diagrams", tmp_path / "diagrams")
    monkeypatch.setattr(module, "OUTPUT", output)
    monkeypatch.setattr("sys.argv", ["build_delivery_diagrams.py"])
    assert module.main() == 0
    monkeypatch.setattr("sys.argv", ["build_delivery_diagrams.py", "--check"])
    assert module.main() == 0
    (output / "support-authority.drawio").write_text("<broken/>")
    with pytest.raises(SystemExit) as error:
        module.main()
    assert error.value.code == 1


def test_shadow_route_is_before_approval() -> None:
    tree = ET.parse(ROOT / "diagrams/support-authority.drawio")
    edges = {(cell.get("source"), cell.get("target")) for cell in tree.iter("mxCell") if cell.get("edge")}
    assert ("validate", "shadow") in edges
    assert ("approval", "shadow") not in edges
    assert ("shadow", "provider") not in edges
    assert ("ledger", "approval") in edges
    assert ("approval", "dispatch") in edges
    assert ("ledger", "reconcile") in edges
    assert {source for source, target in edges if target == "provider"} == {"pending"}


def test_export_failure_preserves_existing_artifact(monkeypatch, tmp_path: Path) -> None:
    png = tmp_path / "support-authority.png"
    png.write_bytes(b"existing render")

    def failed(*args, **kwargs):
        assert kwargs["timeout"] == 60
        if args[0][-1] == "--version":
            return subprocess.CompletedProcess(args[0], 0, diagrams.DRAWIO_VERSION, "")
        return subprocess.CompletedProcess(args[0], 1, "", "renderer unavailable")

    monkeypatch.setattr(diagrams.shutil, "which", lambda _: "/test/drawio")
    monkeypatch.setattr(diagrams.subprocess, "run", failed)
    with pytest.raises(RuntimeError, match="renderer unavailable"):
        diagrams.build_diagrams(tmp_path)
    assert png.read_bytes() == b"existing render"


def test_render_missing_or_wrong_version(monkeypatch) -> None:
    monkeypatch.setattr(diagrams.shutil, "which", lambda _: None)
    with pytest.raises(RuntimeError, match="required on PATH"):
        diagrams.find_drawio()
    monkeypatch.setattr(diagrams.shutil, "which", lambda _: "/test/drawio")
    monkeypatch.setattr(diagrams, "_run_drawio", lambda *_: "0.0.0")
    with pytest.raises(RuntimeError, match=r"found 0\.0\.0"):
        diagrams.find_drawio()
