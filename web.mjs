// ── UI-K Web Server (ESM) ────────────────────────────────────────
// Express + WebSocket server for the chat UI.
// Imported by channel.mjs; receives shared state for MCP integration.

import express from 'express';
import http from 'http';
import { WebSocketServer } from 'ws';
import path from 'path';
import fs from 'fs';
import { createRequire } from 'module';
import { fileURLToPath } from 'url';
import { spawnWorker, getActiveWorkers, killAll } from './workers.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const require = createRequire(import.meta.url);
const Database = require('better-sqlite3');

const PORT = process.env.PORT || 8080;
const PASSWORD = process.env.UI_K_PASSWORD || 'changeme';
const MAX_HISTORY = 100;
const MAX_HISTORY_ON_JOIN = 50;       // messages to send from DB on reconnect
const MAX_WORKER_CONTEXT  = 10;       // recent exchanges to inject into worker prompt
const MAX_PERSIST_HISTORY = 500;      // max messages to keep per user in DB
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

// ── Per-User Conversation Persistence ────────────────────────────
db.exec(`
  CREATE TABLE IF NOT EXISTS conversations (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    username   TEXT    NOT NULL,
    role       TEXT    NOT NULL CHECK(role IN ('user','assistant')),
    content    TEXT    NOT NULL,
    files      TEXT,
    for_user   TEXT,
    worker_id  TEXT,
    ts         TEXT    DEFAULT (strftime('%Y-%m-%d %H:%M:%f','now','localtime')),
    session_id TEXT
  );
  CREATE INDEX IF NOT EXISTS idx_conv_username ON conversations(username);
  CREATE INDEX IF NOT EXISTS idx_conv_ts       ON conversations(ts);
  CREATE INDEX IF NOT EXISTS idx_conv_for_user ON conversations(for_user);
`);

const convInsert = db.prepare(`
  INSERT INTO conversations (username, role, content, files, for_user, worker_id, session_id)
  VALUES (@username, @role, @content, @files, @for_user, @worker_id, @session_id)
`);

const convLoadForUser = db.prepare(`
  SELECT role, content, files, for_user, username, ts FROM conversations
  WHERE username = @username OR for_user = @username
  ORDER BY id DESC
  LIMIT @limit
`);

// Prune old conversations on startup
try {
  db.exec(`
    DELETE FROM conversations WHERE id NOT IN (
      SELECT id FROM (
        SELECT id, ROW_NUMBER() OVER (PARTITION BY username ORDER BY id DESC) as rn
        FROM conversations
      ) WHERE rn <= ${MAX_PERSIST_HISTORY}
    )
  `);
} catch (e) { /* ignore prune errors on first run */ }

function log(level, category, message, extra = {}) {
  const { username = null, session_id = null, data = null } = extra;
  try {
    logInsert.run({
      level, category, username, session_id, message,
      data: data != null ? (typeof data === 'string' ? data : JSON.stringify(data)) : null,
    });
  } catch (e) { /* don't let logging crash the server */ }
  const tag = `[${level.toUpperCase()}] [${category}]`;
  const userTag = username ? ` [${username}]` : '';
  // Write to stderr so it doesn't interfere with MCP stdio on stdout
  process.stderr.write(`${tag}${userTag} ${message}\n`);
}

// ── Express Setup ─────────────────────────────────────────────────
const app = express();
app.use(express.static(path.join(__dirname, 'public'), { etag: false, maxAge: 0 }));
app.use('/uploads', express.static(UPLOAD_DIR));
const CLIENTS_DIR = path.join(__dirname, 'Clients');
if (!fs.existsSync(CLIENTS_DIR)) fs.mkdirSync(CLIENTS_DIR, { recursive: true });
app.use('/downloads', express.static(CLIENTS_DIR));

// ── Logs Viewer API ───────────────────────────────────────────────
app.get('/api/logs', (req, res) => {
  const authPw = req.query.password || req.headers['x-password'];
  if (authPw !== PASSWORD) return res.status(401).json({ error: 'Unauthorized' });
  const limit    = Math.min(parseInt(req.query.limit) || 100, 1000);
  const offset   = parseInt(req.query.offset) || 0;
  const level    = req.query.level;
  const category = req.query.category;
  const search   = req.query.search;
  let sql = 'SELECT * FROM logs WHERE 1=1';
  const params = {};
  if (level)    { sql += ' AND level = @level';       params.level = level; }
  if (category) { sql += ' AND category = @category'; params.category = category; }
  if (search)   { sql += ' AND message LIKE @search';  params.search = `%${search}%`; }
  sql += ' ORDER BY id DESC LIMIT @limit OFFSET @offset';
  params.limit = limit; params.offset = offset;
  const rows = db.prepare(sql).all(params);
  const { total } = db.prepare('SELECT COUNT(*) as total FROM logs').get();
  res.json({ total, rows });
});

