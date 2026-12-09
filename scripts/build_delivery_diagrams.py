"""Build editable A5 diagrams; optionally export PNGs with draw.io Desktop."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from itertools import pairwise
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

OUTPUT = Path(__file__).resolve().parents[1] / "diagrams"
INK, MUTED, PAPER = "#172033", "#5D6B82", "#F7F9FC"
BLUE, TEAL, AMBER, VIOLET = "#3B82F6", "#0F9D8A", "#D97706", "#7C3AED"
FILLS = {BLUE: "#EFF6FF", TEAL: "#ECF9F6", AMBER: "#FFF5E7", VIOLET: "#F5F0FF"}
SIDES = {"t": (0.5, 0), "b": (0.5, 1), "l": (0, 0.5), "r": (1, 0.5)}


class Sheet:
    def __init__(self, name: str, title: str, subtitle: str) -> None:
        self.file = ET.Element("mxfile")
        page = ET.SubElement(self.file, "diagram", id=name, name=title)
        model = ET.SubElement(
            page, "mxGraphModel", page="1", pageWidth="794", pageHeight="559", background=PAPER
        )
        self.root = ET.SubElement(model, "root")
        ET.SubElement(self.root, "mxCell", id="0")
        ET.SubElement(self.root, "mxCell", id="1", parent="0")
        self.text("title", 24, 14, 746, 42, title, 31, bold=True)
        self.text("subtitle", 24, 59, 746, 24, subtitle, 14)

    def vertex(self, key: str, x: int, y: int, w: int, h: int, value: str, style: str) -> None:
        cell = ET.SubElement(self.root, "mxCell", id=key, value=value, style=style, vertex="1", parent="1")
        ET.SubElement(
            cell,
            "mxGeometry",
            x=str(x),
            y=str(y),
            width=str(w),
            height=str(h),
            attrib={"as": "geometry"},
        )

    def text(
        self,
        key: str,
        x: int,
        y: int,
        w: int,
        h: int,
        value: str,
        size: int = 12,
        *,
        bold: bool = False,
    ) -> None:
        self.vertex(
            key,
            x,
            y,
            w,
            h,
            value,
            f"text;strokeColor=none;fillColor=none;align=left;verticalAlign=middle;spacing=0;"
            f"fontFamily=Helvetica;fontSize={size};fontColor={INK if bold else MUTED};fontStyle={int(bold)};",
        )

    def lane(self, key: str, y: int, h: int, label: str, color: str) -> None:
        self.vertex(
            key,
            12,
            y,
            770,
            h,
            "",
            f"rounded=1;arcSize=8;fillColor={FILLS[color]};strokeColor=none;pointerEvents=0;",
        )
        if label:
            self.text(f"{key}-label", 24, y + 5, 746, 16, label, bold=True)

    def card(
        self,
        key: str,
        x: int,
        y: int,
        title: str,
        body: str,
        color: str,
        *,
        h: int = 72,
        gate: bool = False,
    ) -> None:
        value = f'<b style="font-size:15px">{title}</b><br><span style="color:{INK}">{body}</span>'
        self.vertex(
            key,
            x,
            y,
            164,
            h,
            value,
            f"rounded=1;arcSize=10;whiteSpace=wrap;html=1;align=left;verticalAlign=middle;"
            f"spacing=0;spacingLeft=11;spacingRight=8;fontFamily=Helvetica;fontSize=13;fontColor={INK};"
            f"fillColor=#FFFFFF;strokeColor={color};strokeWidth={2 if gate else 1};",
        )

    def edge(
        self,
        source: str,
        target: str,
        start: str | tuple[float, float],
        end: str | tuple[float, float],
        *points: tuple[int, int],
        loop: bool = False,
    ) -> None:
        sx, sy = SIDES[start] if isinstance(start, str) else start
        tx, ty = SIDES[end] if isinstance(end, str) else end
        style = (
            f"endArrow=block;endFill=1;endSize=7;strokeWidth=1.6;"
            f"strokeColor={AMBER if loop else MUTED};dashed={int(loop)};"
            f"exitX={sx};exitY={sy};exitPerimeter=0;entryX={tx};entryY={ty};entryPerimeter=0;"
        )
        cell = ET.SubElement(
            self.root,
            "mxCell",
            id=f"{source}-to-{target}",
            edge="1",
            parent="1",
            source=source,
            target=target,
            style=style,
        )
        geometry = ET.SubElement(cell, "mxGeometry", relative="1", attrib={"as": "geometry"})
        if points:
            waypoints = ET.SubElement(geometry, "Array", attrib={"as": "points"})
            for x, y in points:
                ET.SubElement(waypoints, "mxPoint", x=str(x), y=str(y))

    def to_bytes(self) -> bytes:
        ET.indent(self.file, space="  ")
        return ET.tostring(self.file, encoding="utf-8", xml_declaration=True) + b"\n"


def lifecycle() -> bytes:
    sheet = Sheet(
        "delivery-lifecycle",
        "Agent delivery lifecycle",
        "A reference workflow for deciding what to build, what to release, and when to stop.",
    )
    sheet.lane("design-lane", 95, 116, "A   SELECT AND DESIGN", BLUE)
    sheet.lane("prove-lane", 221, 144, "B   BUILD AND PROVE", TEAL)
    sheet.lane("operate-lane", 375, 150, "", VIOLET)
    sheet.text("operate-header", 122, 380, 235, 16, "C   RELEASE AND OPERATE", bold=True)
    for key, x, title, body, gate in [
        ("select", 24, "01  Select", "Value, agent fit, and<br>readiness to build", True),
        ("discover", 218, "02  Discover", "Map current work,<br>exceptions, and access", False),
        ("design", 412, "03  Design", "Task architecture and<br>platform boundaries", False),
        ("accept", 606, "04  Acceptance", "Agree pass thresholds<br>and stop conditions", True),
    ]:
        sheet.card(key, x, 126, title, body, BLUE, gate=gate)
    for key, x, title, body, gate in [
        ("prototype", 606, "05  Prototype", "Start with the simplest<br>candidate that could work", False),
        ("eval", 412, "06  Frozen eval", "Compare against baseline<br>on fixed cases and policy", True),
        ("decision", 218, "07  Keep or revert", "Keep only measured gains<br>that justify their cost", True),
        ("shadow", 24, "08  Read-only shadow", "Compare to real work;<br>no external writes", False),
    ]:
        sheet.card(key, x, 280, title, body, TEAL, gate=gate)
    for key, x, title, body, color, gate in [
        ("signoff", 24, "09  Sign-off", "Named owners review<br>evidence and risk", VIOLET, True),
        (
            "rollout",
            218,
            "10  Bounded rollout",
            "Limit traffic and scope;<br>retain human review",
            VIOLET,
            False,
        ),
        ("operate", 412, "11  Operate", "Owner monitors outcomes,<br>drift, and incidents", VIOLET, False),
        (
            "rollback",
            606,
            "12  Pause or roll back",
            "Stop writes and restore<br>the known-safe path",
            AMBER,
            True,
        ),
    ]:
        sheet.card(key, x, 407, title, body, color, gate=gate)

    path = ("select", "discover", "design", "accept")
    for source, target in pairwise(path):
        sheet.edge(source, target, "r", "l")
    sheet.edge("accept", "prototype", (0.9, 1), (0.9, 0))
    path = ("prototype", "eval", "decision", "shadow")
    for source, target in pairwise(path):
        sheet.edge(source, target, "l", "r")
    sheet.edge("decision", "prototype", "t", (0.73, 0), (300, 260), (726, 260), loop=True)
    sheet.edge("shadow", "signoff", "b", "t")
    sheet.edge("signoff", "rollout", "r", "l")
    sheet.edge("rollout", "operate", "r", "l")
    sheet.edge("operate", "rollback", "r", "l", loop=True)
    sheet.edge("rollout", "rollback", (0.8, 1), (0.8, 1), (349, 494), (737, 494), loop=True)
    sheet.edge("rollback", "signoff", (0.93, 1), "b", (759, 515), (106, 515), loop=True)
    sheet.text("revert-label", 442, 239, 190, 19, "Revert; revise the candidate")
    sheet.text("rollback-label", 448, 478, 155, 15, "Stop condition breached")
    sheet.text("reentry-label", 182, 498, 300, 15, "Owner fixes cause; new evidence before re-entry")
    sheet.text("legend", 24, 533, 746, 17, "Solid: advance if gate passes  |  Dashed: rework or recovery")
    return sheet.to_bytes()


def authority() -> bytes:
    sheet = Sheet(
        "support-authority",
        "Support refunds: who can act?",
        "One model proposes. Deterministic controls decide whether a provider call is allowed.",
    )
    sheet.lane("inputs-lane", 88, 136, "A   EVIDENCE, PROPOSAL, AND AUTHORIZATION", BLUE)
    sheet.lane("dispatch-lane", 288, 97, "", TEAL)
    sheet.lane("result-lane", 414, 105, "C   PROVIDER OUTCOMES", VIOLET)
    sheet.text("dispatch-header", 350, 263, 185, 16, "B   CONTROLLED EXECUTION", bold=True)
    sheet.card("ticket", 24, 110, "Ticket evidence", "Untrusted input", BLUE, h=48)
    sheet.card("snapshot", 24, 169, "Account snapshot", "Versioned facts", BLUE, h=48)
    sheet.card(
        "proposal", 218, 134, "Refund proposal", "One model; output is<br>untrusted, not authority", VIOLET
    )
    sheet.card(
        "validate",
        412,
        126,
        "Validate",
        "Tenant, account,<br>snapshot version;<br>positive integer amount<br>≤ policy maximum",
        BLUE,
        h=88,
        gate=True,
    )
    sheet.card(
        "approval",
        606,
        134,
        "Approve exactly",
        "Authenticated approval;<br>proposal digest + expiry",
        AMBER,
        gate=True,
    )
    sheet.card("shadow", 24, 302, "Read-only shadow", "Log what would happen;<br>never call refund API", TEAL)
    sheet.card("reject", 218, 302, "Stop", "Invalid, denied, or expired:<br>no write dispatch", AMBER)
    sheet.card(
        "dispatch", 412, 302, "Write dispatcher", "Budget exhausted?<br>Block new tool calls", TEAL, gate=True
    )
    sheet.card(
        "ledger",
        606,
        302,
        "Idempotency ledger",
        "Durable in production<br>Pending / completed<br>or unknown<br>Key rejects new payload",
        TEAL,
        h=88,
        gate=True,
    )
    sheet.card(
        "reconcile",
        218,
        430,
        "Reconcile and stop",
        "Record or retain<br>unknown; never resend<br>on unknown",
        AMBER,
        h=80,
    )
    sheet.card(
        "completed",
        412,
        438,
        "Return result",
        "Save completed outcome;<br>reuse on identical replay",
        VIOLET,
    )
    sheet.card("provider", 606, 438, "Provider refund", "Send the same key<br>as the ledger record", VIOLET)

    sheet.edge("ticket", "proposal", "r", (0, 0.25), (204, 134), (204, 152))
    sheet.edge("snapshot", "proposal", "r", (0, 0.75), (204, 193), (204, 188))
    sheet.edge("proposal", "validate", "r", "l")
    sheet.edge("validate", "approval", "r", "l")
    sheet.edge("validate", "shadow", (0.15, 1), "t", (437, 233), (106, 233))
    sheet.edge("validate", "reject", (0.48, 1), (0.32, 0), (491, 249), (270, 249), loop=True)
    sheet.edge("approval", "reject", (0.18, 1), (0.65, 0), (636, 263), (325, 263), loop=True)
    sheet.edge("approval", "dispatch", (0.78, 1), "t", (734, 280), (494, 280))
    sheet.edge("dispatch", "ledger", "r", (0, 0.41))
    sheet.edge("ledger", "reconcile", (0.10, 1), "t", (622, 400), (300, 400), loop=True)
    sheet.edge("ledger", "completed", (0.32, 1), "t", (658, 417), (494, 417))
    sheet.edge("ledger", "provider", "b", "t")
    sheet.edge("provider", "completed", "l", "r")
    sheet.edge("provider", "reconcile", "b", "b", (688, 526), (300, 526), loop=True)
    sheet.text("shadow-label", 159, 216, 180, 16, "Valid · read-only")
    sheet.text("invalid", 342, 233, 120, 16, "Invalid")
    sheet.text("denied", 390, 247, 200, 16, "Denied or expired")
    sheet.text("write-label", 559, 262, 160, 16, "Approved • write enabled")
    sheet.text("existing", 352, 383, 220, 16, "Existing pending or unknown")
    sheet.text("replay", 523, 400, 126, 16, "Completed replay")
    sheet.text("fresh", 697, 394, 83, 33, "New pending")
    sheet.text("uncertain", 474, 509, 130, 16, "Uncertain outcome")
    sheet.text(
        "demo", 24, 536, 746, 17, "Offline demo: in-memory ledger and simulated provider. Not crash-safe."
    )
    return sheet.to_bytes()


def render(exporter: str, source: Path) -> None:
    png = source.with_suffix(".png")
    with TemporaryDirectory(dir=source.parent) as directory:
        rendered = Path(directory) / png.name
        result = subprocess.run(
            [
                exporter,
                "--disable-update",
                "--export",
                "--format",
                "png",
                "--size",
                "page",
                "--theme",
                "light",
                "--scale",
                "2",
                "--output",
                str(rendered),
                str(source),
            ],
            capture_output=True,
            text=True,
            check=False,
            timeout=60,
        )
        if result.returncode or not rendered.is_file() or rendered.stat().st_size == 0:
            raise RuntimeError(f"draw.io did not export {png.name}:\n{result.stdout}{result.stderr}")
        rendered.replace(png)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="verify committed draw.io XML bytes")
    mode.add_argument("--render", action="store_true", help="also export PNGs with drawio on PATH")
    args = parser.parse_args()
    exporter = shutil.which("drawio") if args.render else None
    if args.render and exporter is None:
        parser.exit(1, "Cannot render: drawio is not on PATH.\n")

    sources = {"delivery-lifecycle": lifecycle(), "support-authority": authority()}
    stale = []
    for name, content in sources.items():
        source = OUTPUT / f"{name}.drawio"
        if args.check:
            if not source.is_file() or source.read_bytes() != content:
                stale.append(str(source))
        else:
            source.write_bytes(content)
            if exporter:
                try:
                    render(exporter, source)
                except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
                    parser.exit(1, f"{error}\n")
    if stale:
        parser.exit(1, "Stale draw.io source:\n" + "\n".join(stale) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
