#!/usr/bin/env python3
"""Render Hình 3.5 Use Case Diagram (3 actors, 30 TL-scope use cases from AdaptivePlacementTest.xml)."""

from __future__ import annotations

import html
import math
from pathlib import Path

OUT_DIR = Path(r"D:\TLCN\docs-repo\design\usecase")
OUT_HTML = OUT_DIR / "_usecase_render.html"
OUT_SVG = OUT_DIR / "AdaptivePlacementTest.svg"

# Colors matching original UML diagram style
COLORS = {
    "sv": ("#e6f4ea", "#1e7e34"),
    "gv": ("#e8f0fe", "#1a73e8"),
    "adm": ("#fef3e2", "#b45309"),
}

# Exact 30 TL-scope Use Cases (removed [KL]: UCADM02, UCADM03, UCADM07, UCGV06, UCGV10)
USECASES = [
    # Student column (x=300, 9 UCs; +125px vertical offset so UCSV08 never overlaps boundary header)
    {"id": "UCSV08", "col": "sv", "x": 300, "y": 260, "title": "Change password", "code": "UCSV08"},
    {"id": "UCSV01", "col": "sv", "x": 300, "y": 355, "title": "Log in to the system", "code": "UCSV01"},
    {"id": "UCSV09", "col": "sv", "x": 300, "y": 450, "title": "Reset forgotten password\nwith OTP", "code": "UCSV09"},
    {"id": "UCSV02", "col": "sv", "x": 300, "y": 545, "title": "Start a placement test\nsession", "code": "UCSV02"},
    {"id": "UCSV03", "col": "sv", "x": 300, "y": 635, "title": "Take the test (receive item\nand submit answer)", "code": "UCSV03"},
    {"id": "UCSV04", "col": "sv", "x": 300, "y": 730, "title": "View test results", "code": "UCSV04"},
    {"id": "UCSV05", "col": "sv", "x": 300, "y": 825, "title": "View AI explanation", "code": "UCSV05"},
    {"id": "UCSV06", "col": "sv", "x": 300, "y": 915, "title": "View test history", "code": "UCSV06"},
    {"id": "UCSV07", "col": "sv", "x": 300, "y": 1005, "title": "Resume an interrupted test\nsession", "code": "UCSV07"},

    # Teacher column (x=660, 8 UCs)
    {"id": "UCGV01", "col": "gv", "x": 660, "y": 275, "title": "Log In to the System", "code": "UCGV01"},
    {"id": "UCGV07", "col": "gv", "x": 660, "y": 370, "title": "View class report", "code": "UCGV07"},
    {"id": "UCGV08", "col": "gv", "x": 660, "y": 470, "title": "Export report as CSV", "code": "UCGV08"},
    {"id": "UCGV09", "col": "gv", "x": 660, "y": 570, "title": "View student language profile", "code": "UCGV09"},
    {"id": "UCGV15", "col": "gv", "x": 660, "y": 670, "title": "Confirm assigned items", "code": "UCGV15"},
    {"id": "UCGV14", "col": "gv", "x": 660, "y": 770, "title": "Review assigned items", "code": "UCGV14"},
    {"id": "UCGV04", "col": "gv", "x": 660, "y": 875, "title": "Edit assigned item", "code": "UCGV04"},
    {"id": "UCGV02", "col": "gv", "x": 660, "y": 980, "title": "Browse item bank", "code": "UCGV02"},

    # Admin column (x=1020, 13 UCs)
    {"id": "UCADM01", "col": "adm", "x": 1020, "y": 240, "title": "Log In to the System", "code": "UCADM01"},
    {"id": "UCADM04", "col": "adm", "x": 1020, "y": 307, "title": "View language profile\nsystem-wide", "code": "UCADM04"},
    {"id": "UCADM05", "col": "adm", "x": 1020, "y": 374, "title": "View system-wide report", "code": "UCADM05"},
    {"id": "UCADM06", "col": "adm", "x": 1020, "y": 441, "title": "View entire item bank\n(read-only)", "code": "UCADM06"},
    {"id": "UCADM08", "col": "adm", "x": 1020, "y": 508, "title": "Import student and teacher\naccounts", "code": "UCADM08"},
    {"id": "UCADM09", "col": "adm", "x": 1020, "y": 575, "title": "Create and manage student\nand teacher accounts", "code": "UCADM09"},
    {"id": "UCADM11", "col": "adm", "x": 1020, "y": 642, "title": "Generate item batch with AI", "code": "UCADM11"},
    {"id": "UCADM12", "col": "adm", "x": 1020, "y": 709, "title": "Import items from file via\nstaging grid", "code": "UCADM12"},
    {"id": "UCADM13", "col": "adm", "x": 1020, "y": 776, "title": "Assign and track item review", "code": "UCADM13"},
    {"id": "UCADM14", "col": "adm", "x": 1020, "y": 843, "title": "Run final check and import\nitems", "code": "UCADM14"},
    {"id": "UCADM17", "col": "adm", "x": 1020, "y": 915, "title": "Monitor exam round\nparticipation", "code": "UCADM17"},
    {"id": "UCADM15", "col": "adm", "x": 1020, "y": 997, "title": "Manage exam rounds", "code": "UCADM15"},
    {"id": "UCADM16", "col": "adm", "x": 1020, "y": 1079, "title": "Import student roster for\nexam round", "code": "UCADM16"},
]

