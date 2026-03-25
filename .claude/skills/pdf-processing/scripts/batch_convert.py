#!/usr/bin/env python3
"""Batch PDF processing utility for accounting firm workflows."""

import sys
import os
import glob
import json

def batch_extract_text(input_dir, output_dir=None):
    """Extract text from all PDFs in a directory."""
    try:
        import pdfplumber
    except ImportError:
        print("ERROR: pdfplumber not installed. Run: pip install pdfplumber")
        sys.exit(1)

    output_dir = output_dir or os.path.join(input_dir, "extracted")
    os.makedirs(output_dir, exist_ok=True)

    pdf_files = glob.glob(os.path.join(input_dir, "*.pdf"))
    results = []

    for pdf_file in pdf_files:
        basename = os.path.splitext(os.path.basename(pdf_file))[0]
        output_path = os.path.join(output_dir, f"{basename}.txt")

        try:
            with pdfplumber.open(pdf_file) as pdf:
                text_content = []
                for i, page in enumerate(pdf.pages):
                    text = page.extract_text()
                    if text:
                        text_content.append(f"--- Page {i+1} ---\n{text}")

                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write("\n\n".join(text_content))

                results.append({"file": pdf_file, "output": output_path, "pages": len(pdf.pages), "status": "success"})
        except Exception as e:
            results.append({"file": pdf_file, "error": str(e), "status": "failed"})

    print(json.dumps(results, indent=2))
    return results

def batch_extract_tables(input_dir, output_dir=None):
    """Extract tables from all PDFs in a directory."""
    try:
        import pdfplumber
    except ImportError:
        print("ERROR: pdfplumber not installed. Run: pip install pdfplumber")
        sys.exit(1)

    output_dir = output_dir or os.path.join(input_dir, "tables")
    os.makedirs(output_dir, exist_ok=True)

    pdf_files = glob.glob(os.path.join(input_dir, "*.pdf"))

    for pdf_file in pdf_files:
        basename = os.path.splitext(os.path.basename(pdf_file))[0]

        try:
            with pdfplumber.open(pdf_file) as pdf:
                all_tables = []
                for i, page in enumerate(pdf.pages):
                    tables = page.extract_tables()
                    for j, table in enumerate(tables):
                        all_tables.append({
                            "page": i + 1,
                            "table": j + 1,
                            "headers": table[0] if table else [],
                            "rows": table[1:] if len(table) > 1 else []
                        })

                output_path = os.path.join(output_dir, f"{basename}_tables.json")
                with open(output_path, 'w', encoding='utf-8') as f:
                    json.dump(all_tables, f, indent=2, ensure_ascii=False)

                print(f"Extracted {len(all_tables)} tables from {basename}")
        except Exception as e:
            print(f"ERROR processing {basename}: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python batch_convert.py <action> <input_dir> [output_dir]")
        print("Actions: extract-text, extract-tables")
        sys.exit(1)

    action = sys.argv[1]
    input_dir = sys.argv[2]
    output_dir = sys.argv[3] if len(sys.argv) > 3 else None

    if action == "extract-text":
        batch_extract_text(input_dir, output_dir)
    elif action == "extract-tables":
        batch_extract_tables(input_dir, output_dir)
    else:
        print(f"Unknown action: {action}")
