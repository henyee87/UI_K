---
name: working-papers-viewer
description: Generate interactive HTML viewer, server, and START_VIEWER.bat for audit working papers. Use when the user requests /viewer, asks to set up the audit viewer, or when completing an engagement and the HTML viewer needs to be generated or updated.
user-invocable: true
---

# Working Papers Viewer

## Requirement

**EVERY engagement MUST have these 4 files:**
1. `audit_viewer.html` - Interactive HTML viewer with full feature set
2. `server.py` - Python local server with API endpoints
3. `START_VIEWER.bat` - Batch file to launch the viewer
4. `master_data.json` - Shared variable data for the engagement

## When to Generate

| Trigger | Action |
|---------|--------|
| New engagement created | Generate all 4 files from templates |
| New working paper created | Add to sections array in HTML, regenerate |
| Working paper deleted | Remove from sections array, regenerate |
| New section/folder added | Add new section object, regenerate |
| Content updated only | No regeneration needed (auto-loads via server) |
| Final submission | Full regeneration and QC check |

## File Templates

Each template is a **separate file** in this skill folder. Read the template file, replace placeholders, and write the result directly to the engagement folder. **Do NOT add any content before or after the template content.**

| Template File | Output File | Description |
|---------------|-------------|-------------|
| `server.py.template` | `server.py` | Python HTTP server |
| `START_VIEWER.bat.template` | `START_VIEWER.bat` | Batch launcher |
| `audit_viewer.html.template` | `audit_viewer.html` | Interactive HTML viewer |
| `master_data.json.template` | `master_data.json` | Variable store (only if not already generated) |

### Template details:

1. **`server.py`** - Python server with endpoints:
   - `GET /api/master` - Read master_data.json
   - `PUT /api/master` - Save master data with timestamp
   - `PUT /api/save` - Save edited markdown files
   - `PUT /api/upload` - Upload .docx/.pdf files (base64 encoded)
   - `GET /api/attachments` - List all .docx/.pdf files across section folders
   - `POST /api/chat` - Proxy to Anthropic API (tool-use support)
   - `GET /api/files` - List all markdown files
   - `GET /api/skills` / `GET /api/skills/{id}` - Read skill documents
   - No-cache headers on all responses
   - ThreadingHTTPServer on port 8000

2. **`START_VIEWER.bat`** - Batch launcher:
   - Display: Company name, company number, FYE, reporting framework
   - Deliverables list: Sections A-G
   - Runs `python server.py` on port 8000
   - Auto-opens browser to `audit_viewer.html`

