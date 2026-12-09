"""The canonical editable layouts and captions for all ten guide diagrams."""

from __future__ import annotations

from collections.abc import Callable
from itertools import pairwise

from .diagram_drawio import (
    AMBER,
    BLUE,
    BOTTOM,
    LEFT,
    LINE,
    MUTED,
    PAPER,
    RED,
    RIGHT,
    TEAL,
    TINT,
    TOP,
    VIOLET,
    WHITE,
    Box,
    Sheet,
)


def band(s: Sheet, key: str, box: Box, title: str, color: str) -> None:
    x, y, w, _ = box
    s.shape(key, box, PAPER, LINE, kind="round")
    s.text(f"{key}-label", (x + 14, y + 8, w - 28, 21), title, size=13, color=color, bold=True)


def note(s: Sheet, key: str, box: Box, title: str, detail: str, color: str, icon: str) -> None:
    x, y, w, h = box
    s.shape(f"{key}-rule", (x, y, w, 3), color)
    s.icon(f"{key}-icon", (x, y + 14, 22, 22), icon)
    s.text(f"{key}-title", (x + 31, y + 13, w - 31, 24), title, size=17, bold=True)
    s.text(f"{key}-detail", (x, y + 41, w, h - 41), detail, size=14, color=MUTED)


def hero(s: Sheet) -> None:
    s.header(
        "01   /   ARCHITECTURE", "Start with one capable agent. Add a separate boundary only when it pays."
    )
    band(s, "desk", (28, 114, 738, 204), "THE AGENT'S WORKBENCH", BLUE)
    s.text("desk-question", (42, 146, 700, 32), "What does the agent need for this job?", size=23, bold=True)
    for i, (key, title, body, stamp, icon, color) in enumerate(
        (
            ("instructions", "Instructions", "Rules needed on\nmost tasks", "Always in scope", "lock", BLUE),
            ("skill", "Skill", "A method that still\nneeds judgment", "Load when relevant", "method", TEAL),
            ("reference", "Reference", "Facts needed only\nin some cases", "Open on demand", "book", VIOLET),
            (
                "script",
                "Script or tool",
                "Work code can do\nexactly and repeat",
                "Run on demand",
                "toolkit",
                AMBER,
            ),
        )
    ):
        x = 42 + i * 180
        s.card(key, (x, 185, 170, 84), title, body, color, icon=icon)
        s.text(f"{key}-stamp", (x + 7, 273, 156, 25), stamp, size=13, color=color, bold=True, align="center")
    s.text(
        "composition",
        (45, 298, 690, 18),
        "These parts can work together in one agent.",
        size=13,
        color=MUTED,
        align="center",
    )

    s.text("boundary-question", (42, 330, 700, 33), "What needs its own boundary?", size=23, bold=True)
    note(
        s,
        "mcp",
        (42, 375, 163, 107),
        "External access",
        "MCP exposes shared\nexternal tools or data.",
        BLUE,
        "service",
    )
    note(
        s,
        "workflow",
        (222, 375, 163, 107),
        "Required order",
        "A workflow owns gates,\nretries, and writes.",
        TEAL,
        "scope",
    )
    note(
        s,
        "subagent",
        (402, 375, 163, 107),
        "Separate work",
        "A subagent reasons in\nits own context and sends\nback a compact result.",
        VIOLET,
        "isolate",
    )
    note(
        s,
        "hook",
        (582, 375, 163, 107),
        "Known event",
        "A hook runs a defined\ncheck at a named event.",
        AMBER,
        "event",
    )
    s.text(
        "outside-explanation",
        (42, 483, 700, 22),
        "Each boundary adds a decision, a permission, or a failure mode to maintain.",
        size=14,
        color=MUTED,
    )
    s.footer("Guide heuristic  /  Measure the problem first. The tools are not stages everyone must adopt.")