app.get('/api/logs/stats', (req, res) => {
  const authPw = req.query.password || req.headers['x-password'];
  if (authPw !== PASSWORD) return res.status(401).json({ error: 'Unauthorized' });
  const stats = db.prepare(`
    SELECT COUNT(*) as total,
      SUM(CASE WHEN level='error' THEN 1 ELSE 0 END) as errors,
      SUM(CASE WHEN level='warn' THEN 1 ELSE 0 END) as warnings,
      SUM(CASE WHEN category='claude' THEN 1 ELSE 0 END) as claude_events,
      SUM(CASE WHEN category='upload' THEN 1 ELSE 0 END) as uploads,
      SUM(CASE WHEN category='auth' THEN 1 ELSE 0 END) as auth_events
    FROM logs
  `).get();
  res.json(stats);
});

// ── File Upload Endpoint ──────────────────────────────────────────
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

// ── Admin Dashboard ─────────────────────────────────────────────
const SKILLS_DIR = path.join(__dirname, '.claude', 'skills');

function discoverEngagements() {
  if (!fs.existsSync(CLIENTS_DIR)) return [];
  return fs.readdirSync(CLIENTS_DIR)
    .filter(d => d.startsWith('AWP_') && fs.statSync(path.join(CLIENTS_DIR, d)).isDirectory()
      && fs.existsSync(path.join(CLIENTS_DIR, d, 'master_data.json')))
    .sort();
}

