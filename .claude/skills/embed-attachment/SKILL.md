---
name: embed-attachment
description: Embed .docx/.pdf attachments into audit working papers with inline WYSIWYG preview and downloadable link. Use when the user asks to attach a document to a working paper, embed a preview, or add a download link for a .docx/.pdf file within a markdown working paper.
user-invocable: true
argument-hint: "[wp_ref] [filename]"
---

# Embed Attachment in Working Paper

Embeds a `.docx`, `.pdf`, or `.xlsx` attachment into a markdown working paper with:
1. **Downloadable link** — styled button that triggers browser download via the viewer's static file server
2. **WYSIWYG inline preview** — full document content (Docx) or table content (Excel) rendered as formatted HTML

## When to Use

- After generating a `.docx` or `.xlsx` document (engagement letter, PBC checklist, query log, etc.)
- When the user asks to "attach", "embed", "preview", or "link" a document in a working paper
- During full engagement generation, for any working paper that has a companion attachment file
- **MANDATORY during `/awp` and `/templates` generation** — every unsigned .docx MUST be embedded into its parent working paper with download link + WYSIWYG preview

## Document Lifecycle: Unsigned → Signed

Every .docx document follows this lifecycle:

### Phase 1: Auto-Embed During Generation
When working papers and templates are generated (`/awp`, `/templates`), every .docx file MUST be **automatically embedded** into its parent working paper with:
- Download button (blue styled link)
- WYSIWYG inline preview (full document content rendered as HTML)
- Status indicator showing **UNSIGNED / DRAFT**

### Phase 2: Signed Document Replacement
When the user uploads a signed version (typically a scanned PDF or signed .docx):
1. **Save the signed file** in the same folder as the unsigned version, named: `[OriginalName]_SIGNED.[ext]`
   - e.g., `C9_Bank_Confirmation_RHB_Bank_SIGNED.pdf`
2. **Update the working paper** markdown:
   - Change the status indicator from UNSIGNED to **SIGNED**
   - Add a second download button for the signed version (green styled)
   - Keep the original unsigned preview for reference (but mark it as superseded)
   - Add a note: "Signed version received on [date]"
3. **Keep the unsigned .docx** — do NOT delete it (needed for audit trail)

#### Signed Document Button Style
```html
<p style="margin: 15px 0;">
<a href="[FOLDER]/[FILENAME]_SIGNED.pdf" download style="display: inline-block; padding: 10px 20px; background: #16a34a; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#9989; Download SIGNED [FILENAME]</a>
</p>
```

#### Status Indicator Patterns
```html
<!-- Unsigned -->
<p style="display: inline-block; padding: 4px 12px; background: #fef3c7; color: #92400e; border-radius: 4px; font-size: 12px; font-weight: bold;">&#9888; UNSIGNED — Pending signature</p>

<!-- Signed -->
<p style="display: inline-block; padding: 4px 12px; background: #dcfce7; color: #166534; border-radius: 4px; font-size: 12px; font-weight: bold;">&#9989; SIGNED — Received [date]</p>
```

## How It Works

The audit viewer (`server.py`) serves all files in the engagement folder as static files. This means any `.docx`, `.pdf`, or `.xlsx` file is accessible via its relative path from the engagement root (e.g., `H_Engagement_Tracker/H1_PBC_Checklist.xlsx`).

### Step 1: Add the Download Button

Insert a styled download link in the working paper markdown.

```html
<p style="margin: 15px 0;">
<a href="[FOLDER]/[FILENAME]" download style="display: inline-block; padding: 10px 20px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#11015; Download [FILENAME]</a>
</p>
```

### Step 2: Add the WYSIWYG Inline Preview

#### For Word (.docx)
Render content within a container styled like a page.

```html
<div style="border: 1px solid #ccc; padding: 30px 40px; margin: 20px 0; background: #fff; font-family: 'Times New Roman', serif; line-height: 1.6; max-width: 800px;">
<!-- Content -->
</div>
```

#### For Excel (.xlsx)
Render the active sheet as a styled HTML table within a scrollable container.

```html
<div style="border: 1px solid #ccc; padding: 20px; margin: 20px 0; background: #fff; max-width: 100%; overflow-x: auto;">
  <div style="overflow-x: auto;">
    <table style="border-collapse: collapse; width: 100%; font-family: Calibri, sans-serif; font-size: 11pt; border: 1px solid #ccc;">
      <!-- Table rows and cells -->
    </table>
  </div>
</div>
```

