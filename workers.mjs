// ── Worker Subprocess Manager ────────────────────────────────────
// Spawns and manages concurrent `claude -p` worker subprocesses.
// Each worker handles one user task independently with full tool access.

import { spawn } from 'child_process';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const WORKER_TIMEOUT = 30 * 60 * 1000; // 30 minutes

const WORKER_SYSTEM_PROMPT = `IMPORTANT: You are running as a worker subprocess in non-interactive mode (-p).
NEVER ask for confirmation, approval, or permission. NEVER say "waiting for approval" or "shall I proceed".
Always execute tasks immediately and completely in one shot.
When you create or modify files for the user, save them to the uploads/ folder with a timestamp prefix (e.g. {Date.now()}-filename.xlsx) and provide a clickable download link in markdown: [Download filename](/uploads/timestamp-filename).`;

const activeWorkers = new Map(); // workerId -> workerInfo
let nextWorkerId = 1;

function toolLabel(name, input) {
  const labels = {
    Read: 'Reading', Write: 'Writing', Edit: 'Editing',
    Bash: 'Running command', Glob: 'Searching files', Grep: 'Searching code',
    WebFetch: 'Fetching page', WebSearch: 'Searching web',
  };
  const base = labels[name] || `Using ${name}`;
  if (input?.file_path) return `${base}: ${input.file_path.split(/[/\\]/).pop()}`;
  if (input?.command) return `${base}: ${input.command.slice(0, 40)}`;
  if (input?.pattern) return `${base}: "${input.pattern}"`;
  return base;
}

/**
 * Spawn a claude -p worker subprocess for a user task.
 * @param {string} username - Who the task is for
 * @param {string} content  - The task prompt (including file attachment info)
 * @param {object} opts     - { model, cwd, log, onChunk, onToolUse, onResult, onError }
 * @returns {string} workerId
 */
