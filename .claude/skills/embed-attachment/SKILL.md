---
name: embed-attachment
description: Embed .docx/.pdf attachments into audit working papers with inline WYSIWYG preview and downloadable link. Use when the user asks to attach a document to a working paper, embed a preview, or add a download link for a .docx/.pdf file within a markdown working paper.
user-invocable: true
argument-hint: "[wp_ref] [filename]"
---

# Embed Attachment in Working Paper

Embeds a `.docx` or `.pdf` attachment into a markdown working paper with:
1. **Downloadable link** — styled button that triggers browser download via the viewer's static file server
2. **WYSIWYG inline preview** — full document content rendered as formatted HTML at the bottom of the working paper

## When to Use

- After generating a `.docx` document (engagement letter, confirmation, MRL, etc.)
- When the user asks to "attach", "embed", "preview", or "link" a document in a working paper
- During full engagement generation, for any working paper that has a companion `.docx` file

## How It Works

The audit viewer (`server.py`) serves all files in the engagement folder as static files via `SimpleHTTPRequestHandler`. This means any `.docx` or `.pdf` file is accessible via its relative path from the engagement root (e.g., `A_Planning/A1_Engagement_Letter.docx`).

### Step 1: Add the Download Button

Insert a styled download link in the working paper markdown. Place it just before the WYSIWYG preview section.

**Template:**

```html
<p style="margin: 15px 0;">
<a href="[FOLDER]/[FILENAME]" download style="display: inline-block; padding: 10px 20px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#11015; Download [FILENAME]</a>
</p>
```

**Variables:**
- `[FOLDER]` — the section folder (e.g., `A_Planning`, `F_Completion`, `C_Assets`)
- `[FILENAME]` — the .docx or .pdf filename (e.g., `A1_Engagement_Letter.docx`)

**Example:**
```html
<p style="margin: 15px 0;">
<a href="A_Planning/A1_Engagement_Letter.docx" download style="display: inline-block; padding: 10px 20px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#11015; Download A1_Engagement_Letter.docx</a>
</p>
```

### Step 2: Add the WYSIWYG Inline Preview

Render the full document content as HTML within a styled `<div>` container that visually resembles a printed page. This goes at the **bottom** of the working paper markdown.

**Container Template:**

```html
<div style="border: 1px solid #ccc; padding: 30px 40px; margin: 20px 0; background: #fff; font-family: 'Times New Roman', serif; line-height: 1.6; max-width: 800px;">

<!-- Document content goes here using <p>, <strong>, <br>, &emsp; etc. -->
<!-- Use {{variable}} placeholders for dynamic data from master_data.json -->

</div>
```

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

<p style="margin: 15px 0;">
<a href="[FOLDER]/[FILENAME]" download style="display: inline-block; padding: 10px 20px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#11015; Download [FILENAME]</a>
</p>

***

<div style="border: 1px solid #ccc; padding: 30px 40px; margin: 20px 0; background: #fff; font-family: 'Times New Roman', serif; line-height: 1.6; max-width: 800px;">

<!-- Full document content here -->

</div>
```

## Common Document Types & Their Mappings

| Document | Working Paper | Folder | Typical Filename |
|----------|--------------|--------|------------------|
| Engagement Letter | A1 | A_Planning | A1_Engagement_Letter.docx |
| Related Co Confirmation | C5 | C_Assets | C5_Confirmation_Related_Company.docx |
| Director Confirmation | C5 | C_Assets | C5_Confirmation_Director.docx |
| Bank Confirmation | C9 | C_Assets | C9_Confirmation_Bank.docx |
| Holding Co Confirmation | D5 | D_Liabilities_Equity | D5_Confirmation_Holding_Company.docx |
| Creditor Confirmation | D7 | D_Liabilities_Equity | D7_Confirmation_Creditor.docx |
| Legal Confirmation | F4 | F_Completion | F4_Confirmation_Legal.docx |
| Management Rep Letter | F7 | F_Completion | F7_Management_Representation_Letter.docx |
| Financial Statements | G1 | G_Financial_Statements | [Company] - FS FYE [Year].docx |
| TB-to-FS Mapping | G1 | G_Financial_Statements | [Company] - TB to FS Mapping FYE [Year].xlsx |

**Confirmation letters must be pre-populated** with actual GL balances and transaction listings extracted from the source ledger file. Do NOT generate empty confirmations — include all individual transactions with dates, references, descriptions, and amounts. This is done during initial engagement generation (Step 5).

**G1 WYSIWYG previews:** The FS .docx preview should render the SOFP and SOCI as inline HTML tables with `{{variable}}` placeholders. The TB-to-FS mapping .xlsx preview should render the full account-by-account mapping with every TB code, including individual expense accounts (9xx-xxxx), plus a reconciliation summary at the bottom.

## Important Notes

- The download link works because `server.py` extends `SimpleHTTPRequestHandler`, which serves all static files from the engagement root directory
- Always use `{{variable}}` placeholders in the WYSIWYG preview for dynamic data — the HTML viewer resolves these at runtime from `master_data.json`
- The `download` attribute on the `<a>` tag forces the browser to download instead of navigating
- For documents with formal opinion/attestation language, always include the DRAFT TEMPLATE disclaimer
- The WYSIWYG preview is a **read-only visual representation** — edits should be made to the .docx file, not the markdown preview
- Keep the preview content synchronized with the .docx content — if the .docx is regenerated, update the preview too
- **Sign-off status dots** in the sidebar reflect the working paper's sign-off state:
  - No dot = not signed off
  - **Yellow dot** = prepared (signed off by preparer, awaiting review)
  - **Green dot** = reviewed (signed off by reviewer)
  - The dots are driven by the `<!-- SIGNOFF:... -->` comment at the end of each `.md` file and update in real-time
