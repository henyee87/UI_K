#!/usr/bin/env node
// ── UI-K Channel Server ─────────────────────────────────────────
// MCP channel that bridges the web chat UI to Claude Code.
// Claude Code spawns this as a subprocess; it runs Express+WS on :8080.
//
// The main Claude agent acts as a SMART ROUTER:
//   - Receives user messages via MCP notifications
//   - Classifies quickly (<5 seconds)
//   - Simple messages → reply directly
//   - Complex tasks → dispatch_worker → concurrent subprocess
//   - Calls turn_complete immediately to free the router for the next message

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  ListToolsRequestSchema,
  CallToolRequestSchema,
} from '@modelcontextprotocol/sdk/types.js';
import { startWebServer } from './web.mjs';

// ── Shared state (passed to web server) ─────────────────────────
const state = {
  messageQueue: [],
  currentTurn: null,
  chatHistory: [],
  clients: new Map(),
  pendingMessages: new Map(),  // username -> { content, files }
  sessionStartTime: Date.now(),
  sessionStats: { messages: 0, turns: 0, toolCalls: 0 },
  broadcast: null,             // set by web server
  broadcastQueueStatus: null,  // set by web server
  broadcastWorkerStatus: null, // set by web server
  log: null,                   // set by web server
  spawnWorker: null,           // set by web server
  turnTimeout: null,           // safety timeout handle
};

// ── MCP Server ──────────────────────────────────────────────────
const CHANNEL_INSTRUCTIONS = `You are a **smart router** for the UI-K multi-user chat application. Your ONLY job is to classify incoming messages and dispatch them — you must NEVER do heavy work yourself.

Messages from the web UI arrive as <channel source="ui-k-channel" username="..." message_id="...">. The username attribute identifies who sent it.

## Your workflow for EVERY message (MUST complete in under 5 seconds):

1. Read the message and classify it.
2. **If simple** (greeting, thanks, "hello", "hi", short clarification, or a question you can answer instantly in 1-2 sentences):
   - Call \`reply\` with your short answer, setting \`for_user\` to the username.
   - Call \`turn_complete\` with the username.
3. **If complex** (any task requiring tool use, file processing, research, document generation, multi-step work, Excel/Word/PDF operations, web browsing, or anything that takes more than a few seconds):
   - Call \`dispatch_worker\` with \`for_user\` set to the username.
   - Immediately call \`turn_complete\` with the username.
   - Do NOT call \`reply\` — the worker will handle the response.

## Critical rules
- NEVER read files, run bash commands, or use any tools other than \`reply\`, \`dispatch_worker\`, and \`turn_complete\`.
- NEVER do research, generate documents, or process data yourself.
- ALWAYS call \`turn_complete\` — other users are blocked until you do.
- Be FAST. Your entire turn should take <5 seconds. Classify and dispatch.
- When in doubt, dispatch a worker. It's better to dispatch than to delay the queue.

## File attachments
If the channel tag has \`has_files="true"\`, the message involves files. Always dispatch a worker for file-related messages.`;

const mcp = new Server(
  { name: 'ui-k-channel', version: '1.0.0' },
  {
    capabilities: {
      experimental: { 'claude/channel': {} },
      tools: {},
    },
    instructions: CHANNEL_INSTRUCTIONS,
  },
);

// ── Tool definitions ────────────────────────────────────────────
mcp.setRequestHandler(ListToolsRequestSchema, async () => ({
  tools: [
    {
      name: 'reply',
      description: 'Send a short reply directly to a user in the web chat UI. Only for simple messages (greetings, short answers). Supports markdown.',
      inputSchema: {
        type: 'object',
        properties: {
          content: { type: 'string', description: 'Markdown message content to display in chat' },
          for_user: { type: 'string', description: 'Username this reply is for (from the channel tag)' },
          is_progress: { type: 'boolean', description: 'True if this is a progress update, not the final answer.' },
        },
        required: ['content'],
      },
    },
    {
      name: 'dispatch_worker',
      description: 'Spawn a worker subprocess to handle a complex user task (file processing, research, document generation, multi-step work). The worker runs concurrently and streams responses back to the user. Use this for anything beyond simple greetings or instant answers.',
      inputSchema: {
        type: 'object',
        properties: {
          for_user: { type: 'string', description: 'Username whose task to dispatch (from the channel tag)' },
          task_summary: { type: 'string', description: 'Brief 1-line categorization of the task (for logging, e.g. "Excel report generation", "research SST rates")' },
        },
        required: ['for_user'],
      },
    },
    {
      name: 'turn_complete',
      description: 'Signal that you have finished routing the current user message. MUST be called after reply or dispatch_worker. Frees the router for the next message.',
      inputSchema: {
        type: 'object',
        properties: {
          for_user: { type: 'string', description: 'Username whose turn is complete' },
        },
        required: ['for_user'],
      },
    },
  ],
}));