3. **`audit_viewer.html`** - Full-featured viewer (~3000 lines):
   - Variable system (`{{variable_name}}` with modifiers)
   - Inline variable editing (click-to-edit popovers)
   - Master data editor (full-page, tab-based)
   - File navigation with collapsible A-G sections
   - Edit mode (Toast UI WYSIWYG editor)
   - Sign-off system (preparer + reviewer)
   - Sign-off status dots in sidebar navigation:
     - **Yellow dot** = Prepared (signed off by preparer, not yet reviewed)
     - **Green dot** = Reviewed (signed off by reviewer)
     - No dot = Not yet signed off
     - Dots update in real-time after sign-off or bulk sign-off
   - Risk level and result color coding in tables:
     - **Low / Normal** = light green background (#dcfce7)
     - **Moderate** = light yellow background (#fef9c3)
     - **High / Abnormal** = light red background (#fee2e2)
     - Auto-applied to table cells containing exact text (Low, Moderate, High, Normal, Abnormal)
   - Risk assessment table fixed column widths:
     - Tables with Assertion/IR/CR/RMM headers auto-detected and set to `table-layout: fixed`
     - Column widths: Assertion 14%, IR 7%, CR 7%, RMM 9%, Key Risk 33%, Audit Response 30%
     - Text wraps within fixed columns for consistent visual alignment
   - Clickable WP Ref cross-references: `[C1](#awp:C1)` format links navigate to the target working paper in the sidebar
   - Review notes (text selection → highlight → modal)
   - Cross-file review summary
   - Bulk sign-off
   - Download All (standalone offline HTML)
   - Download Unsigned Docs — collects all .docx/.pdf files across engagement folders into a single flat zip (no subfolders) for client distribution (confirmations, engagement letter, MRL, etc.). Uses `/api/attachments` endpoint to discover files and JSZip to generate the zip client-side.
   - AI chat agent (tool-use, skills integration)
   - Attachment cards for embedded .docx/.pdf documents
   - Document status tracking (unsigned → sent → signed)
   - WYSIWYG document preview (docx-preview + JSZip for .docx, pdf.js for .pdf)
   - Upload signed PDF directly from attachment card
   - H1 auto-summary of all document statuses across WPs
   - Search with Ctrl+F shortcut
   - Draggable resizer

## CDN Dependencies

The viewer loads these libraries from CDN (no npm install needed):

| Library | Version | Purpose |
|---------|---------|---------|
| Toast UI Editor | 3.2.2 | WYSIWYG markdown editing |
| Marked.js | Latest | Markdown to HTML rendering |
| pdf.js | 3.11.174 | PDF page rendering for signed document previews |
| JSZip | 3.10.1 | Required by docx-preview to unzip .docx files |
| docx-preview | 0.3.3 | Renders .docx files as HTML for WYSIWYG preview |

**Load order matters:** JSZip must be loaded before docx-preview.

4. **`master_data.json`** - Variable store:
   - Company identity (name, reg no, FYE, framework)
   - Key financial figures (revenue, assets, liabilities)
   - Audit information (firm, partner, materiality)

## Audit Section Structure

| Section | Folder | Description |
|---------|--------|-------------|
| A | A_Planning | Planning & risk assessment |
| B | B_Internal_Control | Internal control evaluation |
| C | C_Assets | Assets testing (PPE, receivables, bank, inventory) |
| D | D_Liabilities_Equity | Liabilities & equity testing |
| E | E_Income_Statement | Revenue & expenses testing |
| F | F_Completion | Going concern, subsequent events, related parties |
| G | G_Financial_Statements | Financial statements (.docx) and TB-to-FS mapping |

## Variable System

### master_data.json Format

`master_data.json` uses a **nested domain structure** (grouped by section: `company`, `sofp`, `soci`, `audit`, etc.). The `server.py` **auto-transforms** this into the flat `{variables, categories}` format the viewer expects at runtime. See `AWP_REFERENCE.md` for the full schema.

### Variable Placeholders (Dot Notation)

Working paper `.md` files use **dot-notation** `{{section.key}}` syntax matching the JSON path:

**All monetary figures are rounded to the nearest dollar (no decimal places).** Values in `master_data.json` should be stored as whole numbers. The viewer's `formatNumber()` uses `maximumFractionDigits: 0`.

| Modifier | Example | Output |
|----------|---------|--------|
| (none) | `{{soci.revenue}}` | 1,234,567 |
| `rm` | `{{soci.revenue\|rm}}` | RM 1,234,567 |
| `bracket` | `{{soci.loss_before_tax\|bracket}}` | (1,234) if negative |
| `rm_bracket` | `{{soci.loss_before_tax\|rm_bracket}}` | RM (1,234) if negative |
| `nil` | `{{sofp.current_liabilities.trade_payables\|nil}}` | NIL if zero |
| `text` | `{{company.name\|text}}` | Plain text |
| `raw` | `{{sofp.total_assets\|raw}}` | Raw number |

**Leaf aliases** are auto-generated, so `{{total_assets}}` also works alongside `{{sofp.total_assets}}` (first-come wins for duplicates).

**Special variable:** `{{current_date}}` — auto-injected by server.py as today's date.

### Auto-Transform (server.py)

The `server.py` template includes a `_transform_master_data()` method that:
1. **Detects format** — if `master_data.json` has no `variables` key, it's nested domain format
2. **Flattens** nested keys into dot-notation: `company.name`, `sofp.total_assets`, `audit.materiality.planning_materiality`
3. **Auto-detects types** — numbers get `format: "number"`, strings get `format: "text"`
4. **Creates leaf aliases** — `total_assets` → same as `sofp.total_assets`
5. **Injects `current_date`** — today's date as a text variable
6. If master_data.json is already in flat `{variables, categories}` format, serves it as-is

## Generation Instructions

When generating viewer files for a client:

1. **Read** each `.template` file from this skill folder using the Read tool
2. **Replace** all placeholders: `[CLIENT_NAME]`, `[COMPANY_NUMBER]`, `[FYE_DATE]`, `[FYE_YEAR]`, `[REPORTING_FRAMEWORK]`, `[AUDITOR_FIRM]`
3. **Write** the result to the engagement folder using the Write tool — output the template content ONLY, with no markdown fences, no preamble, no trailing content
4. Sidebar auto-discovers files from `/api/files` — no manual sections array update needed
5. `master_data.json` should already exist from Step 2 — only use the template if creating a fresh one
6. **Verify** all 4 files are generated in the client's engagement folder

**CRITICAL:** The output files must contain ONLY the template content with placeholders replaced. Do NOT wrap in code fences, do NOT append other template content, do NOT add markdown headers.
