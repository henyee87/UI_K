#!/usr/bin/env python3
"""Analyze PDF form fields for form-filling workflows."""

import sys
import json

def analyze_form(filepath):
    """Extract all form fields from a PDF and their properties."""
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        print("ERROR: PyPDF2 not installed. Run: pip install PyPDF2")
        sys.exit(1)

    reader = PdfReader(filepath)
    fields = {}

    if reader.get_fields():
        for field_name, field_obj in reader.get_fields().items():
            fields[field_name] = {
                "type": str(field_obj.get("/FT", "unknown")),
                "value": str(field_obj.get("/V", "")),
                "default": str(field_obj.get("/DV", "")),
                "flags": str(field_obj.get("/Ff", 0)),
            }

    result = {
        "filepath": filepath,
        "pages": len(reader.pages),
        "fields_count": len(fields),
        "fields": fields,
        "has_form": len(fields) > 0
    }

    print(json.dumps(result, indent=2, ensure_ascii=False))
    return result

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_form.py <pdf_filepath>")
        sys.exit(1)
    analyze_form(sys.argv[1])
