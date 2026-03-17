const express = require('express');
const http = require('http');
const { WebSocketServer } = require('ws');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');
const Database = require('better-sqlite3');

const PORT = process.env.PORT || 8080;
const PASSWORD = process.env.UI_K_PASSWORD || 'changeme';
const MAX_HISTORY = 100;
const UPLOAD_DIR = path.join(__dirname, 'uploads');
if (!fs.existsSync(UPLOAD_DIR)) fs.mkdirSync(UPLOAD_DIR, { recursive: true });

// ── SQLite Logging ────────────────────────────────────────────────
const DB_PATH = path.join(__dirname, 'logs.db');
const db = new Database(DB_PATH);
db.pragma('journal_mode = WAL');
db.pragma('synchronous = NORMAL');

db.exec(`
  CREATE TABLE IF NOT EXISTS logs (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    ts          TEXT    DEFAULT (strftime('%Y-%m-%d %H:%M:%f','now','localtime')),
    level       TEXT    NOT NULL DEFAULT 'info',
    category    TEXT    NOT NULL,
    username    TEXT,
    session_id  TEXT,
    message     TEXT    NOT NULL,
    data        TEXT
  );
  CREATE INDEX IF NOT EXISTS idx_logs_ts       ON logs(ts);
  CREATE INDEX IF NOT EXISTS idx_logs_category ON logs(category);
  CREATE INDEX IF NOT EXISTS idx_logs_level    ON logs(level);
  CREATE INDEX IF NOT EXISTS idx_logs_session  ON logs(session_id);
`);

const logInsert = db.prepare(`
  INSERT INTO logs (level, category, username, session_id, message, data)
  VALUES (@level, @category, @username, @session_id, @message, @data)
`);

function log(level, category, message, extra = {}) {
  const { username = null, session_id = null, data = null } = extra;
  try {
    logInsert.run({
      level,
      category,
      username,
      session_id,
      message,
      data: data != null ? (typeof data === 'string' ? data : JSON.stringify(data)) : null,
    });
  } catch (e) { /* don't let logging crash the server */ }
  // Also keep console output for live tailing
  const tag = `[${level.toUpperCase()}] [${category}]`;
  const userTag = username ? ` [${username}]` : '';
  console.log(`${tag}${userTag} ${message}`);
}

// ── Express Setup ─────────────────────────────────────────────────
const app = express();
app.use(express.static(path.join(__dirname, 'public')));
// Serve uploaded images for display in chat
app.use('/uploads', express.static(UPLOAD_DIR));
// Serve audit engagement folders for download
const CLIENTS_DIR = path.join(__dirname, '..', 'Clients');
if (!fs.existsSync(CLIENTS_DIR)) fs.mkdirSync(CLIENTS_DIR, { recursive: true });
app.use('/downloads', express.static(CLIENTS_DIR));

// ── Logs Viewer API ───────────────────────────────────────────────
app.get('/api/logs', (req, res) => {
  const authPw = req.query.password || req.headers['x-password'];
  if (authPw !== PASSWORD) return res.status(401).json({ error: 'Unauthorized' });

  const limit    = Math.min(parseInt(req.query.limit) || 100, 1000);
  const offset   = parseInt(req.query.offset) || 0;
  const level    = req.query.level;    // filter: info, warn, error
  const category = req.query.category; // filter: auth, upload, claude, ws, queue, server
  const search   = req.query.search;   // free-text search in message

  let sql = 'SELECT * FROM logs WHERE 1=1';
  const params = {};
  if (level)    { sql += ' AND level = @level';          params.level = level; }
  if (category) { sql += ' AND category = @category';    params.category = category; }
  if (search)   { sql += ' AND message LIKE @search';    params.search = `%${search}%`; }
  sql += ' ORDER BY id DESC LIMIT @limit OFFSET @offset';
  params.limit = limit;
  params.offset = offset;

  const rows = db.prepare(sql).all(params);
  const countSql = 'SELECT COUNT(*) as total FROM logs';
  const { total } = db.prepare(countSql).get();
  res.json({ total, rows });
});

