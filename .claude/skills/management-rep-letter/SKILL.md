---
name: management-rep-letter
description: Update management representation letter templates with firm and client details
---

# Management Representation Letter Updater

## Purpose

Update a management representation letter (.docx) template by replacing placeholder details with actual firm and client information.

## Usage

```
/management-rep-letter [filepath]
```

The user provides:
1. **A .docx template** — uploaded or specified by path
2. **Firm details** — auditor firm name, AF number, and address
3. **Client details** — client entity name, AF number (if applicable), and address

## Workflow

### Step 1: Read the Template

Use `python-docx` to read the uploaded `.docx` file (do NOT use the Read tool for `.docx`):

```python
from docx import Document
doc = Document('<filepath>')
for i, para in enumerate(doc.paragraphs):
    print(f'{i}: {para.text}')
```

### Step 2: Identify and Replace Placeholders

Common placeholders to look for and replace:

| Placeholder | Replace With |
|---|---|
| `[ON CLIENT LETTERHEAD]` | Client name and address |
| `[FIRM NAME]` | Auditor firm name (with AF number) |
| `[FIRM ADDRESS]` | Auditor firm address |
| `[Date]` or date placeholders | Keep as-is unless user specifies |
| Entity name throughout (e.g., "ABC Sdn. Bhd.") | Client entity name |
| Related party names (e.g., "ABC Holding Co., Ltd") | Updated holding/related company names if provided |

### Step 3: Replace Using Run-Level Text

Preserve formatting by replacing at the run level:

```python
for para in doc.paragraphs:
    for run in para.runs:
        run.text = run.text.replace('<old>', '<new>')
```

### Step 4: Save and Deliver

Save with timestamp to `UI_K/uploads/` and provide download link:

```python
import time
timestamp = int(time.time() * 1000)
filename = f'{timestamp}-F7_Management_Representation_Letter.docx'
doc.save(f'UI_K/uploads/{filename}')
```

Return: `[Download F7_Management_Representation_Letter.docx](/uploads/{timestamp}-F7_Management_Representation_Letter.docx)`

## Important Notes

- **Always preserve original formatting** — use run-level replacement, not paragraph-level
- **Ask the user** if they want related party names, director names, or financial figures updated
- **Do not modify** financial figures, dates, or ISA references unless explicitly requested
- **Malaysian conventions**: Use RM for currency, DD/MM/YYYY for dates
- After replacement, print a summary of all changes made for user verification
