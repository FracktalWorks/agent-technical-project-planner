import sys
sys.stdout.reconfigure(encoding='utf-8')

import re, os
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
from PIL import Image

BASE = r'c:\Users\VijayRaghavVarada\Documents\Github\DOE Framework Agentic AI\outputs\agent-technical-project-planner\Constellation Aerospace'
OUT = os.path.join(BASE, 'Constellation_Aerospace_EM_Plan.docx')

doc = Document()

#  Page setup 
for section in doc.sections:
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(2)
    section.right_margin = Cm(2)

#  Define styles 
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(10)
style.paragraph_format.space_after = Pt(4)
style.paragraph_format.space_before = Pt(2)

for level in range(1, 5):
    hs = doc.styles[f'Heading {level}']
    hs.font.name = 'Calibri'
    hs.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

doc.styles['Heading 1'].font.size = Pt(20)
doc.styles['Heading 2'].font.size = Pt(16)
doc.styles['Heading 3'].font.size = Pt(13)
doc.styles['Heading 4'].font.size = Pt(11)

DARK = RGBColor(0x1F, 0x29, 0x37)
BLUE = RGBColor(0x25, 0x63, 0xEB)
GRAY_LIGHT = RGBColor(0xF3, 0xF4, 0xF6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
HEADER_BG = '2563EB'
ALT_ROW_BG = 'F3F4F6'

def set_cell_shading(cell, color_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)

def add_run_with_formatting(paragraph, text):
    """Parse inline markdown (bold, italic, code, links) and add runs."""
    # Pattern for bold, italic, code, links
    pattern = r'(\*\*(.+?)\*\*|(.+?)|\[([^\]]+)\]\([^\)]+\)|(\u2714|\u2716|\u2610|\u25a0|\u25cf))'
    parts = re.split(pattern, text)
    i = 0
    while i < len(parts):
        part = parts[i]
        if part is None:
            i += 1
            continue
        # Check if this is a bold match
        if part.startswith('**') and part.endswith('**'):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
            run.font.name = 'Calibri'
            i += 1
            # skip captured groups
            while i < len(parts) and parts[i] is None:
                i += 1
            continue
        # Check if a captured bold group
        if i > 0 and parts[i-1] is not None and parts[i-1].startswith('**'):
            i += 1
            continue
        # Default: plain text
        if part and not part.startswith('**'):
            # Clean up markdown link syntax: [text](url) -> text
            cleaned = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', part)
            # Clean remaining markdown
            cleaned = re.sub(r'\*\*(.+?)\*\*', r'\1', cleaned)
            if cleaned.strip():
                run = paragraph.add_run(cleaned)
                run.font.name = 'Calibri'
        i += 1

def add_formatted_paragraph(doc_or_cell, text, style_name=None, bold=False, italic=False, font_size=None, color=None, alignment=None):
    if style_name:
        p = doc_or_cell.add_paragraph(style=style_name)
    else:
        p = doc_or_cell.add_paragraph()
    # Clean text of markdown artifacts
    clean = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    # Handle bold markers
    segments = re.split(r'(\*\*[^*]+\*\*)', clean)
    for seg in segments:
        if seg.startswith('**') and seg.endswith('**'):
            run = p.add_run(seg[2:-2])
            run.bold = True
        else:
            run = p.add_run(seg)
            if bold:
                run.bold = True
            if italic:
                run.italic = True
        run.font.name = 'Calibri'
        if font_size:
            run.font.size = Pt(font_size)
        if color:
            run.font.color.rgb = color
    if alignment:
        p.alignment = alignment
    return p

def parse_table_row(line):
    cells = line.strip().split('|')
    # Remove first and last empty splits
    if cells and cells[0].strip() == '':
        cells = cells[1:]
    if cells and cells[-1].strip() == '':
        cells = cells[:-1]
    return [c.strip() for c in cells]

def is_separator_row(cells):
    return all(re.match(r'^[-:]+$', c.strip()) for c in cells if c.strip())

def add_table_to_doc(doc, rows):
    if len(rows) < 2:
        return
    header = rows[0]
    # Skip separator row
    data_rows = [r for r in rows[1:] if not is_separator_row(r)]
    
    ncols = len(header)
    table = doc.add_table(rows=1 + len(data_rows), cols=ncols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Set auto-fit
    table.autofit = True
    
    # Header row
    for j, cell_text in enumerate(header):
        cell = table.rows[0].cells[j]
        cell.text = ''
        p = cell.paragraphs[0]
        clean = re.sub(r'\*\*(.+?)\*\*', r'\1', cell_text)
        clean = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', clean)
        run = p.add_run(clean)
        run.bold = True
        run.font.name = 'Calibri'
        run.font.size = Pt(9)
        run.font.color.rgb = WHITE
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_cell_shading(cell, HEADER_BG)
    
    # Data rows
    for i, row_cells in enumerate(data_rows):
        for j in range(min(len(row_cells), ncols)):
            cell = table.rows[i + 1].cells[j]
            cell.text = ''
            p = cell.paragraphs[0]
            clean = re.sub(r'\*\*(.+?)\*\*', r'\1', row_cells[j])
            clean = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', clean)
            clean = re.sub(r'([^]+)', r'\1', clean)
            
            # Bold if original had **
            is_bold = '**' in row_cells[j]
            run = p.add_run(clean)
            run.font.name = 'Calibri'
            run.font.size = Pt(9)
            if is_bold:
                run.bold = True
            
            # Alternate row shading
            if i % 2 == 1:
                set_cell_shading(cell, ALT_ROW_BG)
    
    # Add spacing after table
    doc.add_paragraph()

def add_image(doc, img_name, width_inches=6.0):
    img_path = os.path.join(BASE, img_name)
    if os.path.exists(img_path):
        # Get image dimensions to maintain aspect ratio
        with Image.open(img_path) as img:
            w, h = img.size
            aspect = h / w
        actual_width = min(width_inches, 6.5)  # max page width
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(img_path, width=Inches(actual_width))

def process_markdown(doc, md_text, is_appendix=False):
    lines = md_text.split('\n')
    i = 0
    table_buffer = []
    in_table = False
    
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        
        # Skip empty lines (but flush table if we were in one)
        if not stripped:
            if in_table and table_buffer:
                add_table_to_doc(doc, table_buffer)
                table_buffer = []
                in_table = False
            i += 1
            continue
        
        # Table row
        if '|' in stripped and stripped.startswith('|'):
            cells = parse_table_row(stripped)
            if is_separator_row(cells):
                i += 1
                continue
            table_buffer.append(cells)
            in_table = True
            i += 1
            continue
        
        # Flush any pending table
        if in_table and table_buffer:
            add_table_to_doc(doc, table_buffer)
            table_buffer = []
            in_table = False
        
        # Horizontal rule
        if re.match(r'^-{3,}$', stripped) or re.match(r'^\*{3,}$', stripped):
            # Add a thin line
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            # Use a border-bottom on the paragraph
            pPr = p._p.get_or_add_pPr()
            pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="4" w:space="1" w:color="D1D5DB"/></w:pBdr>')
            pPr.append(pBdr)
            i += 1
            continue
        
        # Heading
        heading_match = re.match(r'^(#{1,4})\s+(.+)$', stripped)
        if heading_match:
            level = len(heading_match.group(1))
            text = heading_match.group(2).strip()
            # Clean emoji prefixes
            text = re.sub(r'^[\U0001f3c1\U0001f537\U0001f7e2\u2705\u274c\u26a0\ufe0f]+\s*', '', text)
            # Clean markdown links
            text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
            # Remove bold markers
            text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
            doc.add_heading(text, level=min(level, 4))
            i += 1
            continue
        
        # Image
        img_match = re.match(r'^!\[([^\]]*)\]\(([^\)]+)\)', stripped)
        if img_match:
            alt_text = img_match.group(1)
            img_file = img_match.group(2)
            add_image(doc, img_file, width_inches=6.2)
            if alt_text:
                cap = doc.add_paragraph()
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = cap.add_run(alt_text)
                run.italic = True
                run.font.size = Pt(8)
                run.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
                run.font.name = 'Calibri'
            i += 1
            continue
        
        # Blockquote
        if stripped.startswith('>'):
            text = stripped.lstrip('>').strip()
            text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
            text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1)
            run = p.add_run(text)
            run.italic = True
            run.font.size = Pt(9)
            run.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
            run.font.name = 'Calibri'
            i += 1
            continue
        
        # Bullet list
        if stripped.startswith('- '):
            text = stripped[2:]
            text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
            p = doc.add_paragraph(style='List Bullet')
            segments = re.split(r'(\*\*[^*]+\*\*)', text)
            for seg in segments:
                if seg.startswith('**') and seg.endswith('**'):
                    run = p.add_run(seg[2:-2])
                    run.bold = True
                else:
                    run = p.add_run(seg)
                run.font.name = 'Calibri'
                run.font.size = Pt(10)
            i += 1
            continue
        
        # Regular paragraph (bold check)
        text = stripped
        text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
        
        p = doc.add_paragraph()
        segments = re.split(r'(\*\*[^*]+\*\*)', text)
        for seg in segments:
            if seg.startswith('**') and seg.endswith('**'):
                run = p.add_run(seg[2:-2])
                run.bold = True
            else:
                # Handle code backticks
                code_parts = re.split(r'([^]+)', seg)
                for cp in code_parts:
                    if cp.startswith('') and cp.endswith(''):
                        run = p.add_run(cp[1:-1])
                        run.font.name = 'Consolas'
                        run.font.size = Pt(9)
                    else:
                        run = p.add_run(cp)
            run.font.name = run.font.name or 'Calibri'
            run.font.size = run.font.size or Pt(10)
        i += 1
    
    # Flush final table
    if in_table and table_buffer:
        add_table_to_doc(doc, table_buffer)

# 
# BUILD THE DOCUMENT
# 

#  Title Page 
doc.add_paragraph()
doc.add_paragraph()
doc.add_paragraph()

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('Constellation Aerospace Pvt. Ltd.')
run.font.size = Pt(28)
run.font.color.rgb = DARK
run.font.name = 'Calibri'
run.bold = True

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run('Optics Payload Engineering Model\n2-Month Execution Plan')
run.font.size = Pt(18)
run.font.color.rgb = BLUE
run.font.name = 'Calibri'

doc.add_paragraph()

version = doc.add_paragraph()
version.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = version.add_run('March \u2013 May 2026  |  v4.0')
run.font.size = Pt(14)
run.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
run.font.name = 'Calibri'

doc.add_paragraph()
doc.add_paragraph()

config_text = [
    ('Configuration:', 'Kowa LM50JCM-WP + Arducam IMX477 + NVIDIA Jetson Nano'),
    ('Target:', '30 fps capture with real-time semantic segmentation @ 500 m range'),
    ('Budget:', '\u20b914,96,132 (incl. 10% contingency)'),
    ('Duration:', '8 weeks (15 Mar \u2013 12 May 2026)'),
]
for label, value in config_text:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_l = p.add_run(label + ' ')
    run_l.bold = True
    run_l.font.size = Pt(11)
    run_l.font.name = 'Calibri'
    run_v = p.add_run(value)
    run_v.font.size = Pt(11)
    run_v.font.name = 'Calibri'

# Page break after title
doc.add_page_break()

#  Main plan 
with open(os.path.join(BASE, 'project_plan.md'), 'r', encoding='utf-8') as f:
    plan_md = f.read()

# Skip the first few lines (title/subtitle already on cover page) — start from Document Control
# Find "### Document Control"
start_idx = plan_md.find('### Document Control')
if start_idx > 0:
    plan_md = plan_md[start_idx:]

process_markdown(doc, plan_md)

#  Page break before appendix 
doc.add_page_break()

#  Appendix: Data Sheets 
doc.add_heading('Appendix: Data Sheets', level=1)
p = doc.add_paragraph()
run = p.add_run('Detailed supporting data for the EM Execution Plan.')
run.italic = True
run.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)
run.font.name = 'Calibri'

with open(os.path.join(BASE, 'data_sheets.md'), 'r', encoding='utf-8') as f:
    ds_md = f.read()

# Skip the title line
start_idx = ds_md.find('## DS-1.')
if start_idx > 0:
    ds_md = ds_md[start_idx:]

process_markdown(doc, ds_md)

#  Save 
doc.save(OUT)
print(f'Document saved: {OUT}')
print(f'Size: {os.path.getsize(OUT) / 1024:.0f} KB')
