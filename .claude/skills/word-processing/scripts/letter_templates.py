#!/usr/bin/env python3
"""Letter template generator for accounting firm documents."""

import sys
import os
import json
from datetime import datetime

def generate_letter(template_type, data, output_path):
    """Generate a professional letter from template."""
    try:
        from docx import Document
        from docx.shared import Pt, Cm, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH
    except ImportError:
        print("ERROR: python-docx not installed. Run: pip install python-docx")
        sys.exit(1)

    doc = Document()
    section = doc.sections[0]
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)

    # Letterhead
    if data.get("firm_name"):
        header = section.header
        hp = header.paragraphs[0]
        run = hp.add_run(data["firm_name"])
        run.font.size = Pt(14)
        run.font.bold = True
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER

        if data.get("firm_address"):
            hp2 = header.add_paragraph()
            run2 = hp2.add_run(data["firm_address"])
            run2.font.size = Pt(9)
            hp2.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Date
    date_str = data.get("date", datetime.now().strftime("%d %B %Y"))
    doc.add_paragraph(date_str)
    doc.add_paragraph("")

    # Recipient
    if data.get("recipient"):
        r = data["recipient"]
        doc.add_paragraph(r.get("name", ""))
        if r.get("title"):
            doc.add_paragraph(r["title"])
        if r.get("company"):
            doc.add_paragraph(r["company"])
        if r.get("address"):
            doc.add_paragraph(r["address"])

    doc.add_paragraph("")

    # Salutation
    salutation = data.get("salutation", "Dear Sir/Madam")
    doc.add_paragraph(f"{salutation},")
    doc.add_paragraph("")

    # Subject
    if data.get("subject"):
        p = doc.add_paragraph()
        run = p.add_run(data["subject"])
        run.bold = True
        run.underline = True

    doc.add_paragraph("")

    # Body
    for para in data.get("body", []):
        doc.add_paragraph(para)

    doc.add_paragraph("")

    # Closing
    closing = data.get("closing", "Yours faithfully")
    doc.add_paragraph(closing + ",")
    doc.add_paragraph("")
    doc.add_paragraph("")

    # Signature block
    doc.add_paragraph("_" * 40)
    if data.get("signatory"):
        s = data["signatory"]
        p = doc.add_paragraph()
        run = p.add_run(s.get("name", "[SIGNING PARTNER]"))
        run.bold = True
        if s.get("title"):
            doc.add_paragraph(s["title"])
        if s.get("firm"):
            doc.add_paragraph(s["firm"])

    doc.save(output_path)
    print(f"Letter generated: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python letter_templates.py <data_json_file> <output_path>")
        sys.exit(1)

    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        data = json.load(f)

    generate_letter(data.get("type", "general"), data, sys.argv[2])
