#!/usr/bin/env python3
"""Batch Excel processing utility."""

import sys
import os
import glob
import json

def batch_read(input_dir, output_dir=None):
    """Read all Excel files in a directory and output as JSON."""
    try:
        import openpyxl
    except ImportError:
        print("ERROR: openpyxl not installed. Run: pip install openpyxl")
        sys.exit(1)

    output_dir = output_dir or os.path.join(input_dir, "parsed")
    os.makedirs(output_dir, exist_ok=True)

    xlsx_files = glob.glob(os.path.join(input_dir, "*.xlsx"))
    results = []

    for xlsx_file in xlsx_files:
        basename = os.path.splitext(os.path.basename(xlsx_file))[0]
        try:
            wb = openpyxl.load_workbook(xlsx_file, data_only=True)
            file_data = {"file": basename, "sheets": {}}

            for sheet_name in wb.sheetnames:
                ws = wb[sheet_name]
                rows = []
                for row in ws.iter_rows(values_only=True):
                    rows.append([str(cell) if cell is not None else "" for cell in row])
                file_data["sheets"][sheet_name] = {
                    "rows": len(rows),
                    "cols": len(rows[0]) if rows else 0,
                    "data": rows
                }

            output_path = os.path.join(output_dir, f"{basename}.json")
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(file_data, f, indent=2, ensure_ascii=False)

            results.append({"file": basename, "sheets": len(wb.sheetnames), "status": "success"})
        except Exception as e:
            results.append({"file": basename, "error": str(e), "status": "failed"})

    print(json.dumps(results, indent=2))

def batch_convert_csv(input_dir, output_dir=None):
    """Convert all Excel files to CSV."""
    try:
        import pandas as pd
    except ImportError:
        print("ERROR: pandas not installed. Run: pip install pandas openpyxl")
        sys.exit(1)

    output_dir = output_dir or os.path.join(input_dir, "csv")
    os.makedirs(output_dir, exist_ok=True)

    xlsx_files = glob.glob(os.path.join(input_dir, "*.xlsx"))

    for xlsx_file in xlsx_files:
        basename = os.path.splitext(os.path.basename(xlsx_file))[0]
        try:
            xls = pd.ExcelFile(xlsx_file)
            for sheet in xls.sheet_names:
                df = pd.read_excel(xls, sheet_name=sheet)
                csv_path = os.path.join(output_dir, f"{basename}_{sheet}.csv")
                df.to_csv(csv_path, index=False)
                print(f"Converted: {csv_path}")
        except Exception as e:
            print(f"ERROR: {basename} - {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python batch_process.py <action> <input_dir> [output_dir]")
        print("Actions: read, to-csv")
        sys.exit(1)

    action = sys.argv[1]
    input_dir = sys.argv[2]
    output_dir = sys.argv[3] if len(sys.argv) > 3 else None

    if action == "read":
        batch_read(input_dir, output_dir)
    elif action == "to-csv":
        batch_convert_csv(input_dir, output_dir)
    else:
        print(f"Unknown action: {action}")