def decision_tree(s: Sheet) -> None:
    s.header(
        "02   /   DECISION TREE", "Take the first Yes that explains the failure. Follow No down the trunk."
    )
    band(s, "special", (578, 119, 188, 379), "SPECIAL BOUNDARIES", VIOLET)
    s.text("special-intro", (592, 148, 158, 15), "Check these separately.", size=12, color=MUTED)
    for key, y, title, detail, color, icon in (
        ("global", 170, "Global rule?", "Put rules used on most\ntasks in instructions.", BLUE, "lock"),
        (
            "external",
            264,
            "External access?",
            "Use MCP when several\ncallers need the same\nexternal capability.",
            TEAL,
            "service",
        ),
        (
            "event",
            379,
            "Exact event rule?",
            "Use a hook to run an\nexact operation when\na known event fires.",
            VIOLET,
            "event",
        ),
    ):
        note(s, key, (590, y, 164, 86), title, detail, color, icon)

    rows = (
        (
            "exact",
            "Can code do it exactly?",
            "Parse, filter, or calculate",
            "Script or tool",
            "toolkit",
            AMBER,
        ),
        ("order", "Must the path be fixed?", "Order, approval, or side effects", "Workflow", "scope", BLUE),
        (
            "method",
            "Does judgment follow a method?",
            "A repeatable way to review or investigate",
            "Skill",
            "method",
            TEAL,
        ),
        (
            "knowledge",
            "Is detail needed only sometimes?",
            "Manuals, schemas, or rare examples",
            "Reference",
            "book",
            VIOLET,
        ),
        (
            "isolation",
            "Does reasoning need isolation?",
            "A large and independent task",
            "Subagent",
            "isolate",
            VIOLET,
        ),
    )
    for i, (key, question, example, answer, icon, color) in enumerate(rows):
        y = 120 + i * 72
        s.shape(key, (28, y, 329, 50), PAPER, LINE, kind="round")
        s.mark(f"{key}-number", (38, y + 12, 25, 25), str(i + 1), BLUE, kind="ellipse", size=13)
        s.text(f"{key}-question", (73, y + 4, 281, 22), question, size=17, bold=True)
        s.text(f"{key}-example", (73, y + 25, 281, 21), example, size=13, color=MUTED)
        s.shape(f"{key}-yes", (425, y + 3, 139, 44), TINT[color], color, kind="round")
        s.icon(f"{key}-icon", (433, y + 15, 19, 19), icon)
        s.text(f"{key}-answer", (458, y + 10, 103, 30), answer, size=14, bold=True)
        s.text(
            f"{key}-yes-label", (374, y + 4, 36, 17), "Yes", size=12, color=TEAL, bold=True, align="center"
        )
        s.edge(key, f"{key}-yes", color=TEAL)
        s.text(f"{key}-no-label", (201, y + 50, 34, 18), "No", size=12, color=MUTED)
        following = rows[i + 1][0] if i + 1 < len(rows) else "default"
        s.edge(key, following, BOTTOM, TOP if following != "default" else (164.5 / 536, 0))
    s.shape("default", (28, 480, 536, 24), TINT[TEAL], TEAL, kind="round")
    s.text(
        "default-label",
        (42, 480, 506, 22),
        "No measured need for another boundary? Keep one agent.",
        size=14,
        bold=True,
    )
    s.footer("Guide heuristic  /  When two tools seem to fit, test the smaller change on the same cases.")


def primitive_map(s: Sheet) -> None:
    s.header(
        "03   /   PRIMITIVE MAP", "Read across to see what each part owns and what it looks like in practice."
    )
    for key, x, title, width in (
        ("problem", 43, "THE NEED", 163),
        ("primitive", 218, "PRIMITIVE", 189),
        ("responsibility", 425, "WHAT IT OWNS", 320),
    ):
        s.text(f"{key}-head", (x, 114, width, 26), title, size=14, bold=True, color=TEAL)
    rows = (
        (
            "rules",
            "Rules for most tasks",
            "Instructions",
            "Global constraints, such as secret handling.",
            "lock",
            BLUE,
        ),
        ("knowledge", "Conditional facts", "Reference", "A schema, manual, or rare example.", "book", BLUE),
        ("judgment", "Repeatable judgment", "Skill", "The way a review is done and checked.", "method", BLUE),
        (
            "determinism",
            "Exact repeatable work",
            "Script or tool",
            "A testable transformation or operation.",
            "toolkit",
            TEAL,
        ),
        (
            "remote",
            "External capability",
            "MCP",
            "A reusable interface to external tools or data.",
            "service",
            TEAL,
        ),
        ("event", "Known event", "Hook", "A defined check triggered by that event.", "event", TEAL),
        (
            "control",
            "Required sequence",
            "Workflow",
            "Ordering, approval, retries, and writes.",
            "scope",
            AMBER,
        ),
        (
            "independence",
            "Separate reasoning",
            "Subagent",
            "One bounded job with its own context.",
            "isolate",
            VIOLET,
        ),
        (
            "durable",
            "Durable domain role",
            "Specialist agent",
            "A distinct job, tools, and access policy.",
            "worker",
            VIOLET,
        ),
    )
    for i, (key, need, primitive, owns, icon, color) in enumerate(rows):
        y = 143 + i * 40
        s.shape(key, (28, y, 738, 36), PAPER if i % 2 == 0 else WHITE, LINE)
        s.shape(f"{key}-band", (28, y, 4, 36), color)
        s.text(f"{key}-need", (43, y, 170, 36), need, size=14, color=MUTED)
        s.icon(f"{key}-icon", (217, y + 8, 20, 20), icon)
        s.text(f"{key}-name", (247, y, 159, 36), primitive, size=16, bold=True, color=color)
        s.text(f"{key}-owns", (425, y, 326, 36), owns, size=14)
    s.footer("Guide heuristic  /  Parts can compose. Avoid turning each entry in this map into a new agent.")


