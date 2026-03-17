# UI-K Audit Assistant

A comprehensive, AI-powered audit assistant tailored for the Malaysian market (MPERS/MFRS). This project provides a full-stack solution for generating, managing, and viewing audit working papers, financial statements, and engagement trackers.

## 🚀 Key Features

- **Automated Working Papers**: Generates full A-H audit sections with `{{variable}}` placeholders for consistency.
- **Financial Statement Engine**: Produces MPERS-compliant `.docx` financial statements and TB-to-FS mapping Excel files.
- **Interactive Viewer**: A web-based dashboard to review working papers, manage PBC (Provided by Client) checklists, and track audit queries.
- **Professional UI**: A modern, corporate chat interface for multi-user collaboration.
- **Malaysian Context**: Built-in expertise for ISA, Companies Act 2016, and Income Tax Act 1967.

## 🛠️ Components

- **Root Project**: Contains the core logic, audit skills, and client engagement data (`Clients/`).
- **UI_K**: The web frontend and Express/WebSocket server for the chat interface.
- **Skills**: Specialized AI capabilities for sampling, materiality, risk assessment, and more.

## 📦 Deliverables

For every engagement, the system generates:
- Full set of Working Papers (Sections A–H)
- `master_data.json` (Single Source of Truth)
- Audited Financial Statements (`.docx`)
- TB to FS Mapping (`.xlsx`)
- PBC Checklist & Query Log (`.md` and `.xlsx`)
- Standard Audit Templates (Engagement letters, Confirmations, etc.)

## 🚦 Getting Started

### Prerequisites
- Node.js
- Python 3.8+ (with `openpyxl`, `python-docx`)
- PowerShell (for automation scripts)

### Installation
1. Clone the repository.
2. Install Node dependencies:
   ```bash
   cd UI_K
   npm install
   ```
3. Install Python dependencies:
   ```bash
   pip install openpyxl python-docx
   ```

### Running the Application
Use the provided batch file for a one-click launch:
```bash
START_AUDITOR.bat
```
This starts the Node server, Cloudflare tunnel (if configured), and the audit processing engine.

## ⚖️ Disclaimer

*This is a tool for audit practitioners. All generated documents are draft templates and MUST be reviewed and signed by a qualified partner.*
