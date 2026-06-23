# -*- coding: utf-8 -*-
"""Compile project_plan.md + data_sheets.md into a single .docx"""
import sys, re, os
sys.stdout.reconfigure(encoding='utf-8')

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import nsdecls
from docx.oxml import parse_xml
from PIL import Image

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Constellation Aerospace')
OUT = os.path.join(BASE, 'Constellation_Aerospace_EM_Plan.docx')

doc = Document()

for section in doc.sections:
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(2)
    section.right_margin = Cm(2)

style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(10)
style.paragraph_format.space_after = Pt(4)
style.paragraph_format.space_before = Pt(2)

for lv in range(1, 5):
    hs = doc.styles[f'Heading {lv}']
    hs.font.name = 'Calibri'
    hs.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

doc.styles['Heading 1'].font.size = Pt(20)
doc.styles['Heading 2'].font.size = Pt(16)
doc.styles['Heading 3'].font.size = Pt(13)
doc.styles['Heading 4'].font.size = Pt(11)

DARK = RGBColor(0x1F, 0x29, 0x37)
BLUE = RGBColor(0x25, 0x63, 0xEB)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY = RGBColor(0x6B, 0x72, 0x80)
HEADER_BG = '2563EB'
ALT_BG = 'F3F4F6'

def shade(cell, color_hex):
    sh = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(sh)

def clean_md(text):
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    return text

def has_bold(text):
    return '**' in text

def parse_row(line):
    cells = line.strip().split('|')
    if cells and cells[0].strip() == '':
        cells = cells[1:]
    if cells and cells[-1].strip() == '':
        cells = cells[:-1]
    return [c.strip() for c in cells]

def is_sep(cells):
    return all(re.match(r'^[-:]+$', c) for c in cells if c.strip())

def add_table(doc, rows):
    if len(rows) < 2:
        return
    hdr = rows[0]
    data = [r for r in rows[1:] if not is_sep(r)]
    nc = len(hdr)
    t = doc.add_table(rows=1 + len(data), cols=nc)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = True

    for j, ct in enumerate(hdr):
        cell = t.rows[0].cells[j]
        cell.text = ''
        p = cell.paragraphs[0]
        run = p.add_run(clean_md(ct))
        run.bold = True
        run.font.name = 'Calibri'
        run.font.size = Pt(9)
        run.font.color.rgb = WHITE
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        shade(cell, HEADER_BG)

    for i, rc in enumerate(data):
        for j in range(min(len(rc), nc)):
            cell = t.rows[i+1].cells[j]
            cell.text = ''
            p = cell.paragraphs[0]
            run = p.add_run(clean_md(rc[j]))
            run.font.name = 'Calibri'
            run.font.size = Pt(9)
            if has_bold(rc[j]):
                run.bold = True
            if i % 2 == 1:
                shade(cell, ALT_BG)
    doc.add_paragraph()

def add_img(doc, name, w=6.2):
    path = os.path.join(BASE, name)
    if not os.path.exists(path):
        return
    with Image.open(path) as img:
        iw, ih = img.size
    actual_w = min(w, 6.5)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Inches(actual_w))