def decomposition_flow(s: Sheet) -> None:
    s.header(
        "04   /   DECOMPOSITION",
        "Use a trace to find the failure. Change one boundary and keep the test cases fixed.",
    )
    for key, x, title, color, icon in (
        ("diagnosis", 28, "01   TRACE SIGNAL", RED, "evidence"),
        ("intervention", 280, "02   CHANGE TO TEST", TEAL, "toolkit"),
        ("measurement", 532, "03   WHAT WOULD IMPROVE?", BLUE, "compare"),
    ):
        s.shape(f"{key}-back", (x, 115, 234, 34), TINT[color], LINE, kind="round")
        s.icon(f"{key}-icon", (x + 9, 123, 18, 18), icon)
        s.text(f"{key}-label", (x + 33, 116, 195, 32), title, size=13, bold=True, color=color)
    rows = (
        (
            "route",
            "Wrong skill fires",
            "Two skills claim the same task",
            "Clarify the skill boundary",
            "Name when to use and not use it",
            "Fewer false starts",
            "Count wrong or ambiguous routes",
        ),
        (
            "context",
            "Too much context",
            "Rare manuals load by default",
            "Open references on demand",
            "Keep base procedure in the skill",
            "Less irrelevant context",
            "Track load and preserve task quality",
        ),
        (
            "mechanics",
            "Exact work repeats",
            "Model keeps joining and sorting",
            "Use a script or tool",
            "Return a compact, tested result",
            "Less repeated exact work",
            "Compare calls, tokens, and latency",
        ),
        (
            "order",
            "A write slips through",
            "Prose must enforce an approval",
            "Use a workflow gate",
            "Make approval and retry explicit",
            "Fewer unsafe effects",
            "Count blocked and repeated writes",
        ),
        (
            "isolate",
            "Reasoning gets crowded",
            "Independent evidence fills context",
            "Try a bounded worker",
            "Give it a clear result contract",
            "Cleaner useful evidence",
            "Check quality and coordination cost",
        ),
    )
    for i, (key, *labels) in enumerate(rows):
        y = 157 + i * 64
        for j, (color, x) in enumerate(((RED, 28), (TEAL, 280), (BLUE, 532))):
            part = f"{key}-{j}"
            s.shape(part, (x, y, 234, 56), PAPER, LINE, kind="round")
            s.text(f"{part}-title", (x + 10, y + 5, 216, 23), labels[j * 2], size=16, color=color, bold=True)
            s.text(f"{part}-body", (x + 10, y + 29, 218, 20), labels[j * 2 + 1], size=13, color=MUTED)
        s.edge(f"{key}-0", f"{key}-1")
        s.edge(f"{key}-1", f"{key}-2")
    for key, x, title, detail, color in (
        ("inputs", 28, "FREEZE THE INPUT", "Keep case IDs and policy fixed.", RED),
        ("variable", 280, "CHANGE ONE VARIABLE", "Leave other boundaries alone.", TEAL),
        ("regression", 532, "CHECK FOR REGRESSIONS", "Look beyond the target metric.", BLUE),
    ):
        s.shape(f"{key}-rule", (x, 477, 234, 2), color)
        s.text(f"{key}-check-title", (x, 481, 234, 16), title, size=12, bold=True, color=color)
        s.text(f"{key}-check-detail", (x, 499, 234, 15), detail, size=13, color=MUTED)
    s.footer("Guide method  /  A change earns its place only if it solves the failure at an acceptable cost.")