**Excel Styling Guidelines:**
- Header row: `background-color: #1F4E79; color: #FFFFFF; font-weight: bold;`
- Borders: `1px solid #ccc` for all cells.
- Padding: `4px 8px` for readability.

**Formatting Guidelines:**

| Element | HTML |
|---------|------|
| Section heading | `<p><strong>1.&emsp;Section Title</strong></p>` |
| Body paragraph | `<p>Text content here...</p>` |
| Sub-items (a), (b) | `<p>(a)&emsp;Sub-item text</p>` |
| Sub-sub-items (i), (ii) | `<p>&emsp;&emsp;(i)&emsp;Sub-sub-item text</p>` |
| Centered title | `<p style="text-align: center; font-weight: bold; font-size: 12pt; text-decoration: underline;">TITLE</p>` |
| Signature block | `<p>______________________________<br><strong>[Name]</strong><br>Designation<br>Date: ____________________</p>` |
| Spacing between sections | `<br>` |
| Horizontal rule / page break | `***` (markdown) or `<hr>` |
| Dynamic values | `{{company.name}}`, `{{company.financial_year_end}}`, etc. |

### Step 3: Working Paper Section Structure

Add a new section in the working paper markdown to house the preview. Use this pattern:

```markdown
***

## [N]. [Document Title]

> **DRAFT TEMPLATE — REQUIRES PARTNER REVIEW AND SIGNING**
> *This is a draft template prepared for review. It does not constitute a professional opinion.*

<p style="display: inline-block; padding: 4px 12px; background: #fef3c7; color: #92400e; border-radius: 4px; font-size: 12px; font-weight: bold;">&#9888; UNSIGNED — Pending signature</p>

<p style="margin: 15px 0;">
<a href="[FOLDER]/[FILENAME]" download style="display: inline-block; padding: 10px 20px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#11015; Download [FILENAME]</a>
</p>

***

<div style="border: 1px solid #ccc; padding: 30px 40px; margin: 20px 0; background: #fff; font-family: 'Times New Roman', serif; line-height: 1.6; max-width: 800px;">

<!-- Full document content here -->

</div>
```

## MANDATORY: Complete Document-to-Working-Paper Mapping

Every .docx generated during engagement MUST be embedded into its parent working paper. This is the complete mapping:

### A — Planning
| Document | Working Paper | Folder | Filename |
|----------|--------------|--------|----------|
| Engagement Letter | A1 | A_Planning | A1_Engagement_Letter.docx |

### C — Assets
| Document | Working Paper | Folder | Filename |
|----------|--------------|--------|----------|
| Related Co Confirmation | C5 | C_Assets | C5_Confirmation_Related_Company.docx |
| Director Confirmation | C5 | C_Assets | C5_Confirmation_Director.docx |
| Stock/Inventory Confirmation | C5 (if inventory exists) | C_Assets | C5_Stock_Confirmation.docx |
| Debtor/Loan Confirmation | C6 | C_Assets | C6_Debtor_Confirmation_Template.docx |
| Bank Authorization Letter | C9 | C_Assets | C9_Bank_Authorization_[Bank].docx |
| Bank Confirmation | C9 | C_Assets | C9_Bank_Confirmation_[Bank].docx |

### D — Liabilities & Equity
| Document | Working Paper | Folder | Filename |
|----------|--------------|--------|----------|
| Holding Co Confirmation | D5 | D_Liabilities_Equity | D5_Confirmation_Holding_Company.docx |
| Creditor Confirmation | D8 (or D7) | D_Liabilities_Equity | D8_Creditor_Confirmation_Template.docx |

### F — Completion
| Document | Working Paper | Folder | Filename |
|----------|--------------|--------|----------|
| Director Support Letter | F1 | F_Completion | F1_Director_Support_Letter.docx |
| Legal Confirmation | F2 | F_Completion | F_Legal_Confirmation.docx |
| Audit Adjustments | F6 | F_Completion | F6_Audit_Adjustments.docx |
| Uncorrected Differences | F6 | F_Completion | F6_Uncorrected_Differences.docx |
| Management Rep Letter | F7 | F_Completion | F7_Management_Representation.docx |
| Management Letter (ISA 265) | F8 | F_Completion | F_Management_Letter.docx |