app.get('/api/logs/stats', (req, res) => {
  const authPw = req.query.password || req.headers['x-password'];
  if (authPw !== PASSWORD) return res.status(401).json({ error: 'Unauthorized' });

  const stats = db.prepare(`
    SELECT
      COUNT(*) as total,
      SUM(CASE WHEN level='error' THEN 1 ELSE 0 END) as errors,
      SUM(CASE WHEN level='warn' THEN 1 ELSE 0 END) as warnings,
      SUM(CASE WHEN category='claude' THEN 1 ELSE 0 END) as claude_events,
      SUM(CASE WHEN category='upload' THEN 1 ELSE 0 END) as uploads,
      SUM(CASE WHEN category='auth' THEN 1 ELSE 0 END) as auth_events
    FROM logs
  `).get();
  res.json(stats);
});

// ── File Upload Endpoint ───────────────────────────────────────────
app.post('/upload', (req, res) => {
  const authPw = req.headers['x-password'];
  if (authPw !== PASSWORD) {
    log('warn', 'upload', 'Upload rejected: bad password', { data: { ip: req.ip } });
    return res.status(401).json({ error: 'Unauthorized' });
  }

  const chunks = [];
  req.on('data', (chunk) => chunks.push(chunk));
  req.on('end', () => {
    const body = Buffer.concat(chunks);
    if (body.length > 100 * 1024 * 1024) {
      log('warn', 'upload', 'Upload rejected: file too large', { data: { size: body.length } });
      return res.status(413).json({ error: 'File too large (max 100MB)' });
    }

    const filename = req.headers['x-filename'] || 'upload.png';
    const safeName = `${Date.now()}-${filename.replace(/[^a-zA-Z0-9._-]/g, '_')}`;
    const filePath = path.join(UPLOAD_DIR, safeName);
    fs.writeFileSync(filePath, body);
    log('info', 'upload', `File uploaded: ${safeName}`, {
      data: { originalName: filename, safeName, size: body.length, path: filePath },
    });
    res.json({ filename: safeName, path: filePath, url: `/uploads/${safeName}` });
  });
});

// ── Auditor Dashboard & Working Papers Viewer ─────────────────────
const SKILLS_DIR = path.join(__dirname, '..', '.claude', 'skills');

// Helper: discover AWP_* engagement folders
function discoverEngagements() {
  if (!fs.existsSync(CLIENTS_DIR)) return [];
  return fs.readdirSync(CLIENTS_DIR)
    .filter(d => d.startsWith('AWP_') && fs.statSync(path.join(CLIENTS_DIR, d)).isDirectory()
      && fs.existsSync(path.join(CLIENTS_DIR, d, 'master_data.json')))
    .sort();
}

// Helper: read engagement metadata
function readEngagementMeta(slug) {
  const engDir = path.join(CLIENTS_DIR, slug);
  const masterPath = path.join(engDir, 'master_data.json');
  const meta = { slug, name: slug.replace('AWP_', '').replace(/_/g, ' '), fye: '', framework: '', wp_count: 0, last_modified: '' };
  try {
    const data = JSON.parse(fs.readFileSync(masterPath, 'utf8'));
    const co = data.company || {};
    meta.name = co.name || meta.name;
    meta.fye = co.financial_year_end || '';
    meta.framework = co.reporting_framework || '';
    let count = 0;
    for (const folder of fs.readdirSync(engDir)) {
      const fp = path.join(engDir, folder);
      if (fs.statSync(fp).isDirectory() && /^[A-Z]_/.test(folder)) {
        for (const f of fs.readdirSync(fp)) { if (f.endsWith('.md')) count++; }
      }
    }
    meta.wp_count = count;
    meta.last_modified = new Date(fs.statSync(masterPath).mtimeMs).toISOString().slice(0, 16).replace('T', ' ');
  } catch {}
  return meta;
}