def evaluation_loop(s: Sheet) -> None:
    s.header("05   /   CONTROL LOOP", "The goal is a fair comparison, not a bigger architecture.")
    band(s, "bench", (246, 116, 298, 319), "03   FROZEN COMPARISON", BLUE)
    s.card(
        "observe", (31, 135, 187, 81), "01  Observe", "Name one failure\nin a real trace.", BLUE, icon="trace"
    )
    s.text("observe-edge-label", (133, 221, 80, 22), "Pick one", size=12, color=MUTED, bold=True)
    s.card(
        "change",
        (31, 250, 187, 81),
        "02  Change",
        "Try the smallest\nsuitable boundary.",
        TEAL,
        icon="toolkit",
    )
    note(
        s,
        "example",
        (31, 350, 187, 83),
        "Worked example",
        "Wrong skill fires.\nEdit one description.",
        BLUE,
        "evidence",
    )
    s.card("baseline", (259, 149, 131, 66), "Baseline", "Current design", BLUE, icon="files")
    s.card("candidate", (400, 149, 131, 66), "Candidate", "One change", TEAL, icon="toolkit")
    s.shape("fixture", (259, 224, 272, 94), WHITE, LINE, kind="round")
    s.icon("fixture-icon", (271, 230, 20, 20), "lock")
    s.text("fixture-title", (300, 227, 221, 25), "Keep these fixed", size=15, bold=True)
    for key, box, label in (
        ("cases", (271, 254, 118, 24), "Case IDs"),
        ("model", (400, 254, 118, 24), "Model settings"),
        ("policy", (271, 283, 118, 24), "Tool permissions"),
        ("grader", (400, 283, 118, 24), "Grader and limits"),
    ):
        s.mark(key, box, label, BLUE, size=12)
    s.shape("signals", (259, 327, 272, 96), WHITE, LINE, kind="round")
    s.icon("signals-icon", (271, 334, 20, 20), "compare")
    s.text("signals-title", (300, 328, 221, 29), "Score both runs", size=15, bold=True)
    for i, (key, label, detail, color) in enumerate(
        (
            ("quality", "QUALITY", "Success and missed routes", TEAL),
            ("cost", "COST", "Time, tokens, tool calls", BLUE),
            ("risk", "RISK", "Unsafe writes and retries", RED),
        )
    ):
        y = 355 + 19 * i
        s.shape(f"score-{key}-rule", (270, y + 3, 2, 14), color)
        s.text(f"score-{key}-label", (278, y, 71, 19), label, size=11, color=color, bold=True)
        s.text(f"score-{key}-detail", (349, y, 173, 19), detail, size=13)
    s.card(
        "keep",
        (577, 142, 189, 81),
        "04A  Keep",
        "The target improves.\nWithin cost and risk caps.",
        TEAL,
        icon="check",
    )
    s.shape("threshold", (577, 236, 189, 56), PAPER, LINE, kind="round")
    s.text("threshold-title", (587, 240, 169, 20), "Apply the agreed rules", size=14, bold=True)
    s.text("threshold-detail", (587, 263, 169, 22), "Do not move the threshold.", size=13, color=MUTED)
    s.card(
        "revert",
        (577, 306, 189, 81),
        "04B  Revert",
        "No useful gain,\nor a new failure appears.",
        RED,
        icon="refresh",
    )
    s.icon("result-icon", (595, 400, 20, 20), "book")
    s.text("result-title", (623, 392, 136, 24), "Record the result", size=14, bold=True)
    s.text("result-detail", (623, 417, 136, 19), "Link scores and traces.", size=13, color=MUTED)
    s.text("result-owner", (623, 438, 138, 20), "Name the decision owner.", size=12, color=MUTED)
    s.edge("observe", "change", BOTTOM, TOP)
    s.edge("change", "bench", RIGHT, (0, 0.547))
    s.edge("bench", "keep", (1, 0.2085), LEFT, color=TEAL)
    s.edge("bench", "revert", (1, 0.7226), LEFT, color=RED)
    s.edge("revert", "observe", (0.043, 1), LEFT, (585, 477), (16, 477), (16, 176), color=RED, dashed=True)
    s.shape("verdict-example", (245, 443, 298, 23), TINT[TEAL], LINE, kind="round")
    s.text(
        "verdict-example-label",
        (252, 443, 284, 23),
        "Example: fewer false starts, no new misses",
        size=13,
        bold=True,
        align="center",
    )
    s.text(
        "feedback",
        (165, 483, 423, 23),
        "Record the loss. Add that case before the next test.",
        size=15,
        color=RED,
        bold=True,
        align="center",
    )
    s.footer("Guide method  /  Keep the exact cases and decision so the next comparison stays fair.")