### G — Financial Statements
| Document | Working Paper | Folder | Filename |
|----------|--------------|--------|----------|
| Financial Statements | G1 | G_Financial_Statements | [Company] - FS FYE [Year].docx |
| TB-to-FS Mapping | G1 | G_Financial_Statements | [Company] - TB to FS Mapping FYE [Year].xlsx |

### H — Engagement Tracker
| Document | Working Paper | Folder | Filename |
|----------|--------------|--------|----------|
| PBC Request Letter | H1 | H_Engagement_Tracker | H1_PBC_Request_Letter.docx |
| PBC Checklist (Excel) | H1 | H_Engagement_Tracker | H1_PBC_Checklist.xlsx |
| Query Log (Excel) | H2 | H_Engagement_Tracker | H2_Query_Log.xlsx |

**Confirmation letters must be pre-populated** with actual GL balances and transaction listings extracted from the source ledger file. Do NOT generate empty confirmations — include all individual transactions with dates, references, descriptions, and amounts. This is done during initial engagement generation (Step 5).

**G1 WYSIWYG previews:** The FS .docx preview should render the SOFP and SOCI as inline HTML tables with `{{variable}}` placeholders. The TB-to-FS mapping .xlsx preview should render the full account-by-account mapping with every TB code, including individual expense accounts (9xx-xxxx), plus a reconciliation summary at the bottom.

## Signed Document Replacement Workflow

When the user uploads a signed document (e.g., "here's the signed bank confirmation"):

### Step 1: Identify the Document
Match the uploaded file to the correct .docx and working paper using the mapping table above.

### Step 2: Save the Signed File
```
[OriginalFolder]/[OriginalName]_SIGNED.[ext]
```
Example: `C_Assets/C9_Bank_Confirmation_RHB_Bank_SIGNED.pdf`

### Step 3: Update the Working Paper
In the parent `.md` file, find the embedded section for this document and:

1. **Change the status indicator** from UNSIGNED to SIGNED:
```html
<!-- BEFORE -->
<p style="display: inline-block; padding: 4px 12px; background: #fef3c7; color: #92400e; border-radius: 4px; font-size: 12px; font-weight: bold;">&#9888; UNSIGNED — Pending signature</p>

<!-- AFTER -->
<p style="display: inline-block; padding: 4px 12px; background: #dcfce7; color: #166534; border-radius: 4px; font-size: 12px; font-weight: bold;">&#9989; SIGNED — Received [date]</p>
```

2. **Add a green download button** for the signed version ABOVE the existing blue button:
```html
<p style="margin: 15px 0;">
<a href="[FOLDER]/[FILENAME]_SIGNED.pdf" download style="display: inline-block; padding: 10px 20px; background: #16a34a; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#9989; Download SIGNED Version</a>
</p>
```

3. **Keep the original unsigned download** button and WYSIWYG preview (for audit trail), but add a note:
```html
<p style="font-size: 11px; color: #94a3b8; margin-top: 8px;"><em>Original unsigned draft retained for audit trail:</em></p>
```

### Step 4: Mirror to UI_K
Copy the updated `.md` file and the new signed file to `UI_K/Clients/` so the hosted viewer reflects the change.

## Important Notes

- The download link works because `server.py` extends `SimpleHTTPRequestHandler`, which serves all static files from the engagement root directory
- Always use `{{variable}}` placeholders in the WYSIWYG preview for dynamic data — the HTML viewer resolves these at runtime from `master_data.json`
- The `download` attribute on the `<a>` tag forces the browser to download instead of navigating
- For documents with formal opinion/attestation language, always include the DRAFT TEMPLATE disclaimer
- The WYSIWYG preview is a **read-only visual representation** — edits should be made to the .docx file, not the markdown preview
- Keep the preview content synchronized with the .docx content — if the .docx is regenerated, update the preview too
- **Never delete unsigned originals** — they form part of the audit trail even after signed versions are received
- **Sign-off status dots** in the sidebar reflect the working paper's sign-off state:
  - No dot = not signed off
  - **Yellow dot** = prepared (signed off by preparer, awaiting review)
  - **Green dot** = reviewed (signed off by reviewer)
  - The dots are driven by the `<!-- SIGNOFF:... -->` comment at the end of each `.md` file and update in real-time