// Helper: transform nested master_data to flat viewer format
function transformMasterData(raw) {
  const variables = {};
  const categories = {};
  const catLabels = {
    company: 'Company Information', directors: 'Directors', shareholders: 'Shareholders',
    sofp: 'Statement of Financial Position', soci: 'Statement of Comprehensive Income',
    audit: 'Audit Parameters', ppe_schedule: 'PPE Schedule', bank: 'Bank & Cash',
    related_parties: 'Related Parties', director_account: 'Director Account',
    related_company_account: 'Related Company Accounts', deposits_prepayments: 'Deposits & Prepayments',
    other_creditors_accruals: 'Other Creditors & Accruals', payroll: 'Payroll',
    prior_year: 'Prior Year', tax: 'Tax', scf: 'Statement of Cash Flows', metadata: 'Metadata',
  };
  function flatten(obj, prefix, category) {
    if (typeof obj !== 'object' || obj === null) return;
    for (const [k, v] of Object.entries(obj)) {
      const key = prefix ? `${prefix}.${k}` : k;
      if (Array.isArray(v)) {
        variables[key] = { value: v.join('; '), label: key.replace(/_/g, ' '), category, format: 'text' };
      } else if (typeof v === 'object' && v !== null) {
        flatten(v, key, category);
      } else {
        const fmt = typeof v === 'number' ? 'number' : 'text';
        variables[key] = { value: v, label: key.replace(/_/g, ' '), category, format: fmt };
      }
    }
  }
  for (const [section, content] of Object.entries(raw)) {
    categories[section] = { label: catLabels[section] || section.replace(/_/g, ' ') };
    if (typeof content === 'object' && content !== null && !Array.isArray(content)) {
      flatten(content, section, section);
    } else {
      variables[section] = { value: content, label: section.replace(/_/g, ' '), category: section, format: 'text' };
    }
  }
  variables.current_date = { value: new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' }), label: 'Current Date', category: 'metadata', format: 'text' };
  // Add leaf aliases
  const aliases = {};
  for (const [key, v] of Object.entries(variables)) {
    const leaf = key.includes('.') ? key.split('.').pop() : key;
    if (!variables[leaf] && !aliases[leaf]) aliases[leaf] = v;
  }
  Object.assign(variables, aliases);
  return { _meta: { lastModified: (raw.metadata || {}).generated_date || '', source: 'master_data.json' }, variables, categories };
}

// Dashboard page
app.get('/dashboard', (req, res) => {
  const metas = discoverEngagements().map(readEngagementMeta);
  let cardsHtml = '';
  for (const m of metas) {
    const initials = m.name.split(/\s+/).slice(0, 3).map(w => w[0] || '').join('').toUpperCase();
    cardsHtml += `
    <a href="/${m.slug}/" class="card">
      <div class="card-avatar">${initials}</div>
      <div class="card-body">
        <h2>${esc(m.name)}</h2>
        <div class="card-meta">
          <span class="badge badge-blue">${esc(m.framework || 'N/A')}</span>
          <span class="badge badge-gray">FYE: ${esc(m.fye || 'N/A')}</span>
        </div>
        <div class="card-stats">
          <span>${m.wp_count} working papers</span>
          <span>Updated: ${esc(m.last_modified || 'N/A')}</span>
        </div>
      </div>
      <div class="card-arrow"><svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M9 18l6-6-6-6"/></svg></div>
    </a>`;
  }
  if (!metas.length) {
    cardsHtml = '<div style="text-align:center;padding:60px;color:#94a3b8;"><h3 style="color:#475569;">No engagements found</h3><p>Create an engagement via the chatroom to get started.</p></div>';
  }
  res.send(`<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>Auditor Dashboard</title>
<style>*{margin:0;padding:0;box-sizing:border-box}body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:#f1f5f9;min-height:100vh}
header{background:linear-gradient(135deg,#0f172a,#1e293b);color:#e2e8f0;padding:32px 40px;border-bottom:3px solid #7c3aed;display:flex;align-items:center;justify-content:space-between}
header h1{font-size:24px;font-weight:700;color:#fff;margin-bottom:4px}header p{font-size:14px;color:#94a3b8}
.back-link{color:#60a5fa;text-decoration:none;font-size:13px;padding:8px 16px;border:1px solid #334155;border-radius:8px;transition:all .2s}
.back-link:hover{background:#334155;color:#fff}
.container{max-width:900px;margin:32px auto;padding:0 24px}
.section-title{font-size:14px;font-weight:600;color:#64748b;text-transform:uppercase;letter-spacing:.5px;margin-bottom:16px}
.card{display:flex;align-items:center;gap:20px;background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:20px 24px;margin-bottom:12px;text-decoration:none;color:inherit;transition:all .2s;cursor:pointer}
.card:hover{border-color:#7c3aed;box-shadow:0 4px 16px rgba(124,58,237,.1);transform:translateY(-1px)}
.card-avatar{width:52px;height:52px;background:linear-gradient(135deg,#7c3aed,#4f46e5);border-radius:12px;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:16px;flex-shrink:0}
.card-body{flex:1}.card-body h2{font-size:17px;font-weight:600;color:#1e293b;margin-bottom:6px}
.card-meta{display:flex;gap:8px;margin-bottom:6px}
.badge{font-size:11px;font-weight:600;padding:2px 10px;border-radius:10px}
.badge-blue{background:#dbeafe;color:#1d4ed8}.badge-gray{background:#f1f5f9;color:#475569}
.card-stats{font-size:12px;color:#94a3b8;display:flex;gap:16px}
.card-arrow{color:#cbd5e1;flex-shrink:0}.card:hover .card-arrow{color:#7c3aed}
.footer{text-align:center;padding:32px;font-size:12px;color:#94a3b8}</style></head>
<body><header><div><h1>Auditor Dashboard</h1><p>Audit Engagement Portal</p></div><a href="/" class="back-link">&larr; Back to Chatroom</a></header>
<div class="container"><div class="section-title">Engagements (${metas.length})</div>${cardsHtml}</div>
<div class="footer">Powered by UI-K Audit Assistant</div></body></html>`);
});

// Engagements JSON API
app.get('/api/engagements', (req, res) => {
  res.json({ engagements: discoverEngagements().map(readEngagementMeta) });
});

// Engagement viewer routes: /AWP_*
app.get('/AWP_:slug/', (req, res) => {
  const slug = 'AWP_' + req.params.slug;
  const engDir = path.join(CLIENTS_DIR, slug);
  if (!fs.existsSync(engDir)) return res.status(404).send('Engagement not found');
  res.redirect(`/${slug}/audit_viewer.html`);
});

app.get('/AWP_:slug/audit_viewer.html', (req, res) => {
  const slug = 'AWP_' + req.params.slug;
  const viewerPath = path.join(CLIENTS_DIR, slug, 'audit_viewer.html');
  if (!fs.existsSync(viewerPath)) return res.status(404).send('Viewer not found');
  let html = fs.readFileSync(viewerPath, 'utf8');
  // Rewrite absolute /api/ to relative api/ so fetches resolve under /{slug}/
  html = html.replace(/fetch\('\/api\//g, "fetch('api/");
  html = html.replace(/'\/api\//g, "'api/");
  res.type('html').send(html);
});

// Viewer API endpoints scoped per engagement
app.get('/AWP_:slug/api/master', (req, res) => {
  const slug = 'AWP_' + req.params.slug;
  const masterPath = path.join(CLIENTS_DIR, slug, 'master_data.json');
  try {
    if (!fs.existsSync(masterPath)) return res.json({ _meta: { version: '1.0' }, variables: {}, categories: {} });
    const data = JSON.parse(fs.readFileSync(masterPath, 'utf8'));
    res.json(data.variables ? data : transformMasterData(data));
  } catch (e) { res.status(500).json({ error: e.message }); }
});

app.put('/AWP_:slug/api/master', express.json({ limit: '10mb' }), (req, res) => {
  const slug = 'AWP_' + req.params.slug;
  const masterPath = path.join(CLIENTS_DIR, slug, 'master_data.json');
  try {
    const data = req.body;
    if (data._meta) data._meta.lastModified = new Date().toISOString();
    fs.writeFileSync(masterPath, JSON.stringify(data, null, 2), 'utf8');
    res.json({ status: 'ok' });
  } catch (e) { res.status(500).json({ error: e.message }); }
});

app.get('/AWP_:slug/api/files', (req, res) => {
  const slug = 'AWP_' + req.params.slug;
  const engDir = path.join(CLIENTS_DIR, slug);
  try {
    const files = [];
    for (const folder of fs.readdirSync(engDir).sort()) {
      const fp = path.join(engDir, folder);
      if (fs.statSync(fp).isDirectory() && /^[A-Z]_/.test(folder)) {
        for (const fname of fs.readdirSync(fp).sort()) {
          if (fname.endsWith('.md')) files.push({ folder, file: fname });
        }
      }
    }
    res.json({ files });
  } catch (e) { res.status(500).json({ error: e.message }); }
});

app.get('/AWP_:slug/api/attachments', (req, res) => {
  const slug = 'AWP_' + req.params.slug;
  const engDir = path.join(CLIENTS_DIR, slug);
  try {
    const attachments = [];
    for (const folder of fs.readdirSync(engDir).sort()) {
      const fp = path.join(engDir, folder);
      if (fs.statSync(fp).isDirectory() && /^[A-Z]_/.test(folder)) {
        for (const fname of fs.readdirSync(fp).sort()) {
          if (fname.endsWith('.docx') || fname.endsWith('.pdf')) {
            const stat = fs.statSync(path.join(fp, fname));
            attachments.push({ folder, filename: fname, size: stat.size, modified: new Date(stat.mtimeMs).toISOString() });
          }
        }
      }
    }
    res.json({ attachments });
  } catch (e) { res.status(500).json({ error: e.message }); }
});

app.put('/AWP_:slug/api/save', express.json({ limit: '10mb' }), (req, res) => {
  const slug = 'AWP_' + req.params.slug;
  const engDir = path.join(CLIENTS_DIR, slug);
  const { folder, file: filename, content } = req.body;
  if (!/^[A-Z]_[A-Za-z_]+$/.test(folder)) return res.status(400).json({ error: 'Invalid folder' });
  if (!/^[A-Za-z0-9_-]+\.md$/.test(filename)) return res.status(400).json({ error: 'Invalid filename' });
  const filepath = path.join(engDir, folder, filename);
  // Security: ensure path stays within engagement dir
  if (!path.resolve(filepath).startsWith(path.resolve(engDir))) return res.status(403).json({ error: 'Access denied' });
  if (!fs.existsSync(filepath)) return res.status(404).json({ error: 'File not found' });
  try {
    fs.writeFileSync(filepath, content, 'utf8');
    res.json({ status: 'ok' });
  } catch (e) { res.status(500).json({ error: e.message }); }
});

app.put('/AWP_:slug/api/upload', express.json({ limit: '50mb' }), (req, res) => {
  const slug = 'AWP_' + req.params.slug;
  const engDir = path.join(CLIENTS_DIR, slug);
  const { folder, file: filename, data: fileData } = req.body;
  if (!/^[A-Z]_[A-Za-z_]+$/.test(folder)) return res.status(400).json({ error: 'Invalid folder' });
  if (!/^[A-Za-z0-9_\-.]+\.(pdf|docx)$/.test(filename)) return res.status(400).json({ error: 'Invalid filename' });
  const folderPath = path.join(engDir, folder);
  if (!fs.existsSync(folderPath)) return res.status(404).json({ error: 'Folder not found' });
  try {
    const buf = Buffer.from(fileData, 'base64');
    fs.writeFileSync(path.join(folderPath, filename), buf);
    res.json({ status: 'ok', folder, file: filename, size: buf.length });
  } catch (e) { res.status(500).json({ error: e.message }); }
});

app.post('/AWP_:slug/api/chat', express.json({ limit: '1mb' }), async (req, res) => {
  const { apiKey, model, max_tokens, messages, system, tools } = req.body;
  if (!apiKey) return res.status(400).json({ error: 'API key required' });
  const payload = { model: model || 'claude-sonnet-4-20250514', max_tokens: max_tokens || 8192, messages: messages || [] };
  if (system) payload.system = system;
  if (tools) payload.tools = tools;
  try {
    const resp = await fetch('https://api.anthropic.com/v1/messages', {
      method: 'POST', headers: { 'Content-Type': 'application/json', 'x-api-key': apiKey, 'anthropic-version': '2023-06-01' },
      body: JSON.stringify(payload),
    });
    const data = await resp.json();
    res.status(resp.status).json(data);
  } catch (e) { res.status(502).json({ error: e.message }); }
});

app.get('/AWP_:slug/api/skills', (req, res) => {
  try {
    const result = [];
    if (fs.existsSync(SKILLS_DIR)) {
      for (const name of fs.readdirSync(SKILLS_DIR).sort()) {
        const sf = path.join(SKILLS_DIR, name, 'SKILL.md');
        if (fs.existsSync(sf)) {
          const content = fs.readFileSync(sf, 'utf8');
          let heading = name;
          const m = content.match(/^# (.+)$/m);
          if (m) heading = m[1];
          result.push({ id: name, name: heading, lines: content.split('\n').length });
        }
      }
    }
    res.json({ skills: result });
  } catch (e) { res.status(500).json({ error: e.message }); }
});

app.get('/AWP_:slug/api/skills/:skillId', (req, res) => {
  const { skillId } = req.params;
  if (!/^[a-z0-9-]+$/.test(skillId)) return res.status(400).json({ error: 'Invalid skill ID' });
  const sf = path.join(SKILLS_DIR, skillId, 'SKILL.md');
  if (!fs.existsSync(sf)) return res.status(404).json({ error: 'Skill not found' });
  res.json({ id: skillId, content: fs.readFileSync(sf, 'utf8') });
});

// Static files for engagement folders (md, docx, pdf, json, etc.)
app.use('/AWP_:slug', (req, res, next) => {
  const slug = 'AWP_' + req.params.slug;
  const engDir = path.join(CLIENTS_DIR, slug);
  if (!fs.existsSync(engDir)) return res.status(404).send('Not found');
  express.static(engDir)(req, res, next);
});

const server = http.createServer(app);
const wss = new WebSocketServer({ server });

// ── State ──────────────────────────────────────────────────────────
const clients = new Map();
const chatHistory = [];
const messageQueue = [];
let currentTurn = null;
let claudeProcess = null;
let sessionId = null;

// ── HTML escape ────────────────────────────────────────────────────
function esc(str) {
  return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

// ── Broadcast to all authenticated clients ─────────────────────────
function broadcast(msg) {
  const data = JSON.stringify(msg);
  for (const [ws, info] of clients) {
    if (info.authenticated && ws.readyState === 1) {
      ws.send(data);
    }
  }
}

function broadcastUserList() {
  const users = [];
  for (const [, info] of clients) {
    if (info.authenticated && info.username) users.push(info.username);
  }
  broadcast({ type: 'userList', users });
}

function broadcastQueueStatus() {
  broadcast({
    type: 'queueStatus',
    currentUser: currentTurn ? currentTurn.username : null,
    queue: messageQueue.map((m, i) => ({ username: m.username, position: i + 1 })),
  });
}

// ── Spawn Claude per message (with --resume for session continuity) ─
function sendToClaude(username, content) {
  const env = { ...process.env };
  env.CI = '1';
  delete env.CLAUDECODE;
  delete env.TERM_PROGRAM;

  const prompt = `[${username}]: ${content}`;
  const args = [
    '-p',
    '--output-format', 'stream-json',
    '--verbose',
    '--dangerously-skip-permissions',
    '--max-turns', '500',
  ];

  if (sessionId) {
    args.push('--resume', sessionId);
    args.push('--continue', prompt);
  } else {
    args.push(prompt);
  }

  const startTime = Date.now();
  log('info', 'claude', 'Spawning Claude process', {
    username,
    session_id: sessionId || 'new',
    data: { prompt: content.slice(0, 500), resumed: !!sessionId },
  });

  claudeProcess = spawn('claude', args, {
    cwd: process.env.WORKSPACE_DIR || path.resolve(__dirname, '..'),
    env,
    stdio: ['ignore', 'pipe', 'pipe'],
  });

  let buffer = '';
  let responseText = '';
  let toolCalls = [];
  let turnCount = 0;

  claudeProcess.stdout.on('data', (chunk) => {
    const raw = chunk.toString();
    buffer += raw;
    const lines = buffer.split('\n');
    buffer = lines.pop();
    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      let ev;
      try { ev = JSON.parse(trimmed); } catch { continue; }

      // Assistant text chunks
      if (ev.type === 'assistant' && ev.message?.content) {
        turnCount++;
        for (const block of ev.message.content) {
          if (block.type === 'text' && block.text) {
            responseText += block.text;
            broadcast({ type: 'claudeChunk', content: block.text });
          }
          if (block.type === 'tool_use') {
            const label = toolLabel(block.name, block.input);
            toolCalls.push({ tool: block.name, label, ts: Date.now() });
            log('info', 'claude', `Tool call: ${label}`, {
              username,
              session_id: sessionId,
              data: { tool: block.name, input_preview: JSON.stringify(block.input).slice(0, 300) },
            });
            broadcast({ type: 'claudeChunk', content: `\n🔧 *${label}*\n` });
          }
        }
      }

      // Result — turn complete
      if (ev.type === 'result') {
        if (ev.session_id) {
          sessionId = ev.session_id;
        }
        const finalText = ev.result || responseText || '(empty response)';
        const duration = Date.now() - startTime;
        log('info', 'claude', 'Claude response complete', {
          username,
          session_id: sessionId,
          data: {
            duration_ms: duration,
            duration_human: `${Math.round(duration / 1000)}s`,
            turns: turnCount,
            tool_calls: toolCalls.length,
            response_length: finalText.length,
            response_preview: finalText.slice(0, 300),
            cost_usd: ev.cost_usd || null,
            model: ev.model || null,
          },
        });
        broadcast({ type: 'claudeResponse', content: finalText });
        chatHistory.push({ type: 'claude', content: finalText, timestamp: Date.now() });
        if (chatHistory.length > MAX_HISTORY) chatHistory.shift();
        currentTurn = null;
        broadcastQueueStatus();
        setTimeout(processQueue, 100);
      }
    }
  });

  claudeProcess.stderr.on('data', (chunk) => {
    const stderr = chunk.toString().trim();
    if (stderr) {
      log('warn', 'claude', `stderr: ${stderr.slice(0, 500)}`, {
        username,
        session_id: sessionId,
      });
    }
  });

  claudeProcess.on('close', (code) => {
    const duration = Date.now() - startTime;
    log(code === 0 ? 'info' : 'error', 'claude', `Process exited (code ${code})`, {
      username,
      session_id: sessionId,
      data: { exit_code: code, duration_ms: duration, turns: turnCount, tool_calls: toolCalls.length },
    });
    claudeProcess = null;

    if (currentTurn) {
      if (!responseText && code !== 0) {
        broadcast({ type: 'claudeResponse', content: '[Claude exited unexpectedly. Try again.]' });
        chatHistory.push({ type: 'claude', content: '[Claude exited unexpectedly]', timestamp: Date.now() });
      }
      currentTurn = null;
      broadcastQueueStatus();
      setTimeout(processQueue, 100);
    }
  });

  claudeProcess.on('error', (err) => {
    log('error', 'claude', `Spawn error: ${err.message}`, {
      username,
      session_id: sessionId,
      data: { error: err.message, stack: err.stack },
    });
    claudeProcess = null;
    broadcast({ type: 'claudeResponse', content: `[Error: ${err.message}]` });
    currentTurn = null;
    broadcastQueueStatus();
    setTimeout(processQueue, 100);
  });
}

function toolLabel(name, input) {
  const labels = {
    Read: 'Reading', Write: 'Writing', Edit: 'Editing',
    Bash: 'Running command', Glob: 'Searching files', Grep: 'Searching code',
    WebFetch: 'Fetching page', WebSearch: 'Searching web',
  };
  const base = labels[name] || `Using ${name}`;
  if (input?.file_path) return `${base}: ${input.file_path.split('/').pop()}`;
  if (input?.command) return `${base}: ${input.command.slice(0, 40)}`;
  if (input?.pattern) return `${base}: "${input.pattern}"`;
  return base;
}

// ── Queue Management ───────────────────────────────────────────────
function enqueue(username, content, ws) {
  const existing = messageQueue.findIndex(m => m.username === username);
  if (existing !== -1) {
    messageQueue[existing].content = content;
    messageQueue[existing].ws = ws;
    log('info', 'queue', 'Message replaced in queue', { username, data: { position: existing } });
    return false;
  }
  messageQueue.push({ username, content, ws });
  log('info', 'queue', 'Message enqueued', { username, data: { position: messageQueue.length, content: content.slice(0, 200) } });
  return true;
}

function processQueue() {
  if (currentTurn) return;
  if (messageQueue.length === 0) return;

  const next = messageQueue.shift();
  currentTurn = next;
  log('info', 'queue', 'Processing next in queue', { username: next.username, data: { remaining: messageQueue.length } });
  broadcastQueueStatus();
  sendToClaude(next.username, next.content);
}

// ── WebSocket Handling ─────────────────────────────────────────────
wss.on('connection', (ws) => {
  clients.set(ws, { username: null, authenticated: false });
  log('info', 'ws', 'New WebSocket connection', { data: { total_clients: clients.size } });

  ws.on('message', (raw) => {
    let msg;
    try { msg = JSON.parse(raw.toString()); } catch { return; }

    const info = clients.get(ws);
    if (!info) return;

    if (msg.type === 'auth') {
      if (msg.password === PASSWORD) {
        info.authenticated = true;
        log('info', 'auth', 'Authentication successful', { data: { total_clients: clients.size } });
        ws.send(JSON.stringify({ type: 'authResult', success: true }));
      } else {
        log('warn', 'auth', 'Authentication failed: wrong password');
        ws.send(JSON.stringify({ type: 'authResult', success: false, error: 'Wrong password' }));
      }
      return;
    }

    if (!info.authenticated) {
      ws.send(JSON.stringify({ type: 'authResult', success: false, error: 'Not authenticated' }));
      return;
    }

    if (msg.type === 'join') {
      const username = esc(String(msg.username || 'ANON').slice(0, 20).toUpperCase());
      info.username = username;
      log('info', 'auth', `User joined: ${username}`, { username });
      ws.send(JSON.stringify({ type: 'history', messages: chatHistory }));
      // Send queue status directly to this client (unicast) so processing state is immediately correct
      ws.send(JSON.stringify({
        type: 'queueStatus',
        currentUser: currentTurn ? currentTurn.username : null,
        queue: messageQueue.map((m, i) => ({ username: m.username, position: i + 1 })),
      }));
      broadcastUserList();
      broadcastQueueStatus();
      return;
    }

    if (msg.type === 'message') {
      if (!info.username) return;
      const content = String(msg.content || '').slice(0, 4000).trim();
      if (!content && !msg.files?.length) return;

      let displayContent = content;
      let claudeContent = content;
      const files = msg.files || [];

      if (files.length > 0) {
        const fileNames = files.map(f => f.filename).join(', ');
        displayContent = content ? `${content}\n📎 ${fileNames}` : `📎 ${fileNames}`;
        const filePaths = files.map(f => f.path).join('\n');
        claudeContent = content
          ? `${content}\n\n[Attached files — read them to see the content:\n${filePaths}]`
          : `[Attached files — read them to see the content:\n${filePaths}]`;
      }

      log('info', 'message', `User message from ${info.username}`, {
        username: info.username,
        data: {
          content: content.slice(0, 500),
          files: files.map(f => ({ filename: f.filename, path: f.path })),
          file_count: files.length,
        },
      });

      chatHistory.push({
        type: 'user', username: info.username, content: displayContent,
        files: files.map(f => ({ filename: f.filename, url: f.url })),
        timestamp: Date.now(),
      });
      if (chatHistory.length > MAX_HISTORY) chatHistory.shift();

      broadcast({
        type: 'userMessage', username: info.username, content: displayContent,
        files: files.map(f => ({ filename: f.filename, url: f.url })),
      });

      enqueue(info.username, claudeContent, ws);
      broadcastQueueStatus();
      processQueue();
      return;
    }
  });

  ws.on('close', () => {
    const info = clients.get(ws);
    clients.delete(ws);
    const idx = messageQueue.findIndex(m => m.ws === ws);
    if (idx !== -1) messageQueue.splice(idx, 1);
    if (info?.username) {
      log('info', 'ws', `User disconnected: ${info.username}`, {
        username: info.username,
        data: { remaining_clients: clients.size },
      });
      broadcastUserList();
      broadcastQueueStatus();
    }
  });
});

// ── Graceful Shutdown ─────────────────────────────────────────────
process.on('SIGINT', () => {
  log('info', 'server', 'Shutting down (SIGINT)');
  db.close();
  process.exit(0);
});
process.on('SIGTERM', () => {
  log('info', 'server', 'Shutting down (SIGTERM)');
  db.close();
  process.exit(0);
});

// ── WebSocket Heartbeat (keep alive through Cloudflare) ───────────
const HEARTBEAT_INTERVAL = 30000; // 30 seconds
const HEARTBEAT_TIMEOUT = 10000;  // 10 seconds to respond

setInterval(() => {
  for (const [ws, info] of clients) {
    if (ws.readyState !== 1) continue;
    if (info.waitingPong) {
      // No pong received since last ping — terminate
      log('warn', 'ws', 'Client heartbeat timeout, terminating', { username: info.username });
      ws.terminate();
      continue;
    }
    info.waitingPong = true;
    ws.ping();
  }
}, HEARTBEAT_INTERVAL);

wss.on('connection', (ws) => {
  // Reset pong flag on each pong received
  ws.on('pong', () => {
    const info = clients.get(ws);
    if (info) info.waitingPong = false;
  });
});

// ── Start ──────────────────────────────────────────────────────────
server.listen(PORT, () => {
  log('info', 'server', `Server started on port ${PORT}`, {
    data: { port: PORT, password_set: PASSWORD !== 'changeme', db_path: DB_PATH },
  });
  console.log(`[UI_K] Server running on http://localhost:${PORT}`);
  console.log(`[UI_K] Password: ${PASSWORD === 'changeme' ? '⚠️  Using default "changeme" — set UI_K_PASSWORD!' : '✓ Custom password set'}`);
  console.log(`[UI_K] Logs DB: ${DB_PATH}`);
  console.log(`[UI_K] Logs API: http://localhost:${PORT}/api/logs?password=<pw>`);
});
