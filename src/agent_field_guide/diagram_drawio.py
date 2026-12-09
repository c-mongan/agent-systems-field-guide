"""Native editable cells shared by the field guide's A5 diagrams."""

from __future__ import annotations

from base64 import b64encode
from pathlib import Path
from xml.etree import ElementTree as ET

WIDTH, HEIGHT = 794, 559
INK = "#172C42"
MUTED = "#475C70"
LINE = "#CBD7E0"
PAPER = "#F4F7FA"
WHITE = "#FFFFFF"
BLUE = "#205981"
TEAL = "#0B685C"
AMBER = "#8A520B"
RED = "#963D3D"
VIOLET = "#5D507C"
TINT = {
    BLUE: "#E5F0F8",
    TEAL: "#DDF3EE",
    AMBER: "#F7ECD7",
    RED: "#F7E7E6",
    VIOLET: "#EEEBF6",
}

Box = tuple[int, int, int, int]
Point = tuple[int, int]
Anchor = tuple[float, float]
LEFT: Anchor = (0, 0.5)
RIGHT: Anchor = (1, 0.5)
TOP: Anchor = (0.5, 0)
BOTTOM: Anchor = (0.5, 1)


class Sheet:
    def __init__(self, name: str, title: str, description: str, assets: Path) -> None:
        self.title = title
        self.description = description
        self.assets = assets
        self.file = ET.Element("mxfile", host="app.diagrams.net")
        page = ET.SubElement(self.file, "diagram", id=name, name=title)
        model = ET.SubElement(
            page,
            "mxGraphModel",
            page="1",
            pageScale="1",
            pageWidth=str(WIDTH),
            pageHeight=str(HEIGHT),
            background=WHITE,
            grid="0",
        )
        self.root = ET.SubElement(model, "root")
        ET.SubElement(self.root, "mxCell", id="0")
        ET.SubElement(self.root, "mxCell", {"id": "1", "parent": "0"})

    def _vertex(self, key: str, box: Box, style: str, value: str = "") -> None:
        cell = ET.SubElement(
            self.root,
            "mxCell",
            {"id": key, "value": value, "style": style, "vertex": "1", "parent": "1"},
        )
        ET.SubElement(
            cell,
            "mxGeometry",
            dict(zip(("x", "y", "width", "height", "as"), (*map(str, box), "geometry"), strict=True)),
        )

    def shape(
        self,
        key: str,
        box: Box,
        fill: str,
        stroke: str = "none",
        *,
        kind: str = "rect",
    ) -> None:
        shape = "rounded=1;arcSize=12;" if kind == "round" else f"shape={kind};"
        self._vertex(key, box, shape + f"fillColor={fill};strokeColor={stroke};strokeWidth=1.4;")

    def mark(self, key: str, box: Box, value: str, color: str, *, kind: str = "rect", size: int = 17) -> None:
        self._vertex(
            key,
            box,
            f"shape={kind};html=0;align=center;verticalAlign=middle;fontFamily=Helvetica;"
            f"fontSize={size};fontColor={color};fontStyle=1;fillColor={TINT[color]};"
            f"strokeColor={color};strokeWidth=1.4;",
            value,
        )

    def text(
        self,
        key: str,
        box: Box,
        value: str,
        *,
        size: int = 15,
        color: str = INK,
        bold: bool = False,
        align: str = "left",
    ) -> None:
        self._vertex(
            key,
            box,
            f"text;html=0;align={align};verticalAlign=middle;spacing=0;"
            f"fontFamily=Helvetica;fontSize={size};fontColor={color};fontStyle={int(bold)};"
            "strokeColor=none;fillColor=none;",
            value,
        )

    def icon(self, key: str, box: Box, asset: str) -> None:
        payload = b64encode((self.assets / f"{asset}.svg").read_bytes()).decode("ascii")
        self._vertex(
            key,
            box,
            f"shape=image;imageAspect=1;aspect=fixed;image=data:image/svg+xml,{payload};",
        )

    def edge(
        self,
        source: str,
        target: str,
        exit_: Anchor = RIGHT,
        entry: Anchor = LEFT,
        *points: Point,
        color: str = MUTED,
        dashed: bool = False,
    ) -> None:
        style = (
            f"noEdgeStyle=1;exitX={exit_[0]};exitY={exit_[1]};exitPerimeter=0;"
            f"entryX={entry[0]};entryY={entry[1]};entryPerimeter=0;"
            f"strokeWidth=2;strokeColor={color};endArrow=block;endFill=1;endSize=7;"
        )
        if dashed:
            style += "dashed=1;"
        cell = ET.SubElement(
            self.root,
            "mxCell",
            {
                "id": f"{source}-to-{target}",
                "edge": "1",
                "parent": "1",
                "source": source,
                "target": target,
                "style": style,
            },
        )
        geometry = ET.SubElement(cell, "mxGeometry", {"relative": "1", "as": "geometry"})
        if points:
            waypoints = ET.SubElement(geometry, "Array", {"as": "points"})
            for x, y in points:
                ET.SubElement(waypoints, "mxPoint", x=str(x), y=str(y))

    def header(self, section: str, subtitle: str) -> None:
        self.shape("header-accent", (28, 24, 4, 77), TEAL)
        self.text("section", (42, 21, 720, 18), section, size=13, color=TEAL, bold=True)
        self.text("title", (42, 40, 720, 36), self.title, size=29, bold=True)
        self.text("subtitle", (42, 79, 720, 22), subtitle, size=16, color=MUTED)

    def footer(self, value: str) -> None:
        self.shape("footer-rule", (28, 516, 738, 1), LINE)
        self.text("footer", (28, 523, 738, 24), value, size=14, color=MUTED)

    def card(
        self,
        key: str,
        box: Box,
        title: str,
        body: str,
        color: str,
        *,
        icon: str = "",
        body_size: int = 14,
    ) -> None:
        x, y, w, h = box
        self.shape(key, box, TINT[color], color, kind="round")
        offset = 14
        if icon:
            self.icon(f"{key}-icon", (x + 12, y + 10, 20, 20), icon)
            offset = 38
        self.text(f"{key}-name", (x + offset, y + 8, w - offset - 8, 22), title, size=15, bold=True)
        self.text(f"{key}-detail", (x + 14, y + 32, w - 24, h - 36), body, size=body_size, color=MUTED)

    def xml(self) -> bytes:
        ET.indent(self.file, space="  ")
        data: bytes = ET.tostring(self.file, encoding="utf-8", xml_declaration=True)
        return data + b"\n"