def context_budget(s: Sheet) -> None:
    s.header(
        "06   /   CONTEXT BUDGET", "Give useful material space. Do not spend the window on unrelated files."
    )
    for key, y, title, explanation, icon in (
        (
            "eager",
            118,
            "Eager: load everything first",
            "The task competes with material it will not use.",
            "files",
        ),
        (
            "demand",
            251,
            "On demand: open only what helps",
            "The same task has room to reason and act.",
            "folder",
        ),
    ):
        s.icon(f"{key}-icon", (32, y + 2, 23, 23), icon)
        s.text(f"{key}-title", (65, y, 700, 27), title, size=19, bold=True)
        s.text(f"{key}-intro", (32, y + 29, 726, 21), explanation, size=14, color=MUTED)
        s.shape(f"{key}-capacity", (32, y + 58, 732, 54), PAPER, LINE)
        for at in (215, 398, 581):
            s.shape(f"{key}-tick-{at}", (at, y + 108, 1, 8), LINE)
    segments = (
        ("eager", 176, 126, "Catalogue", BLUE),
        ("eager", 176, 156, "Active skill", TEAL),
        ("eager", 176, 124, "Needed facts", VIOLET),
        ("eager", 176, 175, "Other skills", RED),
        ("eager", 176, 151, "Unused details", AMBER),
        ("demand", 309, 126, "Catalogue", BLUE),
        ("demand", 309, 156, "Active skill", TEAL),
        ("demand", 309, 124, "Needed facts", VIOLET),
    )
    cursor = 32
    last = ""
    for key, y, width, label, color in segments:
        if key != last:
            cursor = 32
        s.mark(f"{key}-{cursor}", (cursor, y, width, 54), label, color, size=14)
        cursor += width
        last = key
    s.text(
        "available",
        (445, 311, 311, 25),
        "Headroom",
        size=15,
        color=BLUE,
        bold=True,
        align="center",
    )
    s.text(
        "available-for",
        (445, 334, 311, 24),
        "For reasoning and tool results",
        size=14,
        color=MUTED,
        align="center",
    )
    s.shape("active-boundary", (437, 169, 2, 66), VIOLET)
    s.shape("demand-boundary", (437, 302, 2, 66), VIOLET)
    s.text(
        "eager-extra",
        (438, 232, 317, 18),
        "Extra material is in the window",
        size=12,
        color=RED,
        align="center",
    )
    s.text(
        "equal-capacity",
        (515, 119, 247, 25),
        "Same task and capacity",
        size=13,
        color=BLUE,
        bold=True,
        align="right",
    )
    s.text(
        "selective-example",
        (472, 251, 290, 25),
        "Example: leave an unrelated runbook closed",
        size=13,
        color=TEAL,
        bold=True,
        align="right",
    )
    s.text(
        "capacity-label",
        (32, 369, 405, 22),
        "SAME WINDOW  /  Illustrative, not measured",
        size=13,
        bold=True,
        color=BLUE,
    )
    s.text(
        "other-material",
        (438, 369, 326, 22),
        "Unused files remain available on disk.",
        size=13,
        color=VIOLET,
        bold=True,
        align="center",
    )
    note(
        s,
        "seen",
        (32, 401, 224, 99),
        "Record what loaded",
        "Count catalogue, skill,\nreferences, and tool results.",
        BLUE,
        "trace",
    )
    note(
        s,
        "used",
        (283, 401, 224, 99),
        "Check what helped",
        "Identify which parts changed\nthe final decision.",
        TEAL,
        "evidence",
    )
    note(
        s,
        "safe",
        (535, 401, 229, 99),
        "Keep useful evidence",
        "Do not cut facts needed for\nsuccess, safety, or audit.",
        VIOLET,
        "lock",
    )
    s.footer("Guide heuristic  /  Measure loaded and useful context separately. Less is not always better.")


def progressive_disclosure(s: Sheet) -> None:
    s.header(
        "07   /   PROGRESSIVE DISCLOSURE",
        "Open a layer only when the job needs it. The example is incident triage.",
    )
    rows = (
        (
            "catalogue",
            29,
            135,
            BLUE,
            "files",
            "01   DISCOVER",
            "Catalogue",
            "Name and description only",
            "The request matches a\nskill for incident triage.",
            "List with other skills",
            "ROUTING CLUE",
            "The task asks about an incident.",
        ),
        (
            "activated",
            273,
            168,
            TEAL,
            "method",
            "02   ACTIVATE",
            "SKILL.md",
            "Core procedure",
            "Gather a timeline, then\nlook for likely causes.",
            "Load only the match",
            "OUTPUT RULE",
            "Cite trace IDs and timestamps.",
        ),
        (
            "resources",
            517,
            201,
            VIOLET,
            "folder",
            "03   OPEN IF NEEDED",
            "Resources",
            "References and scripts",
            "If traces show database\nwaits, open the lock guide.",
            "Leave other items closed",
            "RUN A SCRIPT IF",
            "Separate timelines need merging.",
        ),
    )
    for key, x, y, color, icon, label, title, focus, example, rule, tag, extra in rows:
        s.shape(f"{key}-tab", (x, y - 21, 156, 33), TINT[color], color, kind="round")
        s.shape(key, (x, y + 8, 224, 207), TINT[color], color, kind="round")
        s.text(f"{key}-step", (x + 10, y - 19, 145, 22), label, size=12, color=color, bold=True)
        s.icon(f"{key}-icon", (x + 13, y + 21, 25, 25), icon)
        s.text(f"{key}-title", (x + 48, y + 18, 159, 31), title, size=20, bold=True)
        s.text(f"{key}-focus", (x + 13, y + 54, 200, 23), focus, size=15, color=color, bold=True)
        s.shape(f"{key}-paper", (x + 12, y + 84, 200, 52), WHITE, LINE, kind="round")
        s.text(f"{key}-example", (x + 21, y + 86, 181, 47), example, size=14)
        s.text(f"{key}-rule", (x + 13, y + 141, 197, 22), rule, size=13, bold=True)
        s.shape(f"{key}-divider", (x + 13, y + 168, 198, 1), color)
        s.text(f"{key}-tag", (x + 13, y + 174, 197, 14), tag, size=11, color=color, bold=True)
        s.text(f"{key}-extra", (x + 13, y + 189, 204, 20), extra, size=12)
    s.edge("catalogue", "activated", (1, 0.57), (0, 0.4106), color=TEAL)
    s.edge("activated", "resources", (1, 0.57), (0, 0.4106), color=TEAL)
    s.text("sample-label", (29, 361, 219, 17), "EXAMPLE REQUEST", size=12, color=BLUE, bold=True)
    s.text("sample-copy", (29, 381, 219, 22), "“Investigate why the API times out.”", size=13, color=MUTED)
    band(s, "trace-log", (29, 432, 712, 74), "TRACE WHAT ACTUALLY LOADED", BLUE)
    for key, x, title, detail, color, icon in (
        ("discovered", 41, "Discovery only", "Other skills' names and blurbs", BLUE, "files"),
        ("loaded", 277, "Read in full", "One skill and the lock guide", TEAL, "check"),
        ("skipped", 513, "Left closed", "Unrelated runbooks", VIOLET, "lock"),
    ):
        s.shape(f"{key}-ledger-cell", (x, 460, 217, 38), WHITE, LINE, kind="round")
        s.icon(f"{key}-ledger-icon", (x + 8, 468, 18, 18), icon)
        s.text(f"{key}-ledger-title", (x + 33, 462, 177, 17), title, size=12, color=color, bold=True)
        s.text(f"{key}-ledger-detail", (x + 33, 479, 177, 16), detail, size=12, color=MUTED)
    s.footer("Agent Skills specification  /  Keep resource load conditions clear and test what is loaded.")