mcp.setRequestHandler(CallToolRequestSchema, async (req) => {
  const { name, arguments: args } = req.params;

  if (name === 'reply') {
    const { content, for_user, is_progress } = args;
    state.sessionStats.messages++;

    // Broadcast to web clients
    if (state.broadcast) {
      if (is_progress) {
        state.broadcast({ type: 'claudeProgress', content, for_user });
      } else {
        state.broadcast({ type: 'claudeReply', content, for_user });
      }
    }

    // Add to chat history
    state.chatHistory.push({ type: 'claude', content, timestamp: Date.now() });
    const MAX_HISTORY = 100;
    if (state.chatHistory.length > MAX_HISTORY) state.chatHistory.shift();

    // Persist router reply to DB (skip progress updates)
    if (!is_progress && state.saveConversation) {
      state.saveConversation({ role: 'assistant', content, for_user, worker_id: null });
    }

    if (state.log) {
      state.log('info', 'claude', `Router reply${is_progress ? ' (progress)' : ''}: ${content.slice(0, 200)}`, {
        username: for_user,
        data: { is_progress: !!is_progress, length: content.length },
      });
    }

    return { content: [{ type: 'text', text: 'Reply sent to chat UI' }] };
  }

  if (name === 'dispatch_worker') {
    const { for_user, task_summary } = args;

    // Retrieve the pending message for this user
    const pending = state.pendingMessages.get(for_user);
    if (!pending) {
      if (state.log) state.log('warn', 'worker', `No pending message found for ${for_user}`, { username: for_user });
      return { content: [{ type: 'text', text: `No pending message found for ${for_user}` }] };
    }

    if (state.log) {
      state.log('info', 'worker', `Router dispatching worker for ${for_user}: ${task_summary || 'no summary'}`, {
        username: for_user,
        data: { task_summary, content_preview: pending.content.slice(0, 200) },
      });
    }

    // Spawn worker via web server
    if (state.spawnWorker) {
      state.spawnWorker(for_user, pending.content, pending.files);
    }

    // Clean up pending message
    state.pendingMessages.delete(for_user);

    return { content: [{ type: 'text', text: `Worker dispatched for ${for_user}` }] };
  }

  if (name === 'turn_complete') {
    const { for_user } = args;

    // Clear safety timeout
    if (state.turnTimeout) {
      clearTimeout(state.turnTimeout);
      state.turnTimeout = null;
    }

    state.sessionStats.turns++;
    state.currentTurn = null;

    if (state.log) {
      state.log('info', 'queue', `Router turn complete for ${for_user}`, { username: for_user });
    }

    if (state.broadcastQueueStatus) state.broadcastQueueStatus();

    // Process next message in queue immediately (router is fast)
    setTimeout(() => processQueue(), 50);

    return { content: [{ type: 'text', text: `Turn complete for ${for_user}` }] };
  }

  throw new Error(`Unknown tool: ${name}`);
});

// ── Queue processing via MCP notifications ──────────────────────
let nextMsgId = 1;
const ROUTER_TIMEOUT = 60 * 1000; // 60 second timeout for router (should be <5s normally)

function sendNotification(next, msgId, meta) {
  if (!state.currentTurn || state.currentTurn !== next) return;

  mcp.notification({
    method: 'notifications/claude/channel',
    params: { content: `[${next.username}]: ${next.content}`, meta },
  }).catch((err) => {
    if (state.log) state.log('error', 'claude', `Notification error: ${err.message}`);
  });
}

function processQueue() {
  if (state.currentTurn) return;
  if (state.messageQueue.length === 0) return;

  const next = state.messageQueue.shift();
  state.currentTurn = next;

  // Store in pendingMessages so dispatch_worker can retrieve the full content
  state.pendingMessages.set(next.username, {
    content: next.content,
    files: next.files || [],
  });

  if (state.log) {
    state.log('info', 'queue', `Router processing: ${next.username}`, {
      username: next.username,
      data: { remaining: state.messageQueue.length },
    });
  }

  if (state.broadcastQueueStatus) state.broadcastQueueStatus();

  // Push notification to router (single send)
  const msgId = String(nextMsgId++);
  const meta = { username: next.username, message_id: msgId };
  if (next.files && next.files.length > 0) meta.has_files = 'true';

  sendNotification(next, msgId, meta);

  // Safety timeout for the ROUTER (not the worker) — if router hangs, skip after 60s
  state.turnTimeout = setTimeout(() => {
    if (state.currentTurn && state.currentTurn.username === next.username) {
      if (state.log) state.log('warn', 'queue', `Router timeout for ${next.username} (60s)`, { username: next.username });

      // Try to dispatch as worker anyway (assume it's complex)
      const pending = state.pendingMessages.get(next.username);
      if (pending && state.spawnWorker) {
        state.spawnWorker(next.username, pending.content, pending.files);
        state.pendingMessages.delete(next.username);
        if (state.log) state.log('info', 'worker', `Auto-dispatched worker after router timeout for ${next.username}`, { username: next.username });
      } else if (state.broadcast) {
        state.broadcast({ type: 'claudeReply', content: '[Router timed out. Please try again.]', for_user: next.username });
      }

      state.currentTurn = null;
      if (state.broadcastQueueStatus) state.broadcastQueueStatus();
      processQueue();
    }
  }, ROUTER_TIMEOUT);
}

// Expose processQueue to web server
state.processQueue = processQueue;

// ── Start web server, then connect MCP ──────────────────────────
startWebServer(state);

const transport = new StdioServerTransport();
await mcp.connect(transport);
