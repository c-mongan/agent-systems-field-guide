from __future__ import annotations

import json
import shutil
import subprocess
import sys
from base64 import b64decode
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import pytest

from agent_field_guide import diagrams
from agent_field_guide.cli import main
from agent_field_guide.okf import export_knowledge

ROOT = Path(__file__).resolve().parents[1]
NAMES = {
    "context-budget",
    "decision-tree",
    "decomposition-flow",
    "delivery-lifecycle",
    "evaluation-loop",
    "hero",
    "primitive-map",
    "progressive-disclosure",
    "routing-proof",
    "support-authority",
}


def test_diagrams_are_current() -> None:
    output = ROOT / "diagrams"
    assert diagrams.check_diagrams(output) == []
    assert {path.stem for path in output.glob("*.drawio")} == NAMES
    for name in NAMES:
        xml = ET.parse(output / f"{name}.drawio")
        assert xml.find(".//mxGraphModel").get("pageWidth") == "794"
        cells = list(xml.iter("mxCell"))
        ids = {cell.get("id") for cell in cells}
        assert len(ids) == len(cells)
        assert any(cell.get("value") and "text;" in cell.get("style", "") for cell in cells)
        assert any("data:image/svg+xml," in cell.get("style", "") for cell in cells)
        for cell in cells:
            if cell.get("edge"):
                assert {cell.get("source"), cell.get("target")} <= ids
                assert "endArrow=block;" in cell.get("style", "")
            geometry = cell.find("mxGeometry")
            if cell.get("vertex"):
                assert int(geometry.get("x")) + int(geometry.get("width")) <= 794
                assert int(geometry.get("y")) + int(geometry.get("height")) <= 559
        svg = ET.parse(output / f"{name}.svg").getroot()
        assert svg.get("role") == "img"
        assert all(not item.tag.endswith("foreignObject") for item in svg.iter())
        assert (output / f"{name}.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n")


def test_asset_manifest_matches_embedded_icons() -> None:
    output = ROOT / "diagrams"
    manifest = json.loads((output / "assets-manifest.json").read_text())
    assets = manifest["assets"]
    assert set(manifest["diagrams"]) == NAMES
    assert len(list(diagrams.DEFAULT_ASSETS.glob("*.svg"))) == len(assets)
    for asset in assets.values():
        assert asset["license"] == "MIT"
        assert not asset["fallback"]
        assert asset["checksum"] == "sha256:" + sha256((output / asset["file"]).read_bytes()).hexdigest()
    for name, icons in manifest["diagrams"].items():
        cells = ET.parse(output / f"{name}.drawio").iter("mxCell")
        data = (cell.get("style", "").partition("data:image/svg+xml,")[2].partition(";")[0] for cell in cells)
        actual = {"sha256:" + sha256(b64decode(payload)).hexdigest() for payload in data if payload}
        assert actual == {assets[icon]["checksum"] for icon in icons}


def test_routing_proof_matches_frozen_lab() -> None:
    lab = ROOT / "labs/04-overlapping-skills"
    comparison = json.loads((lab / "results/comparison.json").read_text())
    assert comparison["model_benchmark"] is False
    count = len((lab / "cases.jsonl").read_text().splitlines())
    assert count == 24
    xml = ET.parse(ROOT / "diagrams/routing-proof.drawio")
    for metric, key in (("accuracy", "accuracy"), ("ambiguity_rate", "ambiguity")):
        for variant in ("baseline", "candidate"):
            value = comparison["metrics"][metric][variant]
            label = xml.find(f".//mxCell[@id='{key}-{variant.title()}-value']")
            assert label.get("value") == f"{value:.1%}"
            bar = xml.find(f".//mxCell[@id='{key}-{variant.title()}-bar']/mxGeometry")
            track = xml.find(f".//mxCell[@id='{key}-{variant.title()}-track']/mxGeometry")
            assert int(bar.get("width")) * count == int(track.get("width")) * round(value * count)
    assert "Not a live model benchmark" in xml.find(".//mxCell[@id='footer']").get("value")


@pytest.mark.parametrize("extension", ["drawio", "svg", "png"])
def test_diagram_drift(tmp_path: Path, extension: str) -> None:
    output = shutil.copytree(ROOT / "diagrams", tmp_path / "diagrams")
    name = f"hero.{extension}"
    (output / name).write_text("broken")
    assert diagrams.check_diagrams(output) == [name]


def test_bad_render_manifest(tmp_path: Path) -> None:
    assert diagrams.check_diagrams(tmp_path) == [diagrams.MANIFEST]
    (tmp_path / diagrams.MANIFEST).write_text("[]")
    assert diagrams.check_diagrams(tmp_path) == [diagrams.MANIFEST]
    (tmp_path / diagrams.MANIFEST).write_text(json.dumps({"drawio": diagrams.DRAWIO_VERSION, "sha256": {}}))
    assert diagrams.check_diagrams(tmp_path) == [diagrams.MANIFEST]


def test_missing_diagram_asset_is_reported(tmp_path: Path) -> None:
    output = shutil.copytree(ROOT / "diagrams", tmp_path / "diagrams")
    shutil.copytree(diagrams.DEFAULT_ASSETS, output / "assets")
    (output / "assets/lock.svg").unlink()
    assert diagrams.check_diagrams(output) == ["assets/lock.svg"]


