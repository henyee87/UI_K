"""
MPERS Financial Statements - Low-level formatting utilities.
Formatting specs (matching YYC firm template):
  - Letter size (8.5" x 11"), margins 1.0"/1.0"/1.25"/1.25"
  - Times New Roman 11pt throughout
  - All tables: auto-fit to window, borderless, zero cell spacing
  - Subtotals: bold, top+bottom single border
  - Totals: bold, top single + bottom double border
  - Negatives in parentheses, dash for zero, comma separator
  - Body paragraphs: JUSTIFY alignment (except titles/headings/page numbers)
"""

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


# ---------------------------------------------------------------------------
# Document creation
# ---------------------------------------------------------------------------

def create_document():
    """Create Letter-size document with YYC template margins."""
    doc = Document()
    for section in doc.sections:
        section.page_height = Inches(11.0)
        section.page_width = Inches(8.5)
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.25)
        section.right_margin = Inches(1.25)
    return doc


# ---------------------------------------------------------------------------
# Paragraph helpers
# ---------------------------------------------------------------------------

def keep_paragraph_with_next(paragraph):
    """Keep paragraph with the next one (prevent page break between)."""
    pPr = paragraph._p.get_or_add_pPr()
    pPr.append(OxmlElement('w:keepNext'))


def add_paragraph_text(doc, text, bold=False, size=11,
                       alignment=WD_ALIGN_PARAGRAPH.JUSTIFY,
                       space_after=6, space_before=0, font_name='Times New Roman',
                       keep_with_next=False, underline=False):
    """Add a formatted paragraph. Default alignment is JUSTIFY."""
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.underline = underline
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    run.font.size = Pt(size)
    p.alignment = alignment
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    if keep_with_next:
        keep_paragraph_with_next(p)
    return p


def add_centered_title(doc, text, bold=True, size=11, space_after=6,
                       space_before=0, keep_with_next=False, underline=False):
    """Add centered title (override default justify)."""
    return add_paragraph_text(
        doc, text, bold=bold, size=size,
        alignment=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=space_after, space_before=space_before,
        keep_with_next=keep_with_next, underline=underline,
    )


def add_section_heading(doc, text, space_before=12, keep_with_next=True):
    """Add bold 11pt left-aligned section heading."""
    return add_paragraph_text(
        doc, text, bold=True, size=11, space_after=6,
        space_before=space_before, keep_with_next=keep_with_next,
        alignment=WD_ALIGN_PARAGRAPH.LEFT,
    )


# ---------------------------------------------------------------------------
# Number formatting
# ---------------------------------------------------------------------------

def format_number(num, show_dash_for_zero=True):
    """Format number: parentheses for negatives, comma separator, dash for zero."""
    if num is None or num == 0:
        return "-" if show_dash_for_zero else "0"
    if num < 0:
        return f"({abs(num):,.0f})"
    return f"{num:,.0f}"


# ---------------------------------------------------------------------------
# Cell / border helpers
# ---------------------------------------------------------------------------

def set_cell_border(cell, border_type="single", sz=4, color="000000",
                    sides=None):
    """Set cell borders on specified sides (default: all four)."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    if sides is None:
        sides = ['top', 'left', 'bottom', 'right']
    for side in sides:
        border = OxmlElement(f'w:{side}')
        border.set(qn('w:val'), border_type)
        border.set(qn('w:sz'), str(sz))
        border.set(qn('w:color'), color)
        tcBorders.append(border)
    tcPr.append(tcBorders)


def set_subtotal_borders(cell):
    """Top single + bottom single border (subtotal style)."""
    set_cell_border(cell, "single", 4, "000000", sides=['top', 'bottom'])


def set_total_borders(cell):
    """Top single + bottom double border (final total style)."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    top = OxmlElement('w:top')
    top.set(qn('w:val'), 'single')
    top.set(qn('w:sz'), '4')
    top.set(qn('w:color'), '000000')
    tcBorders.append(top)
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'double')
    bottom.set(qn('w:sz'), '4')
    bottom.set(qn('w:color'), '000000')
    tcBorders.append(bottom)
    tcPr.append(tcBorders)