def routing_proof(s: Sheet) -> None:
    s.header(
        "08   /   LAB 04",
        "The same deterministic router scored 24 frozen prompts before and after a description rewrite.",
    )
    bar_origin, unit, count = 153, 11, 24
    for key, y, metric, explanation, values, icon in (
        (
            "accuracy",
            116,
            "Accuracy · higher is better",
            "Prompts where the first choice was correct",
            (9, 23),
            "check",
        ),
        (
            "ambiguity",
            307,
            "Ambiguity · lower is better",
            "Prompts with a score margin of 0.5 or less",
            (17, 3),
            "compare",
        ),
    ):
        band(s, key, (28, y, 488, 177), metric.upper(), BLUE)
        s.icon(f"{key}-measure-icon", (471, y + 10, 24, 24), icon)
        s.text(f"{key}-meaning", (42, y + 33, 445, 22), explanation, size=13, color=MUTED)
        for i, (variant, color, number) in enumerate(
            zip(("Baseline", "Candidate"), (RED, TEAL), values, strict=True)
        ):
            by = y + 64 + i * 41
            s.text(f"{key}-{variant}-label", (42, by, 107, 25), variant, size=15, bold=True, color=color)
            s.shape(f"{key}-{variant}-track", (bar_origin, by, unit * count, 25), WHITE, LINE)
            s.shape(f"{key}-{variant}-bar", (bar_origin, by, unit * number, 25), color)
            s.text(f"{key}-{variant}-value", (430, by, 71, 25), f"{number / count:.1%}", size=16, bold=True)
        for tick in (0, 6, 12, 18, 24):
            x = bar_origin + tick * unit
            s.shape(f"{key}-tick-{tick}", (x, y + 132, 1, 8), LINE)
            s.text(
                f"{key}-scale-{tick}",
                (x - 17, y + 143, 34, 18),
                str(tick),
                size=13,
                color=MUTED,
                align="center",
            )

    band(s, "control", (531, 116, 235, 368), "WHAT THE LAB CHANGED", TEAL)
    note(
        s,
        "fixed",
        (545, 152, 207, 91),
        "Held fixed",
        "Six skill names and jobs.\nSame prompts and router.",
        BLUE,
        "lock",
    )
    note(
        s,
        "baseline",
        (545, 259, 207, 91),
        "Before",
        "Broad descriptions claimed\nthe same kinds of review.",
        RED,
        "files",
    )
    note(
        s,
        "candidate",
        (545, 366, 207, 103),
        "After",
        "Each names a clear intent,\nits evidence, and its output.",
        TEAL,
        "method",
    )
    s.footer("Deterministic structural lab  /  24 frozen prompts  /  Not a live model benchmark")