RELATIONS = [
    ("UCSV08", "UCSV01", "<<extend>>"),
    ("UCSV09", "UCSV01", "<<extend>>"),
    ("UCSV05", "UCSV04", "<<extend>>"),
    ("UCGV08", "UCGV07", "<<extend>>"),
    ("UCGV14", "UCGV04", "<<include>>"),
    ("UCADM17", "UCADM15", "<<extend>>"),
    ("UCADM16", "UCADM15", "<<extend>>"),
]

# Actor trunks to direct UCs
SV_LINKS = ["UCSV01", "UCSV02", "UCSV03", "UCSV04", "UCSV06", "UCSV07"]
GV_LINKS = ["UCGV01", "UCGV07", "UCGV09", "UCGV15", "UCGV14", "UCGV02"]
ADM_LINKS = ["UCADM01", "UCADM04", "UCADM05", "UCADM06", "UCADM08", "UCADM09", "UCADM11", "UCADM12", "UCADM13", "UCADM14", "UCADM15"]


def actor_svg(cx: float, cy: float, label: str, color: str) -> str:
    return f"""
    <g stroke="{color}" stroke-width="2" fill="none">
      <circle cx="{cx}" cy="{cy - 22}" r="13" fill="#ffffff"/>
      <line x1="{cx}" y1="{cy - 9}" x2="{cx}" y2="{cy + 18}"/>
      <line x1="{cx - 18}" y1="{cy}" x2="{cx + 18}" y2="{cy}"/>
      <line x1="{cx}" y1="{cy + 18}" x2="{cx - 14}" y2="{cy + 40}"/>
      <line x1="{cx}" y1="{cy + 18}" x2="{cx + 14}" y2="{cy + 40}"/>
    </g>
    <text x="{cx}" y="{cy + 58}" text-anchor="middle" font-size="14" font-weight="700" fill="#1e293b">{html.escape(label)}</text>
    """