export function spawnWorker(username, content, opts = {}) {
  const {
    conversationContext = [],
    model = 'opus',
    cwd = path.resolve(__dirname, '..'),
    log = () => {},
    onChunk = () => {},
    onToolUse = () => {},
    onResult = () => {},
    onError = () => {},
  } = opts;

  const workerId = String(nextWorkerId++);

  // Build prompt with conversation history for continuity
  let contextBlock = '';
  if (conversationContext.length > 0) {
    const formatted = conversationContext.map(msg => {
      if (msg.role === 'user') return `[${username}]: ${msg.content.slice(0, 500)}`;
      return `[Assistant]: ${msg.content.slice(0, 500)}`;
    }).join('\n\n');
    contextBlock = `=== Recent conversation history with ${username} ===\n${formatted}\n=== End of history ===\n\n`;
  }
  const prompt = `${contextBlock}[${username}]: ${content}`;

  const env = { ...process.env };
  env.CI = '1';
  delete env.CLAUDECODE;
  delete env.TERM_PROGRAM;

  const args = [
    '-p',
    '--output-format', 'stream-json',
    '--verbose',
    '--model', model,
    '--dangerously-skip-permissions',
    '--max-turns', '500',
    '--append-system-prompt', WORKER_SYSTEM_PROMPT,
    prompt,
  ];

  const startTime = Date.now();
  log('info', 'worker', `Spawning worker #${workerId} for ${username}`, {
    username,
    data: { workerId, model, prompt: content.slice(0, 300) },
  });

  let proc;
  try {
    proc = spawn('claude', args, {
      cwd,
      env,
      stdio: ['ignore', 'pipe', 'pipe'],
    });
  } catch (err) {
    log('error', 'worker', `Failed to spawn worker #${workerId}: ${err.message}`, { username });
    onError(`Failed to start worker: ${err.message}`);
    return workerId;
  }

  const workerInfo = {
    id: workerId,
    pid: proc.pid,
    username,
    taskPreview: content.slice(0, 120),
    startTime,
    process: proc,
    timeout: null,
    currentActivity: 'Starting...',
    toolCalls: 0,
    turns: 0,
  };
  activeWorkers.set(workerId, workerInfo);

  // Safety timeout
  workerInfo.timeout = setTimeout(() => {
    if (activeWorkers.has(workerId)) {
      log('warn', 'worker', `Worker #${workerId} timed out (30 min) for ${username}`, { username });
      onError('[Worker timed out after 30 minutes.]');
      cleanup(workerId);
      proc.kill('SIGTERM');
    }
  }, WORKER_TIMEOUT);

  // Parse streaming JSON from stdout
  let buffer = '';
  let responseText = '';
  let toolCalls = [];
  let turnCount = 0;

  proc.stdout.on('data', (chunk) => {
    buffer += chunk.toString();
    const lines = buffer.split('\n');
    buffer = lines.pop(); // keep incomplete line in buffer

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;

      let ev;
      try { ev = JSON.parse(trimmed); } catch { continue; }

      // Assistant text + tool_use chunks
      if (ev.type === 'assistant' && ev.message?.content) {
        turnCount++;
        workerInfo.turns = turnCount;
        workerInfo.currentActivity = 'Thinking...';
        for (const block of ev.message.content) {
          if (block.type === 'text' && block.text) {
            responseText += block.text;
            workerInfo.currentActivity = 'Writing response...';
            onChunk(block.text);
          }
          if (block.type === 'tool_use') {
            const label = toolLabel(block.name, block.input);
            toolCalls.push({ tool: block.name, label, ts: Date.now() });
            workerInfo.toolCalls = toolCalls.length;
            workerInfo.currentActivity = label;
            onToolUse(block.name, label);
            log('info', 'worker', `Worker #${workerId} tool: ${label}`, {
              username,
              data: { tool: block.name, input_preview: JSON.stringify(block.input).slice(0, 200) },
            });
          }
        }
      }

      // Result — worker complete
      if (ev.type === 'result') {
        const finalText = ev.result || responseText || '(empty response)';
        const duration = Date.now() - startTime;
        const cost = ev.total_cost_usd || ev.cost_usd || 0;

        log('info', 'worker', `Worker #${workerId} complete for ${username}`, {
          username,
          data: {
            workerId,
            duration_ms: duration,
            duration_human: `${Math.round(duration / 1000)}s`,
            turns: turnCount,
            tool_calls: toolCalls.length,
            response_length: finalText.length,
            cost_usd: cost,
            model: ev.model || null,
          },
        });

        onResult({
          text: finalText,
          cost,
          sessionId: ev.session_id || null,
          model: ev.model || null,
          turns: turnCount,
          toolCalls: toolCalls.length,
          duration,
        });

        cleanup(workerId);
      }
    }
  });

  proc.stderr.on('data', (chunk) => {
    const stderr = chunk.toString().trim();
    if (stderr) {
      log('warn', 'worker', `Worker #${workerId} stderr: ${stderr.slice(0, 300)}`, { username });
    }
  });

  proc.on('close', (code) => {
    if (!activeWorkers.has(workerId)) return; // already cleaned up by result handler

    const duration = Date.now() - startTime;
    log(code === 0 ? 'info' : 'error', 'worker', `Worker #${workerId} exited (code ${code})`, {
      username,
      data: { exit_code: code, duration_ms: duration },
    });

    if (!responseText && code !== 0) {
      onError('[Worker exited unexpectedly. Please try again.]');
    } else if (responseText && code !== 0) {
      // Partial response — deliver what we have
      onResult({
        text: responseText,
        cost: 0,
        sessionId: null,
        model: null,
        turns: turnCount,
        toolCalls: toolCalls.length,
        duration,
        partial: true,
      });
    }

    cleanup(workerId);
  });

  proc.on('error', (err) => {
    log('error', 'worker', `Worker #${workerId} process error: ${err.message}`, { username });
    onError(`Worker process error: ${err.message}`);
    cleanup(workerId);
  });

  return workerId;
}

function cleanup(workerId) {
  const worker = activeWorkers.get(workerId);
  if (worker) {
    if (worker.timeout) clearTimeout(worker.timeout);
    activeWorkers.delete(workerId);
  }
}

/** Get all active workers as a Map */
export function getActiveWorkers() {
  return activeWorkers;
}

/** Force-kill a specific worker */
export function killWorker(workerId) {
  const worker = activeWorkers.get(workerId);
  if (worker) {
    worker.process.kill('SIGTERM');
    cleanup(workerId);
  }
}

/** Kill all workers (for graceful shutdown) */
export function killAll() {
  for (const [id, worker] of activeWorkers) {
    worker.process.kill('SIGTERM');
    cleanup(id);
  }
}
