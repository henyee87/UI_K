# UI-K Audit Assistant

A comprehensive, AI-powered audit assistant tailored for the Malaysian market (MPERS/MFRS). This project provides a full-stack solution for generating, managing, and viewing audit working papers, financial statements, and engagement trackers.

Built on the [Anthropic Channels](https://code.claude.com/docs/en/channels) architecture — Claude Code runs as the primary process and UI-K operates as an MCP channel server, providing a multi-user web chat interface.

## Key Features

- **Automated Working Papers**: Generates full A-H audit sections with `{{variable}}` placeholders for consistency.
- **Financial Statement Engine**: Produces MPERS-compliant `.docx` financial statements and TB-to-FS mapping Excel files.
- **Interactive Viewer**: A web-based dashboard to review working papers, manage PBC (Provided by Client) checklists, and track audit queries.
- **Professional UI**: A modern, corporate chat interface for multi-user collaboration with parallel task processing.
- **Malaysian Context**: Built-in expertise for ISA, Companies Act 2016, and Income Tax Act 1967.
- **11 Audit Skills**: Sampling, materiality, risk assessment, fraud risk, financial statements, templates, and more.

## Architecture

```
Claude Code (primary process — smart router)
    |
    +-- spawns --> UI-K Channel Server (MCP over stdio)
    |                  |
    |                  +-- runs --> Express + WebSocket on port 8080
    |                                   |
    |                                   +-- serves --> Web Chat UI (browser)
    |
    +-- dispatches --> Worker #1 (claude -p subprocess) ──> streams response to User A
    +-- dispatches --> Worker #2 (claude -p subprocess) ──> streams response to User B
    +-- dispatches --> Worker #N (concurrent, no queue)
```

### Parallel Worker Architecture

The system runs in **parallel mode** — multiple users are served concurrently with no queuing bottleneck:

1. **Router** (Claude Code main process) receives each message via MCP notification and classifies it in <5 seconds
2. **Simple messages** (greetings, short questions) → router replies directly
3. **Complex tasks** (file processing, research, document generation) → router dispatches a **worker subprocess** (`claude -p`) that runs independently and streams responses back to the specific user
4. **Workers run in parallel** — each user's task gets its own subprocess with full tool access. No user waits for another user's task to complete.

| Component | File | Role |
|-----------|------|------|
| **Router** | Claude Code main process | Fast message classification & dispatch (<5s per message) |
| **Channel** | `channel.mjs` | MCP bridge between web UI and router |
| **Web Server** | `web.mjs` | Auth, file uploads, WebSocket, engagement viewer |
| **Workers** | `workers.mjs` | Spawns/manages concurrent `claude -p` subprocesses |
| **Frontend** | `public/index.html` | Chat UI with multi-user support |

Messages flow: Browser → WebSocket → Web Server → Channel → MCP notification → Router → `dispatch_worker` → Worker subprocess → streams back → WebSocket → Browser

## Prerequisites

Before cloning and running, ensure you have:

### 1. Claude Code CLI (required)
Install Claude Code globally:
```bash
npm install -g @anthropic-ai/claude-code
```
- **Version**: v2.1.80 or later (Channels support)
- **Authentication**: Must be logged in via `claude.ai` account (run `claude` once to authenticate)
- Console/API key auth is **not** supported for Channels

### 2. Node.js (required)
- **Version**: v18.0.0 or later (ESM support required)
- Download: https://nodejs.org/

### 3. Python 3.8+ (required for audit document generation)
- Download: https://www.python.org/
- Required packages: `openpyxl`, `python-docx`

### 4. Windows (recommended)
- The startup scripts (`.bat`) are Windows-specific
- PowerShell is used for zip/unzip operations
- Linux/macOS: adapt the startup command manually (see below)

## Installation

### Step 1: Clone the repository
```bash
git clone https://github.com/WeiKhjan/UI_K.git
cd UI_K
git checkout UI-K-Audit-Assistant
```

### Step 2: Install Node.js dependencies
```bash
npm install
```
This installs: `express`, `ws`, `better-sqlite3`, `@modelcontextprotocol/sdk`, `zod`

### Step 3: Install Python dependencies
```bash
pip install openpyxl python-docx
```

### Step 4: Authenticate Claude Code (first time only)
```bash
claude
```
Follow the prompts to log in with your claude.ai account. Exit after authentication.

## Running the Application

### Quick Start (Windows)
Double-click or run from terminal:
```bash
START_UIK.bat
```

### Manual Start
```bash
claude --dangerously-load-development-channels server:ui-k-channel --model opus --dangerously-skip-permissions
```

### What happens on startup:
1. Claude Code starts and reads `.mcp.json`
2. It spawns `UI_K/channel.mjs` as an MCP subprocess
3. The channel starts the web server on `http://localhost:8080`
4. Open your browser and navigate to `http://localhost:8080`

### Configuration

| Environment Variable | Default | Description |
|---------------------|---------|-------------|
| `UI_K_PASSWORD` | `changeme` | Password for the web chat UI |
| `PORT` | `8080` | Web server port |

Set these before running:
```bash
set UI_K_PASSWORD=your-secure-password
claude --dangerously-load-development-channels server:ui-k-channel --model opus --dangerously-skip-permissions
```

### Model Selection

The AI model is fixed at startup via the `--model` flag:
- `--model opus` — Claude Opus 4.6 (1M context, best quality, highest cost)
- `--model sonnet` — Claude Sonnet 4.6 (200K context, good balance)
- `--model haiku` — Claude Haiku 4.5 (200K context, fastest, cheapest)

To change the model, restart Claude Code with a different `--model` flag.

## Usage

### Web Chat Interface
1. Open `http://localhost:8080` in your browser
2. Enter the password and your display name
3. Start chatting — ask Claude to generate audit working papers, review documents, etc.

### Chat Commands (zero token cost)
| Command | Action |
|---------|--------|
| `/context` | Show session info (message count, uptime) |
| `/usage` | Show usage statistics |

### Starting an Audit Engagement
Upload your client's trial balance (`.xlsx`) and type:
```
Please start the audit for this client
```
Claude will automatically:
1. Read and parse the uploaded files
2. Generate `master_data.json` (single source of truth)
3. Calculate materiality
4. Perform risk assessment
5. Generate all working papers (A-H sections)
6. Generate financial statements (`.docx`)
7. Create PBC checklist and query log
8. Package everything with an interactive HTML viewer

### Auditor Dashboard
Visit `http://localhost:8080/dashboard` to see all engagements with a visual overview.

### Working Papers Viewer
Each engagement gets an interactive HTML viewer at `http://localhost:8080/AWP_[ClientName]_FYE[Year]/` with:
- Live `{{variable}}` resolution from `master_data.json`
- Review notes and sign-off tracking
- Document downloads (`.docx`, `.xlsx`)

## Project Structure

```
.
├── .claude/
│   ├── settings.local.json    # Claude Code permissions
│   └── skills/                # 11 audit skills
│       ├── audit-working-papers/
│       ├── audit-sampling/
│       ├── audit-templates/
│       ├── embed-attachment/
│       ├── fraud-risk-assessment/
│       ├── fs-docx/
│       ├── materiality-assessment/
│       ├── pbc-query-management/
│       ├── risk-assessment/
│       ├── skill-creation/
│       └── working-papers-viewer/
├── .mcp.json                  # MCP server registration
├── CLAUDE.md                  # Project instructions for Claude
├── Clients/                   # Engagement output (gitignored)
│   └── AWP_[Client]_FYE[Year]/
├── START_UIK.bat              # One-click launcher (Windows)
├── channel.mjs                # MCP channel server (entry point, smart router)
├── web.mjs                    # Express + WebSocket server
├── workers.mjs                # Parallel worker subprocess manager
├── server.js                  # Legacy CLI-spawn server (single-process, backup)
├── package.json
├── public/
│   └── index.html             # Chat UI frontend
├── uploads/                   # Temporary file storage (gitignored)
└── README.md
```

## Deliverables Per Engagement

For every audit engagement, the system generates:

| Category | Files |
|----------|-------|
| Planning (A) | Engagement letter, planning memo, entity understanding, risk assessment, audit strategy, time budget |
| Internal Control (B) | ICQ, journal entry testing, walkthrough, control deficiencies |
| Assets (C) | PPE, investments, inventory, receivables, bank, tax recoverable |
| Liabilities & Equity (D) | Share capital, reserves, borrowings, payables, deferred tax |
| Income Statement (E) | Revenue, COGS, expenses (with sampling sub-WPs) |
| Completion (F) | Going concern, subsequent events, RPT, analytical review, summary of differences, MRL |
| Financial Statements (G) | MPERS `.docx` with SOFP/SOCI/SOCE/SOCF/Notes + TB-to-FS mapping `.xlsx` |
| Engagement Tracker (H) | PBC checklist, query log, dashboard (`.md` + `.xlsx`) |
| Templates | T1-T16 `.docx` signing documents (engagement letters, confirmations, MRL, etc.) |

## Troubleshooting

### "Channel not found" or "blocked by org policy"
- Ensure Claude Code v2.1.80+ is installed: `claude --version`
- Ensure you're using `--dangerously-load-development-channels` flag
- Ensure `.mcp.json` exists at the project root with the `ui-k-channel` entry

### Web UI not loading at localhost:8080
- Check that Claude Code successfully spawned the channel (look for `[UI-K Channel] Web UI: http://localhost:8080` in stderr)
- Ensure port 8080 is not in use by another process
- Try setting a different port: `set PORT=3000`

### Claude not responding to messages
- Check the Claude Code terminal for errors
- Ensure `--dangerously-skip-permissions` is set (required for file operations)
- The router has a 60-second safety timeout — if classification hangs, the task is auto-dispatched as a worker
- Each worker has a 30-minute timeout — if a worker hangs, it is killed and the user is notified

### "better-sqlite3" install fails
This native module requires build tools:
- Windows: Install [Visual Studio Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/) with "Desktop development with C++"
- Or use: `npm install --build-from-source`

### Legacy mode (CLI spawn, no Channels)
If Channels doesn't work, fall back to the legacy server:
```bash
node server.js
```
This uses the original CLI-spawn approach (streams responses, model toggle, cost tracking).

## Disclaimer

*This is a tool for audit practitioners. All generated documents are draft templates and MUST be reviewed and signed by a qualified engagement partner. This tool does not constitute a professional opinion.*
