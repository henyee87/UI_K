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
app.use(express.static(path.join(__dirname, 'public'), { etag: false, maxAge: 0 }));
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
    // Support both nested format (data.company.name) and flat format (data.variables['company.name'].value)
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
  // Discover skills
  const skillsDir = path.join(__dirname, '..', '.claude', 'skills');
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
  // Read CLAUDE.md
  const claudeMdPath = path.join(__dirname, '..', 'CLAUDE.md');
  let claudeMdContent = '';
  try { claudeMdContent = fs.readFileSync(claudeMdPath, 'utf8'); } catch {}
  const claudeMdLines = claudeMdContent.split('\n').length;

  let skillsHtml = '';
  // CLAUDE.md card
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

  res.send(`<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>Auditor Dashboard</title>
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
<body><header><div><h1>Auditor Dashboard</h1><p>Audit Engagement Portal</p></div><a href="/" class="back-link">&larr; Back to Chatroom</a></header>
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
<div class="footer">Powered by UI-K Audit Assistant</div>
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<script src="https://uicdn.toast.com/editor/3.2.2/toastui-editor-all.min.js"></script>
<script>
var currentApiPath = '';
var currentContent = '';
var editor = null;
var isEditing = false;

function switchTab(name){
  document.querySelectorAll('.tab').forEach(function(t){t.classList.remove('active')});
  document.querySelectorAll('.tab-panel').forEach(function(p){p.classList.remove('active')});
  event.target.classList.add('active');
  document.getElementById('tab-'+name).classList.add('active');
}

function openViewer(apiPath, title) {
  currentApiPath = apiPath;
  document.getElementById('md-title').textContent = title;
  document.getElementById('md-modal').style.display = 'flex';
  document.getElementById('md-rendered').style.display = 'block';
  document.getElementById('md-editor').style.display = 'none';
  document.getElementById('md-edit-btn').style.display = 'inline-block';
  document.getElementById('md-save-btn').style.display = 'none';
  document.getElementById('md-cancel-btn').style.display = 'none';
  document.getElementById('md-save-status').style.display = 'none';
  isEditing = false;
  fetch('/api/' + apiPath).then(function(r){return r.json()}).then(function(d){
    currentContent = d.content || '';
    document.getElementById('md-rendered').innerHTML = marked.parse(currentContent);
  });
}

function enterEdit() {
  isEditing = true;
  document.getElementById('md-rendered').style.display = 'none';
  document.getElementById('md-editor').style.display = 'block';
  document.getElementById('md-edit-btn').style.display = 'none';
  document.getElementById('md-save-btn').style.display = 'inline-block';
  document.getElementById('md-cancel-btn').style.display = 'inline-block';
  // Destroy old editor if exists
  if (editor) { editor.destroy(); editor = null; }
  editor = new toastui.Editor({
    el: document.getElementById('md-editor'),
    height: '100%',
    initialEditType: 'wysiwyg',
    initialValue: currentContent,
    previewStyle: 'tab',
    usageStatistics: false,
    toolbarItems: [
      ['heading', 'bold', 'italic', 'strike'],
      ['hr', 'quote'],
      ['ul', 'ol', 'task'],
      ['table', 'link'],
      ['code', 'codeblock'],
      ['scrollSync']
    ]
  });
}

function cancelEdit() {
  isEditing = false;
  if (editor) { editor.destroy(); editor = null; }
  document.getElementById('md-editor').style.display = 'none';
  document.getElementById('md-rendered').style.display = 'block';
  document.getElementById('md-edit-btn').style.display = 'inline-block';
  document.getElementById('md-save-btn').style.display = 'none';
  document.getElementById('md-cancel-btn').style.display = 'none';
}

function saveContent() {
  if (!editor) return;
  var content = editor.getMarkdown();
  currentContent = content;
  fetch('/api/' + currentApiPath, {
    method: 'PUT',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({ content: content })
  }).then(function(r){return r.json()}).then(function(d){
    var status = document.getElementById('md-save-status');
    status.textContent = 'Saved!';
    status.style.display = 'inline';
    setTimeout(function(){ status.style.display = 'none'; }, 2000);
    // Update rendered view
    document.getElementById('md-rendered').innerHTML = marked.parse(content);
  });
}

function closeViewer() {
  if (editor) { editor.destroy(); editor = null; }
  isEditing = false;
  document.getElementById('md-modal').style.display = 'none';
}

document.getElementById('md-modal').addEventListener('click', function(e) {
  if (e.target === this) closeViewer();
});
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
  const cp = path.join(__dirname, '..', 'CLAUDE.md');
  if (!fs.existsSync(cp)) return res.status(404).json({ error: 'Not found' });
  res.json({ name: 'CLAUDE.md', content: fs.readFileSync(cp, 'utf8') });
});
app.put('/api/claude-md', express.json({ limit: '5mb' }), (req, res) => {
  const cp = path.join(__dirname, '..', 'CLAUDE.md');
  fs.writeFileSync(cp, req.body.content, 'utf8');
  // Also sync to UI_K/CLAUDE.md (keep in sync)
  const ucp = path.join(__dirname, 'CLAUDE.md');
  if (fs.existsSync(ucp)) {
    // Read UI_K version, preserve the Chat Commands section (lines before ## Content Filter)
    const uiContent = fs.readFileSync(ucp, 'utf8');
    const chatCmdMatch = uiContent.match(/## Chat Commands & Controls[\s\S]*?(?=\n## Content Filter)/);
    if (chatCmdMatch) {
      const rootContent = req.body.content;
      const synced = rootContent.replace(/\n## Content Filter/, '\n' + chatCmdMatch[0] + '\n## Content Filter');
      fs.writeFileSync(ucp, synced, 'utf8');
    }
  }
  res.json({ status: 'ok' });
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

function wpSortKey(fname) {
  // Sort: parent WP (E4_) before sub-WPs (E4.1_, E4.2_) before companion (E4-S_)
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
let sessionStartTime = Date.now();
let activeModel = 'opus';
let sessionStats = { messages: 0, turns: 0, toolCalls: 0, costUsd: 0, model: null, inputTokens: 0, outputTokens: 0, cacheRead: 0, cacheCreate: 0, contextWindow: 1000000 };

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
  const seen = new Set();
  const users = [];
  for (const [, info] of clients) {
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
    '--model', activeModel,
    '--dangerously-skip-permissions',
    '--max-turns', '500',
    '--append-system-prompt', 'IMPORTANT: You are running in non-interactive mode (-p). NEVER ask for confirmation, approval, or permission. NEVER say "waiting for approval" or "shall I proceed". Always execute tasks immediately and completely in one shot.',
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
        sessionStats.messages++;
        sessionStats.turns += turnCount;
        sessionStats.toolCalls += toolCalls.length;
        sessionStats.costUsd += ev.total_cost_usd || ev.cost_usd || 0;
        if (ev.model) sessionStats.model = ev.model;
        // Extract token usage from result event
        const usage = ev.usage || {};
        const mUsage = ev.modelUsage || {};
        // Aggregate across all models (opusplan uses both Opus + Sonnet)
        let totalInput = 0, totalOutput = 0, maxWindow = 0;
        for (const m of Object.values(mUsage)) {
          totalInput += (m.inputTokens || 0) + (m.cacheReadInputTokens || 0) + (m.cacheCreationInputTokens || 0);
          totalOutput += m.outputTokens || 0;
          if (m.contextWindow > maxWindow) maxWindow = m.contextWindow;
        }
        // Fallback to usage object if modelUsage is empty
        if (!totalInput && !totalOutput) {
          totalInput = (usage.input_tokens || 0) + (usage.cache_read_input_tokens || 0) + (usage.cache_creation_input_tokens || 0);
          totalOutput = usage.output_tokens || 0;
        }
        sessionStats.inputTokens = totalInput;
        sessionStats.outputTokens = totalOutput;
        sessionStats.contextWindow = maxWindow || 1000000;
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
            cost_usd: ev.total_cost_usd || ev.cost_usd || null,
            model: ev.model || null,
            tokens: { input: sessionStats.inputTokens, output: sessionStats.outputTokens, window: sessionStats.contextWindow },
          },
        });
        broadcast({ type: 'claudeResponse', content: finalText });
        broadcast({
          type: 'sessionStats',
          messages: sessionStats.messages,
          turns: sessionStats.turns,
          toolCalls: sessionStats.toolCalls,
          costUsd: sessionStats.costUsd,
          model: sessionStats.model,
          inputTokens: sessionStats.inputTokens,
          outputTokens: sessionStats.outputTokens,
          contextWindow: sessionStats.contextWindow,
          uptimeMin: Math.round((Date.now() - sessionStartTime) / 60000),
          sessionId: sessionId ? sessionId.slice(0, 8) : null,
        });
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
      // Send current model and session stats
      ws.send(JSON.stringify({ type: 'modelChanged', model: activeModel }));
      ws.send(JSON.stringify({
        type: 'sessionStats',
        messages: sessionStats.messages, turns: sessionStats.turns,
        toolCalls: sessionStats.toolCalls, costUsd: sessionStats.costUsd,
        model: activeModel, inputTokens: sessionStats.inputTokens,
        outputTokens: sessionStats.outputTokens, contextWindow: sessionStats.contextWindow,
        uptimeMin: Math.round((Date.now() - sessionStartTime) / 60000), sessionId: sessionId ? sessionId.slice(0, 8) : null,
      }));
      broadcastUserList();
      broadcastQueueStatus();
      return;
    }

    if (msg.type === 'setModel') {
      const allowed = ['opus', 'sonnet', 'haiku'];
      const newModel = String(msg.model || '').toLowerCase();
      if (!allowed.includes(newModel)) return;
      activeModel = newModel;
      const labels = { opus: 'Opus 4.6 (1M)', sonnet: 'Sonnet 4.6 (200K)', haiku: 'Haiku 4.5 (200K)' };
      log('info', 'model', `Model changed to ${activeModel} by ${info.username}`, { username: info.username });
      broadcast({ type: 'modelChanged', model: activeModel });
      broadcast({ type: 'claudeResponse', content: `🔄 Model switched to **${labels[activeModel]}**. Next message uses the new model.` });
      chatHistory.push({ type: 'claude', content: `Model switched to ${activeModel}.`, timestamp: Date.now() });
      return;
    }

    if (msg.type === 'message') {
      if (!info.username) return;
      const content = String(msg.content || '').slice(0, 4000).trim();
      if (!content && !msg.files?.length) return;

      // /new command — reset session to save tokens
      if (content.toLowerCase().trim() === '/new') {
        const oldSession = sessionId;
        sessionId = null;
        sessionStartTime = Date.now();
        sessionStats = { messages: 0, turns: 0, toolCalls: 0, costUsd: 0, model: null, inputTokens: 0, outputTokens: 0, cacheRead: 0, cacheCreate: 0, contextWindow: 1000000 };
        log('info', 'session', `Session reset by ${info.username}`, {
          username: info.username,
          data: { old_session: oldSession },
        });
        broadcast({ type: 'claudeResponse', content: '🔄 Session reset. Next message starts a fresh conversation.' });
        broadcast({ type: 'sessionStats', messages: 0, turns: 0, toolCalls: 0, costUsd: 0, model: 'opusplan', inputTokens: 0, outputTokens: 0, contextWindow: 1000000, uptimeMin: 0, sessionId: null });
        chatHistory.push({ type: 'claude', content: '🔄 Session reset.', timestamp: Date.now() });
        return;
      }

      // /context command — show session context info
      if (content.toLowerCase().trim() === '/context') {
        const uptime = Math.round((Date.now() - sessionStartTime) / 60000);
        const status = sessionId ? `Active (${sessionId.slice(0, 8)}...)` : 'No active session';
        const contextMsg = [
          `📊 **Session Context**`,
          `├ Status: ${status}`,
          `├ Session age: ${uptime} min`,
          `├ Messages in session: ${sessionStats.messages}`,
          `├ Total turns: ${sessionStats.turns}`,
          `├ Tool calls: ${sessionStats.toolCalls}`,
          `├ Model: ${sessionStats.model || 'opusplan'}`,
          `└ Chat history buffer: ${chatHistory.length} items`,
          ``,
          `💡 Type **/new** to reset session and save tokens.`,
        ].join('\n');
        broadcast({ type: 'claudeResponse', content: contextMsg });
        chatHistory.push({ type: 'claude', content: contextMsg, timestamp: Date.now() });
        return;
      }

      // /usage command — show cost tracking
      if (content.toLowerCase().trim() === '/usage') {
        const uptime = Math.round((Date.now() - sessionStartTime) / 60000);
        const cost = sessionStats.costUsd;
        const costDisplay = cost > 0 ? `$${cost.toFixed(4)}` : 'Not available (API key may not report cost)';
        const avgCost = sessionStats.messages > 0 && cost > 0
          ? `$${(cost / sessionStats.messages).toFixed(4)}`
          : 'N/A';
        const usageMsg = [
          `💰 **Session Usage**`,
          `├ Total cost: ${costDisplay}`,
          `├ Messages: ${sessionStats.messages}`,
          `├ Avg cost/message: ${avgCost}`,
          `├ Total turns: ${sessionStats.turns}`,
          `├ Tool calls: ${sessionStats.toolCalls}`,
          `├ Session duration: ${uptime} min`,
          `└ Model: ${sessionStats.model || 'opusplan'}`,
          ``,
          `💡 Type **/new** to reset session and save tokens.`,
        ].join('\n');
        broadcast({ type: 'claudeResponse', content: usageMsg });
        chatHistory.push({ type: 'claude', content: usageMsg, timestamp: Date.now() });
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