def process_md(doc, text):
    lines = text.split('\n')
    i = 0
    tbuf = []
    in_tbl = False

    while i < len(lines):
        line = lines[i]
        s = line.strip()

        if not s:
            if in_tbl and tbuf:
                add_table(doc, tbuf)
                tbuf = []
                in_tbl = False
            i += 1
            continue

        if '|' in s and s.startswith('|'):
            cells = parse_row(s)
            if is_sep(cells):
                i += 1
                continue
            tbuf.append(cells)
            in_tbl = True
            i += 1
            continue

        if in_tbl and tbuf:
            add_table(doc, tbuf)
            tbuf = []
            in_tbl = False

        if re.match(r'^-{3,}$', s):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            pPr = p._p.get_or_add_pPr()
            pPr.append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="4" w:space="1" w:color="D1D5DB"/></w:pBdr>'))
            i += 1
            continue

        hm = re.match(r'^(#{1,4})\s+(.+)$', s)
        if hm:
            lv = len(hm.group(1))
            txt = hm.group(2)
            txt = re.sub(r'^[\U0001f3c1\U0001f537\U0001f7e2\u2705\u274c\u26a0\ufe0f\U0001f535\U0001f7e0]+\s*', '', txt)
            txt = clean_md(txt)
            doc.add_heading(txt, level=min(lv, 4))
            i += 1
            continue

        im = re.match(r'^!\[([^\]]*)\]\(([^\)]+)\)', s)
        if im:
            alt = im.group(1)
            fname = im.group(2)
            add_img(doc, fname)
            if alt:
                cap = doc.add_paragraph()
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r = cap.add_run(alt)
                r.italic = True
                r.font.size = Pt(8)
                r.font.color.rgb = GRAY
                r.font.name = 'Calibri'
            i += 1
            continue

        if s.startswith('>'):
            txt = clean_md(s.lstrip('>').strip())
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1)
            r = p.add_run(txt)
            r.italic = True
            r.font.size = Pt(9)
            r.font.color.rgb = GRAY
            r.font.name = 'Calibri'
            i += 1
            continue

        if s.startswith('- '):
            txt = s[2:]
            p = doc.add_paragraph(style='List Bullet')
            for seg in re.split(r'(\*\*[^*]+\*\*)', txt):
                if seg.startswith('**') and seg.endswith('**'):
                    r = p.add_run(re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', seg[2:-2]))
                    r.bold = True
                else:
                    r = p.add_run(re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', seg))
                r.font.name = 'Calibri'
                r.font.size = Pt(10)
            i += 1
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        for seg in re.split(r'(\*\*[^*]+\*\*)', s):
            if seg.startswith('**') and seg.endswith('**'):
                r = p.add_run(clean_md(seg[2:-2]))
                r.bold = True
            else:
                parts = re.split(r'(`[^`]+`)', seg)
                for part in parts:
                    if part.startswith('`') and part.endswith('`'):
                        r = p.add_run(part[1:-1])
                        r.font.name = 'Consolas'
                        r.font.size = Pt(9)
                    else:
                        r = p.add_run(re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', part))
                        r.font.name = 'Calibri'
                        r.font.size = Pt(10)
        i += 1

    if in_tbl and tbuf:
        add_table(doc, tbuf)


# 
# TITLE PAGE
# 
for _ in range(4):
    doc.add_paragraph()

t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run('Constellation Aerospace Pvt. Ltd.')
r.font.size = Pt(28); r.font.color.rgb = DARK; r.font.name = 'Calibri'; r.bold = True

st = doc.add_paragraph()
st.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = st.add_run('Optics Payload Engineering Model\n2-Month Execution Plan')
r.font.size = Pt(18); r.font.color.rgb = BLUE; r.font.name = 'Calibri'

doc.add_paragraph()

v = doc.add_paragraph()
v.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = v.add_run('March \u2013 May 2026  |  v4.0')
r.font.size = Pt(14); r.font.color.rgb = GRAY; r.font.name = 'Calibri'

doc.add_paragraph()
doc.add_paragraph()

for label, value in [
    ('Configuration:', 'Kowa LM50JCM-WP + Arducam IMX477 + NVIDIA Jetson Nano'),
    ('Target:', '30 fps capture with real-time semantic segmentation @ 500 m range'),
    ('Budget:', '\u20b914,96,132 (incl. 10% contingency)'),
    ('Duration:', '8 weeks (15 Mar \u2013 12 May 2026)'),
]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rl = p.add_run(label + ' '); rl.bold = True; rl.font.size = Pt(11); rl.font.name = 'Calibri'
    rv = p.add_run(value); rv.font.size = Pt(11); rv.font.name = 'Calibri'

doc.add_page_break()

# 
# MAIN PLAN
# 
with open(os.path.join(BASE, 'project_plan.md'), 'r', encoding='utf-8') as f:
    plan = f.read()

idx = plan.find('### Document Control')
if idx > 0:
    plan = plan[idx:]
process_md(doc, plan)

# 
# APPENDIX
# 
doc.add_page_break()
doc.add_heading('Appendix: Data Sheets', level=1)
p = doc.add_paragraph()
r = p.add_run('Detailed supporting data for the EM Execution Plan.')
r.italic = True; r.font.color.rgb = GRAY; r.font.name = 'Calibri'

with open(os.path.join(BASE, 'data_sheets.md'), 'r', encoding='utf-8') as f:
    ds = f.read()

idx = ds.find('## DS-1.')
if idx > 0:
    ds = ds[idx:]
process_md(doc, ds)

doc.save(OUT)
print(f'Document saved: {OUT}')
print(f'Size: {os.path.getsize(OUT) / 1024:.0f} KB')