def _clear_cell_borders(cell):
    """Remove all borders from a cell (make borderless)."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for side in ['top', 'left', 'bottom', 'right']:
        border = OxmlElement(f'w:{side}')
        border.set(qn('w:val'), 'none')
        border.set(qn('w:sz'), '0')
        border.set(qn('w:color'), '000000')
        tcBorders.append(border)
    tcPr.append(tcBorders)


# ---------------------------------------------------------------------------
# Cell text helpers
# ---------------------------------------------------------------------------

def set_cell_text(cell, text, font_name='Times New Roman', size=11, bold=False,
                  alignment=WD_ALIGN_PARAGRAPH.LEFT):
    """Set cell content with specified formatting."""
    p = cell.paragraphs[0]
    run = p.add_run(str(text))
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    run.font.size = Pt(size)
    run.bold = bold
    p.alignment = alignment
    return run


def set_cell_number(cell, value, font_name='Times New Roman', size=11, bold=False):
    """Format number and right-align in cell."""
    text = format_number(value) if isinstance(value, (int, float)) else str(value)
    return set_cell_text(cell, text, font_name=font_name, size=size,
                         bold=bold, alignment=WD_ALIGN_PARAGRAPH.RIGHT)


# ---------------------------------------------------------------------------
# Table helpers
# ---------------------------------------------------------------------------

def _zero_cell_spacing(cell):
    """Set zero paragraph spacing inside a cell."""
    for p in cell.paragraphs:
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0


def create_borderless_table(doc, rows, cols):
    """Create a table with auto-fit to window, borderless, zero cell spacing."""
    table = doc.add_table(rows=rows, cols=cols)
    table.autofit = True
    table.allow_autofit = True

    # Remove table-level borders via tblPr
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else OxmlElement('w:tblPr')
    tblBorders = OxmlElement('w:tblBorders')
    for side in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
        border = OxmlElement(f'w:{side}')
        border.set(qn('w:val'), 'none')
        border.set(qn('w:sz'), '0')
        border.set(qn('w:color'), '000000')
        tblBorders.append(border)
    tblPr.append(tblBorders)

    # Set auto-fit layout (not fixed)
    tblLayout = OxmlElement('w:tblLayout')
    tblLayout.set(qn('w:type'), 'autofit')
    tblPr.append(tblLayout)

    # Zero spacing in all cells
    for row in table.rows:
        for cell in row.cells:
            _zero_cell_spacing(cell)

    return table


def create_bordered_note_table(doc, data, col_widths=None,
                               header_rows=2, subtotal_rows=None,
                               total_rows=None):
    """Create a borderless note table (same style as FS tables).

    Only header, subtotal, and total rows get underline borders on amount cells.
    Uses fixed layout so amount columns are narrow and borders fit numbers.
    Col 0 = description (remaining space), Col 1+ = amounts (~1.1" each).
    """
    PAGE_WIDTH = 8.5 - 1.25 - 1.25  # 6.0"
    AMT_COL_WIDTH = 1.1

    if subtotal_rows is None:
        subtotal_rows = []
    if total_rows is None:
        total_rows = []

    num_rows = len(data)
    num_cols = len(data[0]) if data else 2
    table = create_borderless_table(doc, num_rows, num_cols)

    # Fixed layout with narrow amount columns
    set_table_fixed_layout(table)
    desc_w = PAGE_WIDTH - AMT_COL_WIDTH * (num_cols - 1)
    set_column_width(table, 0, desc_w)
    for j in range(1, num_cols):
        set_column_width(table, j, AMT_COL_WIDTH)

    # Resolve negative indices (e.g. -1 = last row)
    subtotal_set = {(i % num_rows) for i in subtotal_rows}
    total_set = {(i % num_rows) for i in total_rows}

    for i, row_data in enumerate(data):
        row = table.rows[i]
        is_header = i < header_rows
        is_subtotal = i in subtotal_set
        is_total = i in total_set
        is_bold = is_header or is_subtotal or is_total

        for j, val in enumerate(row_data):
            cell = row.cells[j]
            r = cell.paragraphs[0].add_run(str(val))
            r.font.name = 'Times New Roman'
            r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
            r.font.size = Pt(11)
            r.bold = is_bold
            if j > 0:
                cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
            _zero_cell_spacing(cell)

        # Header bottom border on amount cells (last header row only)
        if is_header and i == header_rows - 1:
            for j in range(1, num_cols):
                set_cell_border(row.cells[j], "single", 4, "000000",
                                sides=['bottom'])
        # Subtotal borders on amount cells
        if is_subtotal:
            for j in range(1, num_cols):
                set_subtotal_borders(row.cells[j])
        # Total borders on amount cells
        if is_total:
            for j in range(1, num_cols):
                set_total_borders(row.cells[j])

    keep_table_on_one_page(table)
    return table


def keep_table_on_one_page(table):
    """Prevent table from splitting across pages (cantSplit on all rows)."""
    for row in table.rows:
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))


# ---------------------------------------------------------------------------
# Page-level helpers
# ---------------------------------------------------------------------------

def set_column_width(table, col_idx, width_inches):
    """Set width for a single column (gridCol + every cell tcW).

    Used to narrow amount columns so subtotal/total borders fit the numbers.
    Call this AFTER set_table_fixed_layout() for reliable results.
    """
    width_twips = int(width_inches * 1440)
    # Set gridCol width
    tblGrid = table._tbl.tblGrid
    gridCols = tblGrid.findall(qn('w:gridCol'))
    if col_idx < len(gridCols):
        gridCols[col_idx].set(qn('w:w'), str(width_twips))
    # Set tcW on every cell in the column
    for row in table.rows:
        if col_idx < len(row.cells):
            tc = row.cells[col_idx]._tc
            tcPr = tc.get_or_add_tcPr()
            for existing in tcPr.findall(qn('w:tcW')):
                tcPr.remove(existing)
            tcW = OxmlElement('w:tcW')
            tcW.set(qn('w:w'), str(width_twips))
            tcW.set(qn('w:type'), 'dxa')
            tcPr.append(tcW)


def set_table_fixed_layout(table):
    """Switch table from autofit to fixed layout so column widths are exact."""
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else tbl.get_or_add_tblPr()
    # Replace tblLayout with fixed
    for existing in tblPr.findall(qn('w:tblLayout')):
        tblPr.remove(existing)
    tblLayout = OxmlElement('w:tblLayout')
    tblLayout.set(qn('w:type'), 'fixed')
    tblPr.append(tblLayout)


def add_page_header(doc, company_name, company_no, page_break_before=False):
    """Add standard page header: Reg No, Company Name, (Incorporated)."""
    p = add_paragraph_text(doc, f"Registration No. {company_no}", size=11,
                           space_after=24, alignment=WD_ALIGN_PARAGRAPH.LEFT)
    if page_break_before:
        p.paragraph_format.page_break_before = True
    add_paragraph_text(doc, company_name, bold=True, size=11, space_after=3,
                       alignment=WD_ALIGN_PARAGRAPH.LEFT)
    add_paragraph_text(doc, "(Incorporated in Malaysia)", bold=True,
                       size=11, space_after=24,
                       alignment=WD_ALIGN_PARAGRAPH.JUSTIFY)


def add_page_number(doc, page_num, spacer_lines=0):
    """Add centered page number."""
    for _ in range(spacer_lines):
        doc.add_paragraph()
    add_centered_title(doc, str(page_num), bold=False, size=11)


def add_fs_footer(doc):
    """Add standard FS footer note (Times New Roman 11pt italic centered)."""
    p = doc.add_paragraph()
    run = p.add_run(
        "The accompanying notes form an integral part of the financial statements."
    )
    run.font.name = 'Times New Roman'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    run.font.size = Pt(11)
    run.italic = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER


def add_notes_page_header(doc, company_name, company_no, fye_date,
                          is_contd=False, page_break_before=False):
    """Add standard Notes page header."""
    add_page_header(doc, company_name, company_no,
                    page_break_before=page_break_before)
    add_paragraph_text(doc, "NOTES TO THE FINANCIAL STATEMENTS",
                       bold=True, size=11, space_after=3, underline=True,
                       alignment=WD_ALIGN_PARAGRAPH.LEFT)
    suffix = " (CONT'D)" if is_contd else ""
    add_paragraph_text(
        doc,
        f"FOR THE FINANCIAL YEAR ENDED {fye_date.upper()}{suffix}",
        bold=False, size=11, space_after=12,
        alignment=WD_ALIGN_PARAGRAPH.LEFT,
    )