def build_svg() -> str:
    W, H = 1280, 1200
    uc_by_id = {u["id"]: u for u in USECASES}
    rx, ry = 125, 28
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="background:#f8fafc;font-family:\'Segoe UI\',Arial,sans-serif;">',
        "<defs>",
        '<marker id="openArrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 1 1 L 9 5 L 1 9" fill="none" stroke="#334155" stroke-width="1.6"/></marker>',
        "</defs>",
        # Title & legend
        '<text x="32" y="34" font-size="22" font-weight="700" fill="#0f172a">Use Case Diagram</text>',
        '<text x="32" y="56" font-size="13" fill="#475569">Adaptive Placement Test (CAT-Rasch): 3 actors and 30 TL-scope use cases (excluding 5 [KL] UCs, synced with SRS v3.0 &amp; XMI).</text>',
        '<g transform="translate(32, 74)">',
        '  <circle cx="8" cy="8" r="6" fill="#e6f4ea" stroke="#1e7e34" stroke-width="1.8"/><text x="20" y="12" font-size="12" fill="#334155">Student</text>',
        '  <circle cx="96" cy="8" r="6" fill="#e8f0fe" stroke="#1a73e8" stroke-width="1.8"/><text x="108" y="12" font-size="12" fill="#334155">Teacher</text>',
        '  <circle cx="186" cy="8" r="6" fill="#fef3e2" stroke="#b45309" stroke-width="1.8"/><text x="198" y="12" font-size="12" fill="#334155">Admin</text>',
        '  <line x1="265" y1="8" x2="298" y2="8" stroke="#334155" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#openArrow)"/>',
        '  <text x="306" y="12" font-size="12" fill="#334155">&lt;&lt;extend&gt;&gt; / &lt;&lt;include&gt;&gt;</text>',
        "</g>",
        # System boundary box
        '<rect x="145" y="195" width="1080" height="925" rx="8" fill="#ffffff" stroke="#64748b" stroke-width="1.6"/>',
        '<text x="164" y="218" font-size="15" font-weight="700" fill="#1e293b">Adaptive Placement Test (TL Scope)</text>',
    ]

    # Actors (below title/subtitle/legend band y=0..88)
    parts.append(actor_svg(68, 545, "Student", "#1e7e34"))
    parts.append(actor_svg(505, 124, "Teacher", "#1a73e8"))
    parts.append(actor_svg(855, 124, "Admin", "#b45309"))

    # Orthogonal trunk connections
    # Student trunk x=112
    sv_ys = [uc_by_id[k]["y"] for k in SV_LINKS]
    parts.append(f'<line x1="86" y1="545" x2="112" y2="545" stroke="#475569" stroke-width="1.4"/>')
    parts.append(f'<line x1="112" y1="{min(sv_ys)}" x2="112" y2="{max(sv_ys)}" stroke="#475569" stroke-width="1.4"/>')
    for k in SV_LINKS:
        u = uc_by_id[k]
        parts.append(f'<line x1="112" y1="{u["y"]}" x2="{u["x"] - rx}" y2="{u["y"]}" stroke="#475569" stroke-width="1.4"/>')

    # Teacher trunk x=505 down from y=185 (just below "Teacher" label at 124+58=182)
    gv_ys = [uc_by_id[k]["y"] for k in GV_LINKS]
    parts.append(f'<line x1="505" y1="186" x2="505" y2="{max(gv_ys)}" stroke="#475569" stroke-width="1.4"/>')
    for k in GV_LINKS:
        u = uc_by_id[k]
        parts.append(f'<line x1="505" y1="{u["y"]}" x2="{u["x"] - rx}" y2="{u["y"]}" stroke="#475569" stroke-width="1.4"/>')

    # Admin trunk x=855 down from y=186 to max(adm_ys)
    adm_ys = [uc_by_id[k]["y"] for k in ADM_LINKS]
    parts.append(f'<line x1="855" y1="186" x2="855" y2="{max(adm_ys)}" stroke="#475569" stroke-width="1.4"/>')
    for k in ADM_LINKS:
        u = uc_by_id[k]
        parts.append(f'<line x1="855" y1="{u["y"]}" x2="{u["x"] - rx}" y2="{u["y"]}" stroke="#475569" stroke-width="1.4"/>')

    # Include / Extend dashed vertical arrows between stacked UCs
    for src, dst, stereo in RELATIONS:
        u1, u2 = uc_by_id[src], uc_by_id[dst]
        x = u1["x"]
        if u1["y"] < u2["y"]:
            y1, y2 = u1["y"] + ry, u2["y"] - ry
        else:
            y1, y2 = u1["y"] - ry, u2["y"] + ry
        ym = (y1 + y2) / 2
        parts.append(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="#334155" stroke-width="1.4" stroke-dasharray="5 3" marker-end="url(#openArrow)"/>')
        parts.append(f'<rect x="{x - 38}" y="{ym - 8}" width="76" height="16" fill="#ffffff" opacity="0.9"/>')
        parts.append(f'<text x="{x}" y="{ym + 4}" text-anchor="middle" font-size="11" font-style="italic" fill="#334155">{html.escape(stereo)}</text>')

    # UseCase ovals
    for u in USECASES:
        fill, stroke = COLORS[u["col"]]
        x, y = u["x"], u["y"]
        parts.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
        title_lines = u["title"].split("\n")
        if len(title_lines) == 1:
            parts.append(f'<text x="{x}" y="{y - 3}" text-anchor="middle" font-size="11.5" font-weight="600" fill="#0f172a">{html.escape(title_lines[0])}</text>')
            parts.append(f'<text x="{x}" y="{y + 13}" text-anchor="middle" font-size="10.5" fill="#475569">{html.escape(u["code"])}</text>')
        else:
            parts.append(f'<text x="{x}" y="{y - 9}" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">{html.escape(title_lines[0])}</text>')
            parts.append(f'<text x="{x}" y="{y + 4}" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">{html.escape(title_lines[1])}</text>')
            parts.append(f'<text x="{x}" y="{y + 18}" text-anchor="middle" font-size="10.5" fill="#475569">{html.escape(u["code"])}</text>')

    # Footnote
    parts.append('<text x="32" y="1148" font-size="11.5" fill="#475569">30 use cases within Tiểu luận scope (omits 5 [KL] UCs: UCADM02, UCADM03, UCADM07, UCGV06, UCGV10). External services (Gemini, Groq, SMTP) are depicted in Context Diagram (Hình 4.1).</text>')
    parts.append('<text x="32" y="1168" font-size="11.5" fill="#475569">Dashed arrows point from extension/base to target (&lt;&lt;extend&gt;&gt; optional -&gt; base; &lt;&lt;include&gt;&gt; base -&gt; included). English identifiers match SRS v3.0 &amp; XMI model.</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    svg = build_svg()
    OUT_SVG.write_text(svg, encoding="utf-8")
    OUT_HTML.write_text(f"<!doctype html><html><body style='margin:0;background:#f8fafc;'>{svg}</body></html>", encoding="utf-8")
    print(f"Wrote {OUT_SVG} and {OUT_HTML}")


if __name__ == "__main__":
    main()