def delivery_lifecycle(s: Sheet) -> None:
    s.header("09   /   DELIVERY", "Use evidence to decide what to build, release, keep, and stop.")
    for key, y, h, label, color in (
        ("design-stage", 111, 105, "A   SELECT AND DESIGN", BLUE),
        ("prove-stage", 225, 120, "B   BUILD AND PROVE", TEAL),
        ("operate-stage", 354, 96, "", VIOLET),
    ):
        if label:
            band(s, key, (28, y, 738, h), label, color)
        else:
            s.shape(key, (28, y, 738, h), PAPER, LINE, kind="round")
    s.text(
        "operate-stage-label",
        (140, 354, 440, 28),
        "C   RELEASE AND OPERATE",
        size=13,
        bold=True,
        color=VIOLET,
    )
    rows = (
        (
            140,
            BLUE,
            (
                ("select", "01  Select", "Value, agent fit,\nand readiness", "compare"),
                ("discover", "02  Discover", "Map current work,\nexceptions, and access", "evidence"),
                ("design", "03  Design", "Choose tasks and\nplatform boundaries", "scope"),
                ("accept", "04  Agree tests", "Set pass thresholds\nand stop conditions", "reviewer"),
            ),
        ),
        (
            265,
            TEAL,
            (
                ("shadow", "08  Shadow", "Compare to real work.\nNever allow writes.", "lock"),
                ("decision", "07  Keep?", "Measured gains must\njustify the cost.", "compare"),
                ("eval", "06  Frozen eval", "Compare with baseline\non the same cases.", "eval"),
                ("prototype", "05  Prototype", "Start with the\nsimplest candidate.", "toolkit"),
            ),
        ),
        (
            380,
            VIOLET,
            (
                ("signoff", "09  Sign-off", "Named owners accept\nevidence and risk.", "reviewer"),
                ("rollout", "10  Roll out", "Limit traffic and scope.\nKeep human review.", "deploy"),
                ("operate", "11  Operate", "Watch outcomes,\ndrift, and incidents.", "trace"),
                ("rollback", "12  Roll back", "Stop writes. Restore\nthe known-safe path.", "refresh"),
            ),
        ),
    )
    for y, color, row in rows:
        for index, (key, title, body, icon) in enumerate(row):
            s.card(
                key,
                (39 + 182 * index, y, 169, 68),
                title,
                body,
                AMBER if key == "rollback" else color,
                icon=icon,
            )
    for sequence, outgoing, incoming in (
        (("select", "discover", "design", "accept"), RIGHT, LEFT),
        (("prototype", "eval", "decision", "shadow"), LEFT, RIGHT),
        (("signoff", "rollout", "operate"), RIGHT, LEFT),
    ):
        for source, target in pairwise(sequence):
            s.edge(source, target, outgoing, incoming)
    s.edge("accept", "prototype", (0.8, 1), (0.8, 0))
    s.edge("shadow", "signoff", BOTTOM, TOP)
    s.edge("decision", "prototype", TOP, (0.43, 0), (305, 252), (658, 252), color=RED, dashed=True)
    s.text("decision-keep", (200, 232, 126, 20), "Pass: use shadow", size=13, bold=True, color=TEAL)
    s.text(
        "decision-revise",
        (418, 228, 225, 20),
        "Revert and revise the candidate",
        size=13,
        bold=True,
        color=RED,
    )
    s.edge("operate", "rollback", color=RED, dashed=True)
    s.edge("rollout", "rollback", BOTTOM, (0.32, 1), (305, 467), (639, 467), color=RED, dashed=True)
    s.text("stop-condition", (382, 449, 220, 17), "Stop condition breached", size=13, bold=True, color=RED)
    s.edge("rollback", "signoff", (0.75, 1), BOTTOM, (712, 500), (123, 500), color=RED, dashed=True)
    s.text(
        "reentry",
        (253, 478, 365, 20),
        "Fix the cause and bring new evidence to sign-off",
        size=13,
        bold=True,
        color=RED,
    )
    s.footer("Field-guide workflow  /  Advance only after evidence passes. Red paths revise or recover.")


