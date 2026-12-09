"""Build guide diagrams from editable draw.io XML and verify the published artifacts."""

from __future__ import annotations

import json
import shutil
import subprocess
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.sax.saxutils import escape

from .diagram_drawio import Sheet

DRAWIO_VERSION = "31.5.3"
MANIFEST = "renders.json"
DELIVERY = ("delivery-lifecycle", "support-authority")
ARTIFACTS = ("drawio", "svg", "png")
DEFAULT_ASSETS = Path(__file__).resolve().parents[2] / "diagrams" / "assets"


def diagram_sheets(assets: Path) -> dict[str, Sheet]:
    from .diagram_layouts import REGISTRY

    sheets = {}
    for name, (title, description, draw) in REGISTRY.items():
        sheet = Sheet(name, title, description, assets)
        draw(sheet)
        sheets[name] = sheet
    return sheets


def assets_for(output: Path) -> Path:
    local = output / "assets"
    return local if local.is_dir() else DEFAULT_ASSETS


def _run_drawio(exporter: str, *args: str) -> str:
    result = subprocess.run([exporter, *args], capture_output=True, text=True, check=False, timeout=60)
    if result.returncode:
        raise RuntimeError(f"draw.io export failed:\n{result.stdout}{result.stderr}")
    return result.stdout.strip()


def find_drawio() -> str:
    exporter = shutil.which("drawio")
    if exporter is None:
        raise RuntimeError(f"drawio {DRAWIO_VERSION} is required on PATH to build; check does not need it")
    version = _run_drawio(exporter, "--version")
    if version != DRAWIO_VERSION:
        raise RuntimeError(f"Expected drawio {DRAWIO_VERSION}, found {version}")
    return exporter


def export_batch(
    exporter: str,
    output: Path,
    sheets: dict[str, Sheet],
    formats: tuple[str, ...] = ("svg", "png"),
) -> None:
    sources = [str(output / f"{name}.drawio") for name in sheets]
    for extension in formats:
        options = (
            ("--scale", "2")
            if extension == "png"
            else (
                "--embed-svg-images",
                "--embed-svg-fonts",
                "false",
            )
        )
        _run_drawio(
            exporter,
            "--disable-update",
            "--export",
            "--format",
            extension,
            "--size",
            "page",
            "--theme",
            "light",
            *options,
            "--output",
            str(output),
            *sources,
        )
        for name, sheet in sheets.items():
            artifact = output / f"{name}.{extension}"
            if not artifact.is_file() or artifact.stat().st_size == 0:
                raise RuntimeError(f"draw.io produced no {artifact.name}")
            if extension == "svg":
                svg = artifact.read_text(encoding="utf-8")
                if "<foreignObject" in svg or "<svg " not in svg:
                    raise RuntimeError(f"{artifact.name} is not a plain-text SVG export")
                credits = (
                    f'<title id="title">{escape(sheet.title)}</title>'
                    f'<desc id="desc">{escape(sheet.description)}</desc>'
                )
                svg = svg.replace("<svg ", '<svg role="img" aria-labelledby="title desc" ', 1)
                start = svg.index(">", svg.index("<svg ")) + 1
                artifact.write_text(svg[:start] + credits + svg[start:], encoding="utf-8")


def _digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def build_diagrams(output_dir: Path) -> dict[str, str]:
    """Publish the complete set; return the SVG names and text as before."""
    exporter = find_drawio()
    output_dir.mkdir(parents=True, exist_ok=True)
    sheets = diagram_sheets(assets_for(output_dir))
    with TemporaryDirectory(dir=output_dir) as directory:
        staging = Path(directory)
        for name, sheet in sheets.items():
            (staging / f"{name}.drawio").write_bytes(sheet.xml())
        export_batch(exporter, staging, sheets)
        hashes = {name: {kind: _digest(staging / f"{name}.{kind}") for kind in ARTIFACTS} for name in sheets}
        (staging / MANIFEST).write_text(
            json.dumps({"drawio": DRAWIO_VERSION, "sha256": hashes}, indent=2) + "\n",
            encoding="utf-8",
        )
        for file in staging.iterdir():
            file.replace(output_dir / file.name)
    return {f"{name}.svg": (output_dir / f"{name}.svg").read_text(encoding="utf-8") for name in sheets}


def check_diagrams(output_dir: Path) -> list[str]:
    """Check editable source regeneration and compare both renders against recorded output hashes."""
    manifest_path = output_dir / MANIFEST
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return [MANIFEST]
    drift: set[str] = set()
    if not isinstance(manifest, dict) or manifest.get("drawio") != DRAWIO_VERSION:
        return [MANIFEST]
    hashes = manifest.get("sha256")
    if not isinstance(hashes, dict):
        return [MANIFEST]
    try:
        sheets = diagram_sheets(assets_for(output_dir))
    except FileNotFoundError as error:
        if error.filename is None:
            raise
        return [f"assets/{Path(error.filename).name}"]
    if hashes.keys() != sheets.keys():
        return [MANIFEST]
    for name, sheet in sheets.items():
        entry = hashes[name]
        if not isinstance(entry, dict) or entry.keys() != set(ARTIFACTS):
            return [MANIFEST]
        source = output_dir / f"{name}.drawio"
        expected = sheet.xml()
        if entry["drawio"] != sha256(expected).hexdigest():
            drift.add(MANIFEST)
        if not source.is_file() or source.read_bytes() != expected:
            drift.add(source.name)
        for kind in ("svg", "png"):
            artifact = output_dir / f"{name}.{kind}"
            if not artifact.is_file() or _digest(artifact) != entry[kind]:
                drift.add(artifact.name)
    return sorted(drift)
