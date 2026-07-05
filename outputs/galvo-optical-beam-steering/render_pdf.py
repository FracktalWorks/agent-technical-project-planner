"""
Render project_plan_stakeholder.md → project_plan_stakeholder.pdf
using reportlab (already installed in .venv).
"""

import os
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER

# ── paths ────────────────────────────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_MD   = os.path.join(SCRIPT_DIR, "project_plan_stakeholder.md")
OUTPUT_PDF = os.path.join(SCRIPT_DIR, "project_plan_stakeholder.pdf")

# ── colour palette ────────────────────────────────────────────────────────────
BRAND_DARK   = colors.HexColor("#1a1a2e")   # deep navy
BRAND_MID    = colors.HexColor("#16213e")
BRAND_ACCENT = colors.HexColor("#0f3460")   # medium blue
BRAND_LIGHT  = colors.HexColor("#e94560")   # red accent
TABLE_HDR    = colors.HexColor("#0f3460")
TABLE_ROW1   = colors.HexColor("#f4f6fb")
TABLE_ROW2   = colors.white
RULE_COLOR   = colors.HexColor("#0f3460")

# ── styles ────────────────────────────────────────────────────────────────────
base = getSampleStyleSheet()

def S(name, parent="Normal", **kw):
    s = ParagraphStyle(name, parent=base[parent], **kw)
    return s

styles = {
    "title":    S("title",    "Title",
                  fontSize=22, textColor=BRAND_DARK, spaceAfter=4,
                  fontName="Helvetica-Bold"),
    "subtitle": S("subtitle", "Normal",
                  fontSize=10, textColor=colors.grey, spaceAfter=12,
                  fontName="Helvetica"),
    "h1":       S("h1",       "Heading1",
                  fontSize=14, textColor=BRAND_ACCENT, spaceBefore=14,
                  spaceAfter=4, fontName="Helvetica-Bold"),
    "h2":       S("h2",       "Heading2",
                  fontSize=11, textColor=BRAND_ACCENT, spaceBefore=10,
                  spaceAfter=3, fontName="Helvetica-Bold"),
    "h3":       S("h3",       "Heading3",
                  fontSize=10, textColor=BRAND_DARK, spaceBefore=8,
                  spaceAfter=2, fontName="Helvetica-BoldOblique"),
    "body":     S("body",     "Normal",
                  fontSize=9.5, leading=14, spaceAfter=4,
                  fontName="Helvetica"),
    "bullet":   S("bullet",   "Normal",
                  fontSize=9.5, leading=13, leftIndent=14, spaceAfter=2,
                  fontName="Helvetica", bulletIndent=6),
    "code":     S("code",     "Normal",
                  fontSize=8.5, leading=12, leftIndent=12,
                  fontName="Courier", textColor=colors.HexColor("#333333"),
                  backColor=colors.HexColor("#f0f0f0"), spaceAfter=6),
    "meta":     S("meta",     "Normal",
                  fontSize=9, textColor=colors.grey, spaceAfter=2,
                  fontName="Helvetica"),
    "note":     S("note",     "Normal",
                  fontSize=8.5, textColor=colors.grey, fontName="Helvetica-Oblique",
                  spaceBefore=10),
}

