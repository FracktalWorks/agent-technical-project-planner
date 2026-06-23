"""
Render project_plan_stakeholder.md -> project_plan_stakeholder.docx
Requires: python-docx (already installed in .venv)
Run:  .venv/Scripts/python.exe outputs/galvo-optical-beam-steering/render_docx.py
"""
import os, re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import nsdecls
from docx.oxml import parse_xml

# ── paths ─────────────────────────────────────────────────────────────────────
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_MD   = os.path.join(SCRIPT_DIR, "project_plan_stakeholder.md")
OUTPUT     = os.path.join(SCRIPT_DIR, "project_plan_stakeholder.docx")

# ── colours ───────────────────────────────────────────────────────────────────
C_DARK   = RGBColor(0x1a, 0x1a, 0x2e)
C_ACCENT = RGBColor(0x0f, 0x34, 0x60)
C_WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
C_GREY   = RGBColor(0x66, 0x66, 0x66)
HDR_BG   = "0f3460"
ROW1_BG  = "e8edf4"

# ── helpers ───────────────────────────────────────────────────────────────────
def shade(cell, hex_color):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def clean(text):
    """Strip markdown bold/italic/links for plain runs (used before split_runs)."""
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    return text

def split_runs(para, text):
    """Add runs to a paragraph handling **bold** and `code` inline markers."""
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)  # strip links
    # tokenise on **...** and `...`
    tokens = re.split(r'(\*\*[^*]+\*\*|`[^`]+`)', text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith('**') and tok.endswith('**'):
            r = para.add_run(tok[2:-2])
            r.bold = True
        elif tok.startswith('`') and tok.endswith('`'):
            r = para.add_run(tok[1:-1])
            r.font.name = 'Courier New'
            r.font.size = Pt(9)
        else:
            para.add_run(tok)

def set_font(para, size=10, color=None, bold=False, italic=False, name='Calibri'):
    for run in para.runs:
        run.font.name = name
        run.font.size = Pt(size)
        if color:
            run.font.color.rgb = color
        if bold:
            run.bold = True
        if italic:
            run.italic = True

def parse_row(line):
    cells = line.strip().split('|')
    if cells and cells[0].strip() == '':
        cells = cells[1:]
    if cells and cells[-1].strip() == '':
        cells = cells[:-1]
    return [c.strip() for c in cells]

def is_sep(cells):
    return all(re.match(r'^[-:| ]+$', c) for c in cells)

def add_table(doc, rows):
    """Build a styled table. rows[0] = header, rows[1:] = data."""
    data = [r for r in rows[1:] if not is_sep(r)]
    if not data:
        return
    nc = len(rows[0])
    t = doc.add_table(rows=1 + len(data), cols=nc)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    t.autofit = True

    # header row
    for j, htext in enumerate(rows[0]):
        cell = t.rows[0].cells[j]
        cell.text = ''
        p = cell.paragraphs[0]
        r = p.add_run(clean(htext))
        r.bold = True
        r.font.name = 'Calibri'
        r.font.size = Pt(9)
        r.font.color.rgb = C_WHITE
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        shade(cell, HDR_BG)

    # data rows
    for i, row in enumerate(data):
        for j in range(min(len(row), nc)):
            cell = t.rows[i + 1].cells[j]
            cell.text = ''
            p = cell.paragraphs[0]
            split_runs(p, row[j])
            for run in p.runs:
                run.font.name = 'Calibri'
                run.font.size = Pt(9)
            if i % 2 == 0:
                shade(cell, ROW1_BG)

    doc.add_paragraph()

# ── document setup ─────────────────────────────────────────────────────────────
def setup_doc():
    doc = Document()

    for section in doc.sections:
        section.page_width  = Cm(21)
        section.page_height = Cm(29.7)
        section.top_margin    = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin   = Cm(2.2)
        section.right_margin  = Cm(2.2)

    # base Normal style
    normal = doc.styles['Normal']
    normal.font.name = 'Calibri'
    normal.font.size = Pt(10)
    normal.paragraph_format.space_after = Pt(4)

    # heading styles
    for lv, (sz, col) in enumerate(
        [(20, C_DARK), (14, C_ACCENT), (11, C_ACCENT), (10, C_DARK)], start=1
    ):
        h = doc.styles[f'Heading {lv}']
        h.font.name = 'Calibri'
        h.font.size = Pt(sz)
        h.font.color.rgb = col
        h.font.bold = True
        h.paragraph_format.space_before = Pt(10 if lv == 1 else 8)
        h.paragraph_format.space_after  = Pt(4)

    return doc

# ── markdown → docx parser ─────────────────────────────────────────────────────
def parse_md(doc, path):
    with open(path, encoding='utf-8') as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        line = lines[i].rstrip('\n')

        # ── H1 title ──────────────────────────────────────────────────────────
        if line.startswith('# ') and not line.startswith('## '):
            p = doc.add_heading(clean(line[2:]), level=1)
            i += 1; continue

        # ── H2 ────────────────────────────────────────────────────────────────
        if line.startswith('## ') and not line.startswith('### '):
            doc.add_heading(clean(line[3:]), level=2)
            i += 1; continue

        # ── H3 ────────────────────────────────────────────────────────────────
        if line.startswith('### '):
            doc.add_heading(clean(line[4:]), level=3)
            i += 1; continue

        # ── horizontal rule ───────────────────────────────────────────────────
        if re.match(r'^-{3,}$', line.strip()):
            i += 1; continue

        # ── fenced code block ─────────────────────────────────────────────────
        if line.startswith('```'):
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].startswith('```'):
                code_lines.append(lines[i].rstrip('\n'))
                i += 1
            i += 1  # skip closing ```
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.8)
            p.paragraph_format.space_after = Pt(6)
            # light grey shading on paragraph
            pPr = p._p.get_or_add_pPr()
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="F0F0F0"/>')
            pPr.append(shd)
            r = p.add_run('\n'.join(code_lines))
            r.font.name = 'Courier New'
            r.font.size = Pt(8)
            continue

        # ── table ─────────────────────────────────────────────────────────────
        if line.startswith('|'):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                table_lines.append(lines[i].rstrip('\n'))
                i += 1
            rows = [parse_row(tl) for tl in table_lines]
            if rows:
                add_table(doc, rows)
            continue

        # ── bullet ────────────────────────────────────────────────────────────
        m = re.match(r'^(\s*)-\s+(.*)', line)
        if m:
            indent_lv = len(m.group(1)) // 2
            style = 'List Bullet' if indent_lv == 0 else 'List Bullet 2'
            p = doc.add_paragraph(style=style)
            split_runs(p, m.group(2))
            for run in p.runs:
                run.font.name = 'Calibri'
                run.font.size = Pt(10)
            i += 1; continue

        # ── metadata lines (bold key: value at top of doc) ────────────────────
        if re.match(r'^\*\*[^*]+\*\*', line):
            p = doc.add_paragraph()
            split_runs(p, line)
            for run in p.runs:
                run.font.name = 'Calibri'
                run.font.size = Pt(9)
                run.font.color.rgb = C_GREY
            p.paragraph_format.space_after = Pt(2)
            i += 1; continue

        # ── blank line ────────────────────────────────────────────────────────
        if not line.strip():
            i += 1; continue

        # ── normal paragraph ──────────────────────────────────────────────────
        p = doc.add_paragraph()
        split_runs(p, line)
        for run in p.runs:
            run.font.name = 'Calibri'
            run.font.size = Pt(10)
        i += 1

# ── main ──────────────────────────────────────────────────────────────────────
def build():
    doc = setup_doc()
    parse_md(doc, INPUT_MD)
    doc.save(OUTPUT)
    print(f"DOCX written to: {OUTPUT}")

if __name__ == '__main__':
    build()
