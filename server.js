const express = require('express');
const http = require('http');
const { WebSocketServer } = require('ws');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

const PORT = process.env.PORT || 8080;
const PASSWORD = process.env.UI_K_PASSWORD || 'changeme';
const MAX_HISTORY = 100;
const UPLOAD_DIR = path.join(__dirname, 'uploads');
if (!fs.existsSync(UPLOAD_DIR)) fs.mkdirSync(UPLOAD_DIR, { recursive: true });

const app = express();
app.use(express.static(path.join(__dirname, 'public')));
// Serve uploaded images for display in chat
app.use('/uploads', express.static(UPLOAD_DIR));

// ── File Upload Endpoint ───────────────────────────────────────────
app.post('/upload', (req, res) => {
  // Check auth via header
  const authPw = req.headers['x-password'];
  if (authPw !== PASSWORD) {
    return res.status(401).json({ error: 'Unauthorized' });
  }

  const chunks = [];
  req.on('data', (chunk) => chunks.push(chunk));
  req.on('end', () => {
    const body = Buffer.concat(chunks);
    if (body.length > 10 * 1024 * 1024) {
      return res.status(413).json({ error: 'File too large (max 10MB)' });
    }

    const filename = req.headers['x-filename'] || 'upload.png';
    // Sanitize filename
    const safeName = `${Date.now()}-${filename.replace(/[^a-zA-Z0-9._-]/g, '_')}`;
    const filePath = path.join(UPLOAD_DIR, safeName);
    fs.writeFileSync(filePath, body);
    console.log(`[UI_K] File uploaded: ${safeName} (${body.length} bytes)`);
    res.json({ filename: safeName, path: filePath, url: `/uploads/${safeName}` });
  });
});

const server = http.createServer(app);
const wss = new WebSocketServer({ server });

// ── State ──────────────────────────────────────────────────────────
const clients = new Map();     // ws → { username, authenticated }
const chatHistory = [];        // { type, username?, content, timestamp }
const messageQueue = [];       // { username, content, ws }
let currentTurn = null;        // { username, content, ws }
let claudeProcess = null;
let sessionId = null;          // Claude session ID for --resume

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
    '--max-turns', '30',
  ];

  // Resume session if we have one
  if (sessionId) {
    args.push('--resume', sessionId);
    args.push('--continue', prompt);
  } else {
    args.push(prompt);
  }

  console.log(`[UI_K] Spawning Claude for [${username}]: ${content.slice(0, 80)}`);
  console.log(`[UI_K] Session: ${sessionId || 'new'}`);

  claudeProcess = spawn('claude', args, {
    cwd: process.env.WORKSPACE_DIR || process.env.HOME,
    env,
    stdio: ['ignore', 'pipe', 'pipe'],
  });

  let buffer = '';
  let responseText = '';

  claudeProcess.stdout.on('data', (chunk) => {
    const raw = chunk.toString();
    console.log('[Claude stdout raw]', raw.slice(0, 500));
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
        for (const block of ev.message.content) {
          if (block.type === 'text' && block.text) {
            responseText += block.text;
            console.log(`[UI_K] Broadcasting chunk: "${block.text.slice(0, 100)}"`);
            broadcast({ type: 'claudeChunk', content: block.text });
          }
          if (block.type === 'tool_use') {
            const label = toolLabel(block.name, block.input);
            broadcast({ type: 'claudeChunk', content: `\n🔧 *${label}*\n` });
          }
        }
      }

      // Result — turn complete
      if (ev.type === 'result') {
        if (ev.session_id) {
          sessionId = ev.session_id;
          console.log(`[UI_K] Session ID: ${sessionId}`);
        }
        const finalText = ev.result || responseText || '(empty response)';
        console.log(`[UI_K] Result: "${finalText.slice(0, 200)}"`);
        // Always send the final text to ensure frontend gets it
        broadcast({ type: 'claudeResponse', content: finalText });
        chatHistory.push({ type: 'claude', content: finalText, timestamp: Date.now() });
        if (chatHistory.length > MAX_HISTORY) chatHistory.shift();
        // Clear turn here (not in close handler)
        currentTurn = null;
        broadcastQueueStatus();
        setTimeout(processQueue, 100);
      }
    }
  });

  claudeProcess.stderr.on('data', (chunk) => {
    console.log('[Claude stderr]', chunk.toString().trim());
  });

  claudeProcess.on('close', (code) => {
    console.log(`[UI_K] Claude process exited (code ${code})`);
    claudeProcess = null;

    // If no result was sent (e.g. crash), send error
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
    console.error('[UI_K] Claude spawn error:', err.message);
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
    return false;
  }
  messageQueue.push({ username, content, ws });
  return true;
}

function processQueue() {
  if (currentTurn) return;
  if (messageQueue.length === 0) return;

  const next = messageQueue.shift();
  currentTurn = next;
  broadcastQueueStatus();
  sendToClaude(next.username, next.content);
}

// ── WebSocket Handling ─────────────────────────────────────────────
wss.on('connection', (ws) => {
  clients.set(ws, { username: null, authenticated: false });

  ws.on('message', (raw) => {
    let msg;
    try { msg = JSON.parse(raw.toString()); } catch { return; }

    const info = clients.get(ws);
    if (!info) return;

    if (msg.type === 'auth') {
      if (msg.password === PASSWORD) {
        info.authenticated = true;
        ws.send(JSON.stringify({ type: 'authResult', success: true }));
      } else {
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
      ws.send(JSON.stringify({ type: 'history', messages: chatHistory }));
      broadcastUserList();
      broadcastQueueStatus();
      return;
    }

    if (msg.type === 'message') {
      if (!info.username) return;
      const content = String(msg.content || '').slice(0, 4000).trim();
      if (!content && !msg.files?.length) return;

      // Build display content and Claude prompt
      let displayContent = content;
      let claudeContent = content;
      const files = msg.files || []; // [{ filename, path, url }]

      if (files.length > 0) {
        const fileNames = files.map(f => f.filename).join(', ');
        displayContent = content ? `${content}\n📎 ${fileNames}` : `📎 ${fileNames}`;
        // Tell Claude about attached files with their paths
        const filePaths = files.map(f => f.path).join('\n');
        claudeContent = content
          ? `${content}\n\n[Attached files — read them to see the content:\n${filePaths}]`
          : `[Attached files — read them to see the content:\n${filePaths}]`;
      }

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
      broadcastUserList();
      broadcastQueueStatus();
    }
  });
});

// ── Start ──────────────────────────────────────────────────────────
server.listen(PORT, () => {
  console.log(`[UI_K] Server running on http://localhost:${PORT}`);
  console.log(`[UI_K] Password: ${PASSWORD === 'changeme' ? '⚠️  Using default "changeme" — set UI_K_PASSWORD!' : '✓ Custom password set'}`);
  console.log(`[UI_K] Mode: spawn-per-message with --resume`);
});