# ── table styling helpers ─────────────────────────────────────────────────────
def make_table(rows, col_widths=None):
    """Build a styled ReportLab Table from a list of row lists."""
    # header row bold
    header = [Paragraph(f"<b>{c}</b>", S("th", "Normal",
                         fontSize=9, fontName="Helvetica-Bold",
                         textColor=colors.white)) for c in rows[0]]
    body_rows = []
    for row in rows[1:]:
        body_rows.append([
            Paragraph(str(cell), S("td", "Normal",
                       fontSize=9, fontName="Helvetica", leading=13))
            for cell in row
        ])

    data = [header] + body_rows
    t = Table(data, colWidths=col_widths, repeatRows=1)
    row_colors = []
    for i in range(1, len(data)):
        bg = TABLE_ROW1 if i % 2 == 1 else TABLE_ROW2
        row_colors.append(("BACKGROUND", (0, i), (-1, i), bg))

    t.setStyle(TableStyle([
        ("BACKGROUND",  (0, 0), (-1, 0), TABLE_HDR),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [TABLE_ROW1, TABLE_ROW2]),
        ("GRID",        (0, 0), (-1, -1), 0.4, colors.HexColor("#cccccc")),
        ("LINEBELOW",   (0, 0), (-1, 0), 1.2, BRAND_LIGHT),
        ("VALIGN",      (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING",  (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING",(0,0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING",(0, 0), (-1, -1), 6),
    ] + row_colors))
    return t

# ── markdown parser ───────────────────────────────────────────────────────────
def clean_inline(text):
    """Convert **bold**, *italic*, `code` to reportlab XML."""
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*(.+?)\*",     r"<i>\1</i>", text)
    text = re.sub(r"`(.+?)`",       r"<font name='Courier'>\1</font>", text)
    return text

def parse_md(path):
    """Parse the markdown file into a list of ReportLab flowables."""
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()

    flowables = []
    i = 0

    def add_rule():
        flowables.append(Spacer(1, 4))
        flowables.append(HRFlowable(width="100%", thickness=0.5,
                                     color=RULE_COLOR, spaceAfter=4))

    while i < len(lines):
        line = lines[i].rstrip("\n")

        # ── headings ─────────────────────────────────────────────────────────
        if line.startswith("### "):
            flowables.append(Paragraph(clean_inline(line[4:]), styles["h3"]))
            i += 1; continue
        if line.startswith("## "):
            add_rule()
            flowables.append(Paragraph(clean_inline(line[3:]), styles["h2"]))
            i += 1; continue
        if line.startswith("# "):
            flowables.append(Paragraph(clean_inline(line[2:]), styles["title"]))
            i += 1; continue

        # ── horizontal rule ───────────────────────────────────────────────────
        if re.match(r"^-{3,}$", line):
            add_rule()
            i += 1; continue

        # ── meta lines (bold key: value) ──────────────────────────────────────
        if re.match(r"^\*\*[^*]+\*\*:?\s+", line):
            flowables.append(Paragraph(clean_inline(line), styles["meta"]))
            i += 1; continue

        # ── fenced code block ─────────────────────────────────────────────────
        if line.startswith("```"):
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].startswith("```"):
                code_lines.append(lines[i].rstrip("\n"))
                i += 1
            i += 1  # skip closing ```
            flowables.append(Paragraph(
                "<br/>".join(line.replace(" ", "&nbsp;").replace("<", "&lt;")
                             for line in code_lines),
                styles["code"]
            ))
            continue

        # ── table ─────────────────────────────────────────────────────────────
        if line.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].rstrip("\n"))
                i += 1
            # filter separator rows
            rows = []
            for tl in table_lines:
                cells = [c.strip() for c in tl.strip("|").split("|")]
                if any(re.match(r"^[-:]+$", c) for c in cells):
                    continue
                rows.append(cells)
            if len(rows) >= 2:
                # auto col widths
                n_cols = len(rows[0])
                page_w = A4[0] - 4 * cm
                col_w = [page_w / n_cols] * n_cols
                flowables.append(Spacer(1, 4))
                flowables.append(make_table(rows, col_w))
                flowables.append(Spacer(1, 4))
            continue

        # ── bullet ────────────────────────────────────────────────────────────
        m = re.match(r"^(\s*)-\s+(.*)", line)
        if m:
            indent = len(m.group(1))
            flowables.append(Paragraph(
                "• " + clean_inline(m.group(2)),
                S(f"bul{indent}", "Normal",
                  fontSize=9.5, leading=13,
                  leftIndent=14 + indent * 8,
                  spaceAfter=2, fontName="Helvetica")
            ))
            i += 1; continue

        # ── blank line ────────────────────────────────────────────────────────
        if not line.strip():
            flowables.append(Spacer(1, 5))
            i += 1; continue

        # ── normal paragraph ──────────────────────────────────────────────────
        flowables.append(Paragraph(clean_inline(line), styles["body"]))
        i += 1

    return flowables

# ── build PDF ─────────────────────────────────────────────────────────────────
def build_pdf():
    doc = SimpleDocTemplate(
        OUTPUT_PDF,
        pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=2*cm,  bottomMargin=2*cm,
        title="Galvo Optical Beam Steering — Stakeholder Project Plan",
        author="Agent Technical Project Planner",
        subject="Dynamic Beam Steering Optical Communication Demonstrator",
    )

    story = parse_md(INPUT_MD)
    doc.build(story)
    print(f"PDF written to: {OUTPUT_PDF}")

if __name__ == "__main__":
    build_pdf()