def test_wheel_contains_usable_diagram_assets(tmp_path: Path) -> None:
    project = tmp_path / "project"
    project.mkdir()
    shutil.copytree(ROOT / "src", project / "src", ignore=shutil.ignore_patterns("*.egg-info", "__pycache__"))
    for name in ("pyproject.toml", "README.md", "LICENSE"):
        shutil.copyfile(ROOT / name, project / name)
    wheels = tmp_path / "wheels"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "pip",
            "wheel",
            "--no-build-isolation",
            "--no-deps",
            "--no-index",
            "--wheel-dir",
            str(wheels),
            str(project),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    installed = tmp_path / "installed"
    with ZipFile(next(wheels.glob("*.whl"))) as wheel:
        wheel.extractall(installed)
    assets = installed / "agent_field_guide/diagram_assets"
    assert (assets / "LICENSE-Tabler.txt").read_bytes() == (
        diagrams.DEFAULT_ASSETS / "LICENSE-Tabler.txt"
    ).read_bytes()
    for source in diagrams.DEFAULT_ASSETS.glob("*.svg"):
        assert (assets / source.name).read_bytes() == source.read_bytes()
    result = subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            "import sys; from pathlib import Path; sys.path.insert(0, sys.argv[1]); "
            "from agent_field_guide.diagrams import assets_for, diagram_sheets; "
            "print('\\n'.join(sorted(diagram_sheets(assets_for(Path('output'))))))",
            str(installed),
        ],
        cwd=tmp_path,
        check=True,
        capture_output=True,
        text=True,
    )
    assert set(result.stdout.splitlines()) == NAMES


def test_build_preserves_svg_return_and_records_all_renders(monkeypatch, tmp_path: Path) -> None:
    def export(_program, *args):
        if args == ("--version",):
            return diagrams.DRAWIO_VERSION
        output = Path(args[args.index("--output") + 1])
        extension = args[args.index("--format") + 1]
        for path in output.glob("*.drawio"):
            payload = b'<svg xmlns="http://www.w3.org/2000/svg"><text>Example</text></svg>'
            if extension == "png":
                payload = (ROOT / "diagrams/hero.png").read_bytes()
            path.with_suffix(f".{extension}").write_bytes(payload)

    monkeypatch.setattr(diagrams.shutil, "which", lambda _: "/test/drawio")
    monkeypatch.setattr(diagrams, "_run_drawio", export)
    built = diagrams.build_diagrams(tmp_path)
    assert set(built) == {f"{name}.svg" for name in NAMES}
    assert 'role="img"' in built["hero.svg"]
    assert diagrams.check_diagrams(tmp_path) == []


def test_okf_export(tmp_path: Path) -> None:
    output = tmp_path / "knowledge.json"
    payload = export_knowledge(ROOT, output)
    assert output.exists()
    assert len(payload["records"]) >= 16
    assert {record["type"] for record in payload["records"]} == {"Pattern", "AntiPattern"}


def test_cli_adapter_and_eval(capsys, tmp_path: Path) -> None:
    assert main(["adapter", "render", "codex", "route"]) == 0
    rendered = json.loads(capsys.readouterr().out)
    assert rendered["adapter"] == "codex"
    output = tmp_path / "comparison.json"
    assert (
        main(
            [
                "eval",
                "compare",
                str(ROOT / "evals/fixtures/baseline.jsonl"),
                str(ROOT / "evals/fixtures/candidate.jsonl"),
                "--output",
                str(output),
            ]
        )
        == 0
    )
    result = json.loads(capsys.readouterr().out)
    assert result["paired_cases"] == 6
    assert output.exists()


def test_cli_skill_check_and_lab(capsys) -> None:
    assert main(["check-skills", str(ROOT)]) == 0
    assert json.loads(capsys.readouterr().out)["ok"] is True
    assert main(["lab", "run", "04-overlapping-skills", "--root", str(ROOT)]) == 0
    assert json.loads(capsys.readouterr().out)["ok"] is True


def test_cli_diagrams_and_okf(capsys, tmp_path: Path) -> None:
    assert main(["diagrams", "check", "--root", str(ROOT)]) == 0
    assert json.loads(capsys.readouterr().out)["ok"] is True
    relative = tmp_path.name + "/knowledge.json"
    # export path is relative to the repository root, so use a temporary folder inside it
    target_dir = ROOT / tmp_path.name
    try:
        assert main(["okf", "export", "--root", str(ROOT), "--output", relative]) == 0
        assert json.loads(capsys.readouterr().out)["records"] >= 16
        assert (ROOT / relative).exists()
    finally:
        if target_dir.exists():
            import shutil

            shutil.rmtree(target_dir)


def test_cli_diagram_build_reports_missing_exporter(monkeypatch, capsys, tmp_path: Path) -> None:
    monkeypatch.setattr(diagrams.shutil, "which", lambda _: None)
    assert main(["diagrams", "build", "--root", str(tmp_path)]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    error = json.loads(captured.err)
    assert error["ok"] is False
    assert f"drawio {diagrams.DRAWIO_VERSION} is required" in error["error"]
    assert not (tmp_path / "diagrams").exists()


def test_cli_live_adapter_requires_explicit_acknowledgement(capsys, tmp_path: Path) -> None:
    code = main(
        [
            "adapter",
            "run",
            "codex",
            "route",
            "--output-dir",
            str(tmp_path),
        ]
    )
    assert code == 2
    payload = json.loads(capsys.readouterr().err)
    assert payload["error"] == "refusing live execution without --execute"