def support_authority(s: Sheet) -> None:
    s.header("10   /   WRITE AUTHORITY", "A model can propose a refund. Only checked code can send it.")
    band(s, "inputs-band", (28, 111, 738, 111), "01   INPUT AND VALIDATION", BLUE)
    band(s, "decision-band", (28, 231, 738, 128), "02   SAVED OUTCOME OR APPROVAL FOR A NEW WRITE", AMBER)
    band(s, "effect-band", (28, 366, 738, 99), "", TEAL)
    s.shape("explanation-rule", (382, 376, 209, 2), TEAL)
    s.text(
        "write-effect-label", (382, 381, 207, 14), "03   EFFECT AND OUTCOME", size=11, color=TEAL, bold=True
    )
    s.card(
        "evidence",
        (39, 139, 148, 73),
        "Input evidence",
        "Ticket is untrusted.\nVersioned snapshot.",
        BLUE,
        icon="evidence",
    )
    s.card(
        "proposal",
        (201, 139, 159, 73),
        "Model proposal",
        "Positive whole cents.\nNo write authority.",
        VIOLET,
        icon="model",
    )
    s.card(
        "validate",
        (375, 125, 218, 87),
        "Validate",
        "Key conflict; tenant, account.\nSnapshot and policy versions.\nCurrency, limit, evidence.",
        BLUE,
        icon="lock",
    )
    s.card("shadow", (608, 139, 147, 73), "Read-only shadow", "Valid proposal.\nNo provider call.", TEAL)
    s.card(
        "dispatch",
        (39, 267, 148, 79),
        "Call budget",
        "New calls allowed?\nIf not, stop.",
        AMBER,
        icon="toolkit",
    )
    s.card(
        "approval",
        (201, 267, 159, 79),
        "Approve exactly",
        "Trusted reviewer.\nMatch digest.\nNot expired.",
        AMBER,
        icon="reviewer",
        body_size=13,
    )
    s.card(
        "ledger",
        (375, 267, 218, 79),
        "Look up operation key",
        "Tenant + operation key.\nReplay returns saved state.",
        BLUE,
        icon="ledger",
    )
    s.card("completed", (608, 258, 147, 72), "Return result", "Save or return the\ncompleted receipt.", TEAL)
    s.card(
        "pending",
        (39, 379, 148, 73),
        "Save pending",
        "Save key and digest.\nCount before calling.",
        BLUE,
        icon="ledger",
    )
    s.card(
        "provider",
        (201, 379, 159, 73),
        "Provider refund",
        "Send the same key.\nRequire a valid receipt.",
        TEAL,
        icon="service",
    )
    s.card(
        "reconcile",
        (608, 375, 147, 77),
        "Reconcile",
        "Pending or unknown.\nStop; never resend.",
        RED,
    )
    s.edge("evidence", "proposal")
    s.edge("proposal", "validate", RIGHT, (0, 0.58))
    s.edge("validate", "shadow", (1, 0.58), LEFT, color=TEAL)
    s.text("shadow-label", (611, 115, 145, 22), "READ-ONLY MODE", size=11, color=TEAL, bold=True)
    s.edge("validate", "ledger", BOTTOM, TOP)
    s.text("mode", (490, 239, 100, 20), "Write mode", size=13, bold=True, color=MUTED)
    s.text("replay-label", (611, 234, 145, 20), "SAVED OUTCOME", size=11, color=TEAL, bold=True)
    s.edge("ledger", "approval", LEFT, RIGHT)
    s.text("new-key", (204, 347, 156, 12), "Approval only for a new key", size=11, color=AMBER, bold=True)
    s.edge("approval", "dispatch", LEFT, RIGHT)
    s.edge("dispatch", "pending", BOTTOM, TOP)
    s.edge("pending", "provider")
    s.edge("ledger", "completed", (1, 0.34), LEFT, color=TEAL)
    s.edge("ledger", "reconcile", (1, 0.83), (0, 0.26), (601, 333), (601, 395), color=RED)
    s.edge("provider", "reconcile", RIGHT, (0, 0.65), (577, 415), (577, 425), color=RED, dashed=True)
    s.text("unknown", (381, 395, 197, 18), "Unclear provider result", size=13, bold=True, color=RED)
    s.edge("provider", "completed", BOTTOM, RIGHT, (280, 474), (774, 474), (774, 294), color=TEAL)
    s.text("success", (414, 452, 148, 21), "Confirmed receipt", size=13, bold=True, color=TEAL)
    s.shape("deny-rail", (28, 482, 738, 24), TINT[RED], RED, kind="round")
    s.text(
        "deny",
        (39, 482, 716, 23),
        "Invalid, conflicting, denied, expired, or over budget → stop. No provider call.",
        size=14,
        bold=True,
        color=RED,
    )
    s.footer(
        "Offline demo  /  Simulated provider and in-memory ledger. Production needs durable state."
        " Not crash-safe."
    )


REGISTRY: dict[str, tuple[str, str, Callable[[Sheet], None]]] = {
    "hero": (
        "Choose the smallest part that works",
        "An agent workbench and the separate boundaries it can add when needed.",
        hero,
    ),
    "decision-tree": (
        "Which part does the job need?",
        "Follow yes and no branches that select the smallest suitable architecture primitive.",
        decision_tree,
    ),
    "primitive-map": (
        "Each primitive owns a job",
        "A responsibility map for nine portable agent architecture primitives.",
        primitive_map,
    ),
    "decomposition-flow": (
        "Change the boundary, not the file count",
        "Five measured failures, the boundaries to try, and their paired checks.",
        decomposition_flow,
    ),
    "evaluation-loop": (
        "Does the change earn its cost?",
        "A fair baseline comparison leads to a keep or revert decision and a feedback loop.",
        evaluation_loop,
    ),
    "context-budget": (
        "Load useful context, not everything",
        "Illustrative used and available context for eager and on-demand loading.",
        context_budget,
    ),
    "progressive-disclosure": (
        "Open the next layer only when needed",
        "Three files show what is discovered, loaded, and opened on demand during incident triage.",
        progressive_disclosure,
    ),
    "routing-proof": (
        "Same six skills. Clearer boundaries.",
        "The deterministic 24-case lab has higher accuracy and lower ambiguity after a description rewrite.",
        routing_proof,
    ),
    "delivery-lifecycle": (
        "Take an agent idea through evidence gates",
        "An agent delivery workflow from selection to ownership, with rework and rollback paths.",
        delivery_lifecycle,
    ),
    "support-authority": (
        "A proposal is not permission",
        "The support refund dispatcher separates input validation, shadow, replay, approval, and new writes.",
        support_authority,
    ),
}