function readEngagementMeta(slug) {
  const engDir = path.join(CLIENTS_DIR, slug);
  const masterPath = path.join(engDir, 'master_data.json');
  const meta = { slug, name: slug.replace('AWP_', '').replace(/_/g, ' '), fye: '', framework: '', wp_count: 0, last_modified: '' };
  try {
    const data = JSON.parse(fs.readFileSync(masterPath, 'utf8'));
    const co = data.company || {};
    const v = data.variables || {};
    const getVal = (nested, flat) => nested || (v[flat] && v[flat].value) || '';
    meta.name = getVal(co.name, 'company.name') || meta.name;
    meta.fye = getVal(co.financial_year_end, 'company.financial_year_end');
    meta.framework = getVal(co.reporting_framework, 'company.reporting_framework');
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
  const aliases = {};
  for (const [key, v] of Object.entries(variables)) {
    const leaf = key.includes('.') ? key.split('.').pop() : key;
    if (!variables[leaf] && !aliases[leaf]) aliases[leaf] = v;
  }
  Object.assign(variables, aliases);
  return { _meta: { lastModified: (raw.metadata || {}).generated_date || '', source: 'master_data.json' }, variables, categories };
}

// Dashboard page (same HTML as server.js)
app.get('/dashboard', (req, res) => {
  const metas = discoverEngagements().map(readEngagementMeta);
  let cardsHtml = '';
  for (const m of metas) {
    const initials = m.name.split(/\s+/).slice(0, 3).map(w => w[0] || '').join('').toUpperCase();
    cardsHtml += `
    <a href="/${m.slug}/" class="card">
      <div class="card-avatar">${esc(initials)}</div>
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
  const skillsDir = path.join(__dirname, '.claude', 'skills');
  let skillsList = [];
  try {
    for (const d of fs.readdirSync(skillsDir)) {
      const sp = path.join(skillsDir, d, 'SKILL.md');
      if (fs.existsSync(sp)) {
        const content = fs.readFileSync(sp, 'utf8');
        const nameMatch = content.match(/^name:\s*(.+)$/m);
        const descMatch = content.match(/^description:\s*(.+)$/m);
        skillsList.push({ folder: d, name: nameMatch ? nameMatch[1] : d, desc: descMatch ? descMatch[1].slice(0, 120) : '' });
      }
    }
  } catch {}
  const claudeMdPath = path.join(__dirname, 'CLAUDE.md');
  let claudeMdContent = '';
  try { claudeMdContent = fs.readFileSync(claudeMdPath, 'utf8'); } catch {}
  const claudeMdLines = claudeMdContent.split('\n').length;

  let skillsHtml = '';
  skillsHtml += `<div class="card skill-card" onclick="openViewer('claude-md','CLAUDE.md')">
    <div class="card-avatar" style="background:linear-gradient(135deg,#059669,#10b981);">CM</div>
    <div class="card-body"><h2>CLAUDE.md</h2><div class="card-stats"><span>Project instructions &middot; ${claudeMdLines} lines</span></div></div>
    <div class="card-arrow"><svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M9 18l6-6-6-6"/></svg></div></div>`;
  for (const s of skillsList) {
    skillsHtml += `<div class="card skill-card" onclick="openViewer('skill/${esc(s.folder)}','${esc(s.name)}')">
      <div class="card-avatar" style="background:linear-gradient(135deg,#d97706,#f59e0b);">SK</div>
      <div class="card-body"><h2>${esc(s.name)}</h2><div class="card-stats"><span>${esc(s.desc)}</span></div></div>
      <div class="card-arrow"><svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M9 18l6-6-6-6"/></svg></div></div>`;
  }

  res.send(`<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>Admin Dashboard</title>
<style>*{margin:0;padding:0;box-sizing:border-box}body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:#f1f5f9;min-height:100vh}
header{background:linear-gradient(135deg,#0f172a,#1e293b);color:#e2e8f0;padding:32px 40px;border-bottom:3px solid #7c3aed;display:flex;align-items:center;justify-content:space-between}
header h1{font-size:24px;font-weight:700;color:#fff;margin-bottom:4px}header p{font-size:14px;color:#94a3b8}
.back-link{color:#60a5fa;text-decoration:none;font-size:13px;padding:8px 16px;border:1px solid #334155;border-radius:8px;transition:all .2s}
.back-link:hover{background:#334155;color:#fff}
.container{max-width:900px;margin:32px auto;padding:0 24px}
.tabs{display:flex;gap:0;margin-bottom:24px;border-bottom:2px solid #e2e8f0}
.tab{padding:12px 24px;font-size:14px;font-weight:600;color:#64748b;cursor:pointer;border-bottom:2px solid transparent;margin-bottom:-2px;transition:all .2s}
.tab:hover{color:#1e293b}.tab.active{color:#7c3aed;border-bottom-color:#7c3aed}
.tab-panel{display:none}.tab-panel.active{display:block}
.section-title{font-size:14px;font-weight:600;color:#64748b;text-transform:uppercase;letter-spacing:.5px;margin-bottom:16px}
.card{display:flex;align-items:center;gap:20px;background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:20px 24px;margin-bottom:12px;text-decoration:none;color:inherit;transition:all .2s;cursor:pointer}
.card:hover{border-color:#7c3aed;box-shadow:0 4px 16px rgba(124,58,237,.1);transform:translateY(-1px)}
.card-avatar{width:52px;height:52px;background:linear-gradient(135deg,#7c3aed,#4f46e5);border-radius:12px;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:16px;flex-shrink:0}
.card-body{flex:1}.card-body h2{font-size:17px;font-weight:600;color:#1e293b;margin-bottom:6px}
.card-meta{display:flex;gap:8px;margin-bottom:6px}
.badge{font-size:11px;font-weight:600;padding:2px 10px;border-radius:10px}
.badge-blue{background:#dbeafe;color:#1d4ed8}.badge-gray{background:#f1f5f9;color:#475569}.badge-green{background:#d1fae5;color:#065f46}
.card-stats{font-size:12px;color:#94a3b8;display:flex;gap:16px}
.card-arrow{color:#cbd5e1;flex-shrink:0}.card:hover .card-arrow{color:#7c3aed}
.footer{text-align:center;padding:32px;font-size:12px;color:#94a3b8}
#md-modal{display:none;position:fixed;inset:0;background:rgba(0,0,0,.5);z-index:999;align-items:center;justify-content:center}
#md-modal-inner{background:#fff;border-radius:12px;width:95%;max-width:1000px;max-height:90vh;display:flex;flex-direction:column;position:relative;overflow:hidden}
#md-header{display:flex;align-items:center;justify-content:space-between;padding:16px 24px;border-bottom:1px solid #e2e8f0;background:#f8fafc}
#md-header h3{font-size:16px;color:#1e293b;margin:0}
#md-header-actions{display:flex;gap:8px}
.md-btn{padding:6px 14px;border-radius:6px;font-size:12px;font-weight:500;cursor:pointer;border:1px solid #e2e8f0;background:#fff;color:#475569;transition:all .2s}
.md-btn:hover{background:#f1f5f9}.md-btn-primary{background:#7c3aed;color:#fff;border-color:#7c3aed}
.md-btn-primary:hover{background:#6d28d9}.md-btn-save{background:#059669;color:#fff;border-color:#059669;display:none}
.md-btn-save:hover{background:#047857}
#md-rendered{flex:1;overflow-y:auto;padding:24px 32px;font-size:14px;line-height:1.7;color:#334155}
#md-rendered h1{font-size:24px;font-weight:700;color:#1e293b;margin:24px 0 12px;padding-bottom:8px;border-bottom:2px solid #e2e8f0}
#md-rendered h2{font-size:20px;font-weight:600;color:#334155;margin:20px 0 10px}
#md-rendered h3{font-size:16px;font-weight:600;color:#475569;margin:16px 0 8px}
#md-rendered p{margin:8px 0}#md-rendered ul,#md-rendered ol{margin:8px 0 8px 24px}
#md-rendered li{margin:4px 0}
#md-rendered table{width:100%;border-collapse:collapse;margin:12px 0;font-size:13px}
#md-rendered th{background:#e2e8f0;padding:8px 10px;text-align:left;font-weight:700;border:1px solid #cbd5e1}
#md-rendered td{padding:8px 10px;border:1px solid #e2e8f0}
#md-rendered code{background:#f1f5f9;padding:2px 5px;border-radius:3px;font-size:12px;color:#e11d48}
#md-rendered pre{background:#1e293b;padding:14px;border-radius:8px;overflow-x:auto;margin:12px 0}
#md-rendered pre code{background:none;color:#e2e8f0;padding:0}
#md-rendered blockquote{border-left:3px solid #7c3aed;padding-left:16px;color:#64748b;margin:12px 0}
#md-rendered strong{color:#1e293b}
#md-editor{flex:1;display:none;overflow:hidden}
#md-save-status{font-size:12px;color:#059669;margin-right:8px;display:none}
.md-btn-cancel{display:none}
.toastui-editor-defaultUI{border:none!important}
</style>
<link rel="stylesheet" href="https://uicdn.toast.com/editor/3.2.2/toastui-editor.min.css" />
</head>
<body><header><div><h1>Admin Dashboard</h1><p>Admin Portal</p></div><a href="/" class="back-link">&larr; Back to Chatroom</a></header>
<div class="container">
  <div class="tabs">
    <div class="tab active" onclick="switchTab('engagements')">Engagements (${metas.length})</div>
    <div class="tab" onclick="switchTab('skills')">Skills & Config (${skillsList.length + 1})</div>
  </div>
  <div id="tab-engagements" class="tab-panel active">${cardsHtml}</div>
  <div id="tab-skills" class="tab-panel">${skillsHtml}</div>
</div>
<div id="md-modal">
  <div id="md-modal-inner">
    <div id="md-header">
      <h3 id="md-title">Loading...</h3>
      <div id="md-header-actions">
        <span id="md-save-status"></span>
        <button class="md-btn" id="md-edit-btn" onclick="enterEdit()">Edit</button>
        <button class="md-btn md-btn-save" id="md-save-btn" onclick="saveContent()">Save</button>
        <button class="md-btn md-btn-cancel" id="md-cancel-btn" onclick="cancelEdit()">Cancel</button>
        <button class="md-btn" onclick="closeViewer()">&times; Close</button>
      </div>
    </div>
    <div id="md-rendered"></div>
    <div id="md-editor"></div>
  </div>
</div>
<div class="footer">Powered by UI-K Admin Assistant</div>
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<script src="https://uicdn.toast.com/editor/3.2.2/toastui-editor-all.min.js"></script>
<script>
var currentApiPath='';var currentContent='';var editor=null;var isEditing=false;
function switchTab(name){document.querySelectorAll('.tab').forEach(function(t){t.classList.remove('active')});document.querySelectorAll('.tab-panel').forEach(function(p){p.classList.remove('active')});event.target.classList.add('active');document.getElementById('tab-'+name).classList.add('active');}
function openViewer(apiPath,title){currentApiPath=apiPath;document.getElementById('md-title').textContent=title;document.getElementById('md-modal').style.display='flex';document.getElementById('md-rendered').style.display='block';document.getElementById('md-editor').style.display='none';document.getElementById('md-edit-btn').style.display='inline-block';document.getElementById('md-save-btn').style.display='none';document.getElementById('md-cancel-btn').style.display='none';document.getElementById('md-save-status').style.display='none';isEditing=false;fetch('/api/'+apiPath).then(function(r){return r.json()}).then(function(d){currentContent=d.content||'';document.getElementById('md-rendered').innerHTML=marked.parse(currentContent);});}
function enterEdit(){isEditing=true;document.getElementById('md-rendered').style.display='none';document.getElementById('md-editor').style.display='block';document.getElementById('md-edit-btn').style.display='none';document.getElementById('md-save-btn').style.display='inline-block';document.getElementById('md-cancel-btn').style.display='inline-block';if(editor){editor.destroy();editor=null;}editor=new toastui.Editor({el:document.getElementById('md-editor'),height:'100%',initialEditType:'wysiwyg',initialValue:currentContent,previewStyle:'tab',usageStatistics:false,toolbarItems:[['heading','bold','italic','strike'],['hr','quote'],['ul','ol','task'],['table','link'],['code','codeblock'],['scrollSync']]});}
function cancelEdit(){isEditing=false;if(editor){editor.destroy();editor=null;}document.getElementById('md-editor').style.display='none';document.getElementById('md-rendered').style.display='block';document.getElementById('md-edit-btn').style.display='inline-block';document.getElementById('md-save-btn').style.display='none';document.getElementById('md-cancel-btn').style.display='none';}
function saveContent(){if(!editor)return;var content=editor.getMarkdown();currentContent=content;fetch('/api/'+currentApiPath,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify({content:content})}).then(function(r){return r.json()}).then(function(d){var status=document.getElementById('md-save-status');status.textContent='Saved!';status.style.display='inline';setTimeout(function(){status.style.display='none';},2000);document.getElementById('md-rendered').innerHTML=marked.parse(content);});}
function closeViewer(){if(editor){editor.destroy();editor=null;}isEditing=false;document.getElementById('md-modal').style.display='none';}
document.getElementById('md-modal').addEventListener('click',function(e){if(e.target===this)closeViewer();});
</script></body></html>`);
});

// Skill/config file APIs
app.get('/api/skill/:folder', (req, res) => {
  const sp = path.join(__dirname, '.claude', 'skills', req.params.folder, 'SKILL.md');
  if (!fs.existsSync(sp)) return res.status(404).json({ error: 'Not found' });
  res.json({ name: req.params.folder, content: fs.readFileSync(sp, 'utf8') });
});
app.put('/api/skill/:folder', express.json({ limit: '5mb' }), (req, res) => {
  const sp = path.join(__dirname, '.claude', 'skills', req.params.folder, 'SKILL.md');
  if (!fs.existsSync(sp)) return res.status(404).json({ error: 'Not found' });
  fs.writeFileSync(sp, req.body.content, 'utf8');
  res.json({ status: 'ok' });
});
app.get('/api/claude-md', (req, res) => {
  const cp = path.join(__dirname, 'CLAUDE.md');
  if (!fs.existsSync(cp)) return res.status(404).json({ error: 'Not found' });
  res.json({ name: 'CLAUDE.md', content: fs.readFileSync(cp, 'utf8') });
});
app.put('/api/claude-md', express.json({ limit: '5mb' }), (req, res) => {
  const cp = path.join(__dirname, 'CLAUDE.md');
  fs.writeFileSync(cp, req.body.content, 'utf8');
  res.json({ status: 'ok' });
});

// Engagements JSON API
app.get('/api/engagements', (req, res) => {
  res.json({ engagements: discoverEngagements().map(readEngagementMeta) });
});

// Engagement viewer routes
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
  html = html.replace(/fetch\('\/api\//g, "fetch('api/");
  html = html.replace(/'\/api\//g, "'api/");
  res.type('html').send(html);
});

// Viewer API endpoints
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

function wpSortKey(fname) {
  const m = fname.match(/^([A-Z]\d+)(?:\.(\d+)|-([\w]+))?/);
  if (m) {
    const base = m[1];
    const sub = m[2] ? parseInt(m[2], 10) : m[3] ? 9000 : 0;
    const suffix = m[3] || '';
    return [base, sub, suffix, fname];
  }
  return [fname, 0, '', fname];
}

function compareWpSort(a, b) {
  const ka = wpSortKey(a), kb = wpSortKey(b);
  for (let i = 0; i < ka.length; i++) {
    if (ka[i] < kb[i]) return -1;
    if (ka[i] > kb[i]) return 1;
  }
  return 0;
}

app.get('/AWP_:slug/api/files', (req, res) => {
  const slug = 'AWP_' + req.params.slug;
  const engDir = path.join(CLIENTS_DIR, slug);
  try {
    const files = [];
    for (const folder of fs.readdirSync(engDir).sort()) {
      const fp = path.join(engDir, folder);
      if (fs.statSync(fp).isDirectory() && /^[A-Z]_/.test(folder)) {
        for (const fname of fs.readdirSync(fp).sort(compareWpSort)) {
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

// Static files for engagement folders
app.use('/AWP_:slug', (req, res, next) => {
  const slug = 'AWP_' + req.params.slug;
  const engDir = path.join(CLIENTS_DIR, slug);
  if (!fs.existsSync(engDir)) return res.status(404).send('Not found');
  express.static(engDir)(req, res, next);
});

// ── HTML escape ───────────────────────────────────────────────────
function esc(str) {
  return String(str).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

// ── Exported entry point ──────────────────────────────────────────
export function startWebServer(state) {
  const server = http.createServer(app);
  const wss = new WebSocketServer({ server });

  // Wire log into state so channel.mjs can use it
  state.log = log;

  // Expose conversation persistence for channel.mjs (router replies)
  state.saveConversation = ({ role, content, for_user, worker_id }) => {
    try {
      convInsert.run({
        username: for_user || 'SYSTEM',
        role,
        content,
        files: null,
        for_user: for_user || null,
        worker_id: worker_id || null,
        session_id: String(state.sessionStartTime),
      });
    } catch (e) { /* don't crash on DB errors */ }
  };

  // Expose conversation loader for worker context injection
  state.loadUserContext = (username, limit) => {
    try {
      const rows = convLoadForUser.all({ username, limit: limit || MAX_WORKER_CONTEXT * 2 });
      return rows.reverse().map(row => ({ role: row.role, content: row.content }));
    } catch (e) { return []; }
  };

  // ── Broadcast helpers ───────────────────────────────────────────
  function broadcast(msg) {
    const data = JSON.stringify(msg);
    for (const [ws, info] of state.clients) {
      if (info.authenticated && ws.readyState === 1) {
        ws.send(data);
      }
    }
  }
  state.broadcast = broadcast;

  function broadcastUserList() {
    const seen = new Set();
    const users = [];
    for (const [, info] of state.clients) {
      if (info.authenticated && info.username && !seen.has(info.username)) {
        seen.add(info.username);
        users.push(info.username);
      }
    }
    broadcast({ type: 'userList', users });
  }

  function broadcastQueueStatus() {
    broadcast({
      type: 'queueStatus',
      currentUser: state.currentTurn ? state.currentTurn.username : null,
      queue: state.messageQueue.map((m, i) => ({ username: m.username, position: i + 1 })),
    });
  }
  state.broadcastQueueStatus = broadcastQueueStatus;

  // ── Targeted messaging (send to specific user only) ────────────
  function sendToUser(username, msg) {
    const data = JSON.stringify(msg);
    for (const [ws, info] of state.clients) {
      if (info.authenticated && info.username === username && ws.readyState === 1) {
        ws.send(data);
      }
    }
  }

  function broadcastWorkerStatus() {
    const workers = getActiveWorkers();
    broadcast({
      type: 'workerStatus',
      workers: Array.from(workers.values()).map(w => ({
        username: w.username,
        startTime: w.startTime,
        elapsed: Date.now() - w.startTime,
        status: 'processing',
        currentActivity: w.currentActivity || 'Starting...',
        taskPreview: w.taskPreview || '',
        toolCalls: w.toolCalls || 0,
        turns: w.turns || 0,
      })),
    });
  }
  state.broadcastWorkerStatus = broadcastWorkerStatus;

  // Periodically broadcast worker status so elapsed times stay fresh
  setInterval(() => {
    if (getActiveWorkers().size > 0) broadcastWorkerStatus();
  }, 3000);

  // ── Worker spawner (called by dispatch_worker tool) ────────────
  state.spawnWorker = (username, content, files) => {
    const model = process.env.CLAUDE_MODEL || 'opus';

    // Load recent conversation context for this user
    const conversationContext = state.loadUserContext(username, MAX_WORKER_CONTEXT * 2);

    // Notify user that a worker is starting
    sendToUser(username, { type: 'workerStart', for_user: username });
    // Also broadcast so everyone can see who's being served
    broadcast({ type: 'claudeProgress', content: `Working on ${username}'s request...`, for_user: username });

    spawnWorker(username, content, {
      conversationContext,
      model,
      cwd: process.env.WORKSPACE_DIR || path.resolve(__dirname),
      log,
      onChunk: (text) => {
        sendToUser(username, { type: 'workerChunk', content: text, for_user: username });
      },
      onToolUse: (tool, label) => {
        sendToUser(username, { type: 'workerToolUse', tool, label, for_user: username });
        broadcastWorkerStatus(); // update activity display for all users
      },
      onResult: (result) => {
        // Send final response to the user
        sendToUser(username, { type: 'workerComplete', content: result.text, for_user: username, cost: result.cost });
        // Also broadcast the final reply so all users see it in chat
        broadcast({ type: 'claudeReply', content: result.text, for_user: username });
        state.chatHistory.push({ type: 'claude', content: result.text, timestamp: Date.now(), for_user: username });
        if (state.chatHistory.length > MAX_HISTORY) state.chatHistory.shift();
        state.sessionStats.messages++;

        // Persist assistant reply to DB
        try {
          convInsert.run({
            username: 'ASSISTANT',
            role: 'assistant',
            content: result.text,
            files: null,
            for_user: username,
            worker_id: null,
            session_id: String(state.sessionStartTime),
          });
        } catch (e) { /* don't crash on DB errors */ }
        // Defer worker status broadcast to next tick so the event loop can process
        // the workerComplete/claudeReply messages first, preventing UI freeze
        setImmediate(() => broadcastWorkerStatus());
      },
      onError: (err) => {
        sendToUser(username, { type: 'workerError', content: err, for_user: username });
        broadcast({ type: 'claudeReply', content: `[Error processing ${username}'s request: ${err}]`, for_user: username });
        setImmediate(() => broadcastWorkerStatus());
      },
    });

    broadcastWorkerStatus();
  };

  // ── Queue Management ────────────────────────────────────────────
  function enqueue(username, content, ws, files) {
    const existing = state.messageQueue.findIndex(m => m.username === username);
    if (existing !== -1) {
      state.messageQueue[existing].content = content;
      state.messageQueue[existing].ws = ws;
      state.messageQueue[existing].files = files;
      log('info', 'queue', 'Message replaced in queue', { username, data: { position: existing } });
      return false;
    }
    state.messageQueue.push({ username, content, ws, files });
    log('info', 'queue', 'Message enqueued', { username, data: { position: state.messageQueue.length, content: content.slice(0, 200) } });
    return true;
  }

  // ── WebSocket Handling ──────────────────────────────────────────
  wss.on('connection', (ws) => {
    state.clients.set(ws, { username: null, authenticated: false });
    log('info', 'ws', 'New WebSocket connection', { data: { total_clients: state.clients.size } });

    ws.on('message', (raw) => {
      let msg;
      try { msg = JSON.parse(raw.toString()); } catch { return; }

      const info = state.clients.get(ws);
      if (!info) return;

      if (msg.type === 'auth') {
        if (msg.password === PASSWORD) {
          info.authenticated = true;
          log('info', 'auth', 'Authentication successful', { data: { total_clients: state.clients.size } });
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

        // Load persisted per-user conversation history from DB
        let historyToSend = state.chatHistory;
        try {
          const dbRows = convLoadForUser.all({ username, limit: MAX_HISTORY_ON_JOIN });
          if (dbRows.length > 0) {
            historyToSend = dbRows.reverse().map(row => ({
              type: row.role === 'user' ? 'user' : 'claude',
              username: row.role === 'user' ? row.username : undefined,
              content: row.content,
              files: row.files ? JSON.parse(row.files) : undefined,
              for_user: row.for_user || undefined,
              timestamp: new Date(row.ts).getTime(),
            }));
          }
        } catch (e) { /* fall back to in-memory history */ }
        ws.send(JSON.stringify({ type: 'history', messages: historyToSend }));
        ws.send(JSON.stringify({
          type: 'queueStatus',
          currentUser: state.currentTurn ? state.currentTurn.username : null,
          queue: state.messageQueue.map((m, i) => ({ username: m.username, position: i + 1 })),
        }));
        ws.send(JSON.stringify({
          type: 'sessionStats',
          messages: state.sessionStats.messages,
          turns: state.sessionStats.turns,
          toolCalls: state.sessionStats.toolCalls,
          uptimeMin: Math.round((Date.now() - state.sessionStartTime) / 60000),
        }));
        broadcastUserList();
        broadcastQueueStatus();
        return;
      }

      // Model toggle — read-only in channel mode
      if (msg.type === 'setModel') {
        broadcast({ type: 'claudeReply', content: 'Model is fixed at startup in Channels mode. Restart Claude Code with a different `--model` flag to change.' });
        state.chatHistory.push({ type: 'claude', content: 'Model is fixed at startup in Channels mode.', timestamp: Date.now() });
        return;
      }

      if (msg.type === 'message') {
        if (!info.username) return;
        const content = String(msg.content || '').slice(0, 4000).trim();
        if (!content && !msg.files?.length) return;

        // /new command — warn about restart requirement
        if (content.toLowerCase().trim() === '/new') {
          broadcast({ type: 'claudeReply', content: 'Session reset is not available in Channels mode. To start a fresh session, restart Claude Code.' });
          state.chatHistory.push({ type: 'claude', content: 'Session reset not available in Channels mode.', timestamp: Date.now() });
          return;
        }

        // /context command — local stats only
        if (content.toLowerCase().trim() === '/context') {
          const uptime = Math.round((Date.now() - state.sessionStartTime) / 60000);
          const contextMsg = [
            `**Session Context** (Channels mode)`,
            `Session age: ${uptime} min`,
            `Messages processed: ${state.sessionStats.messages}`,
            `Turns completed: ${state.sessionStats.turns}`,
            `Queue depth: ${state.messageQueue.length}`,
            `Chat history buffer: ${state.chatHistory.length} items`,
          ].join('\n');
          broadcast({ type: 'claudeReply', content: contextMsg });
          state.chatHistory.push({ type: 'claude', content: contextMsg, timestamp: Date.now() });
          return;
        }

        // /usage command — local stats only
        if (content.toLowerCase().trim() === '/usage') {
          const uptime = Math.round((Date.now() - state.sessionStartTime) / 60000);
          const usageMsg = [
            `**Session Usage** (Channels mode)`,
            `Messages: ${state.sessionStats.messages}`,
            `Turns: ${state.sessionStats.turns}`,
            `Session duration: ${uptime} min`,
            ``,
            `*Note: Detailed cost/token tracking is not available in Channels mode.*`,
          ].join('\n');
          broadcast({ type: 'claudeReply', content: usageMsg });
          state.chatHistory.push({ type: 'claude', content: usageMsg, timestamp: Date.now() });
          return;
        }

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
          data: { content: content.slice(0, 500), files: files.map(f => ({ filename: f.filename, path: f.path })), file_count: files.length },
        });

        state.chatHistory.push({
          type: 'user', username: info.username, content: displayContent,
          files: files.map(f => ({ filename: f.filename, url: f.url })),
          timestamp: Date.now(),
        });
        if (state.chatHistory.length > MAX_HISTORY) state.chatHistory.shift();

        // Persist user message to DB
        try {
          convInsert.run({
            username: info.username,
            role: 'user',
            content: displayContent,
            files: files.length ? JSON.stringify(files.map(f => ({ filename: f.filename, url: f.url }))) : null,
            for_user: null,
            worker_id: null,
            session_id: String(state.sessionStartTime),
          });
        } catch (e) { /* don't crash on DB errors */ }

        broadcast({
          type: 'userMessage', username: info.username, content: displayContent,
          files: files.map(f => ({ filename: f.filename, url: f.url })),
        });

        enqueue(info.username, claudeContent, ws, files);
        broadcastQueueStatus();
        // Trigger queue processing via router
        if (state.processQueue) state.processQueue();
        return;
      }
    });

    ws.on('close', () => {
      const info = state.clients.get(ws);
      state.clients.delete(ws);
      const idx = state.messageQueue.findIndex(m => m.ws === ws);
      if (idx !== -1) state.messageQueue.splice(idx, 1);
      if (info?.username) {
        log('info', 'ws', `User disconnected: ${info.username}`, {
          username: info.username,
          data: { remaining_clients: state.clients.size },
        });
        broadcastUserList();
        broadcastQueueStatus();
      }
    });
  });

  // ── WebSocket Heartbeat ─────────────────────────────────────────
  const HEARTBEAT_INTERVAL = 30000;
  setInterval(() => {
    for (const [ws, info] of state.clients) {
      if (ws.readyState !== 1) continue;
      if (info.waitingPong) {
        log('warn', 'ws', 'Client heartbeat timeout, terminating', { username: info.username });
        ws.terminate();
        continue;
      }
      info.waitingPong = true;
      ws.ping();
    }
  }, HEARTBEAT_INTERVAL);

  wss.on('connection', (ws) => {
    ws.on('pong', () => {
      const info = state.clients.get(ws);
      if (info) info.waitingPong = false;
    });
  });

  // ── Graceful Shutdown ───────────────────────────────────────────
  process.on('SIGINT', () => { log('info', 'server', 'Shutting down (SIGINT)'); killAll(); db.close(); process.exit(0); });
  process.on('SIGTERM', () => { log('info', 'server', 'Shutting down (SIGTERM)'); killAll(); db.close(); process.exit(0); });

  // ── Start ───────────────────────────────────────────────────────
  server.listen(PORT, () => {
    log('info', 'server', `Channel web server started on port ${PORT}`, {
      data: { port: PORT, password_set: PASSWORD !== 'changeme', db_path: DB_PATH },
    });
    process.stderr.write(`[UI-K Channel] Web UI: http://localhost:${PORT}\n`);
    process.stderr.write(`[UI-K Channel] Password: ${PASSWORD === 'changeme' ? 'Using default "changeme"' : 'Custom password set'}\n`);
  });
}
