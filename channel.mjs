#!/usr/bin/env node
// ── UI-K Channel Server ─────────────────────────────────────────
// MCP channel that bridges the web chat UI to Claude Code.
// Claude Code spawns this as a subprocess; it runs Express+WS on :8080.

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
  sessionStartTime: Date.now(),
  sessionStats: { messages: 0, turns: 0, toolCalls: 0 },
  broadcast: null,           // set by web server
  broadcastQueueStatus: null, // set by web server
  log: null,                 // set by web server
  pushNotification: null,    // set below after MCP init
  turnTimeout: null,         // safety timeout handle
};

// ── MCP Server ──────────────────────────────────────────────────
const CHANNEL_INSTRUCTIONS = `The sender reads a web chat UI (UI-K), not this terminal. Anything you want them to see MUST go through the reply tool — your transcript output never reaches their browser.

Messages from the web UI arrive as <channel source="ui-k-channel" username="..." message_id="...">. The username attribute identifies who sent it.

## How to respond
- Call the \`reply\` tool with your response content. The content supports markdown.
- Set \`for_user\` to the username from the channel tag.
- For long operations (audit generation, multi-step tasks), send progress updates by calling \`reply\` with \`is_progress: true\` at each major step (e.g., "STEP 2/10: Generating master_data.json").
- When you are completely done processing a message, call \`turn_complete\` with the username. This is MANDATORY — the multi-user queue will not advance until you call it.

## File attachments
If the channel tag has \`has_files="true"\`, the message content includes file paths in [Attached files ...] blocks. Read those files using the Read tool.

## Important
- ALWAYS call turn_complete when done, even for short responses.
- Never skip turn_complete — other users are waiting in the queue.
- If you encounter an error, still call reply with the error message, then turn_complete.`;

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
      description: 'Send a reply to a user in the web chat UI. Supports markdown.',
      inputSchema: {
        type: 'object',
        properties: {
          content: { type: 'string', description: 'Markdown message content to display in chat' },
          for_user: { type: 'string', description: 'Username this reply is for (from the channel tag)' },
          is_progress: { type: 'boolean', description: 'True if this is a progress update, not the final answer. Progress messages show as lighter bubbles.' },
        },
        required: ['content'],
      },
    },
    {
      name: 'turn_complete',
      description: 'Signal that you have finished processing the current user message. MUST be called after sending the final reply. Releases the queue for the next user.',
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

    if (state.log) {
      state.log('info', 'claude', `Reply sent${is_progress ? ' (progress)' : ''}: ${content.slice(0, 200)}`, {
        username: for_user,
        data: { is_progress: !!is_progress, length: content.length },
      });
    }

    return { content: [{ type: 'text', text: 'Reply sent to chat UI' }] };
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
      state.log('info', 'queue', `Turn complete for ${for_user}`, { username: for_user });
    }

    if (state.broadcastQueueStatus) state.broadcastQueueStatus();

    // Process next message in queue
    setTimeout(() => processQueue(), 100);

    return { content: [{ type: 'text', text: `Turn complete for ${for_user}` }] };
  }

  throw new Error(`Unknown tool: ${name}`);
});

// ── Queue processing via MCP notifications ──────────────────────
let nextMsgId = 1;

function processQueue() {
  if (state.currentTurn) return;
  if (state.messageQueue.length === 0) return;

  const next = state.messageQueue.shift();
  state.currentTurn = next;

  if (state.log) {
    state.log('info', 'queue', 'Processing next in queue', {
      username: next.username,
      data: { remaining: state.messageQueue.length },
    });
  }

  if (state.broadcastQueueStatus) state.broadcastQueueStatus();

  // Push notification to Claude
  const msgId = String(nextMsgId++);
  const meta = { username: next.username, message_id: msgId };
  if (next.files && next.files.length > 0) meta.has_files = 'true';

  mcp.notification({
    method: 'notifications/claude/channel',
    params: { content: `[${next.username}]: ${next.content}`, meta },
  }).catch((err) => {
    if (state.log) state.log('error', 'claude', `Notification error: ${err.message}`);
    // On error, release the turn
    state.currentTurn = null;
    if (state.broadcast) {
      state.broadcast({ type: 'claudeReply', content: `[Error sending to Claude: ${err.message}]` });
    }
    if (state.broadcastQueueStatus) state.broadcastQueueStatus();
    setTimeout(() => processQueue(), 100);
  });

  // Safety timeout: if Claude doesn't call turn_complete within 10 minutes, auto-release
  state.turnTimeout = setTimeout(() => {
    if (state.currentTurn && state.currentTurn.username === next.username) {
      if (state.log) state.log('warn', 'queue', `Turn timeout for ${next.username} (10 min)`, { username: next.username });
      if (state.broadcast) {
        state.broadcast({ type: 'claudeReply', content: '[Turn timed out after 10 minutes. Queue advancing.]', for_user: next.username });
      }
      state.currentTurn = null;
      if (state.broadcastQueueStatus) state.broadcastQueueStatus();
      processQueue();
    }
  }, 10 * 60 * 1000);
}

// Expose processQueue to web server
state.processQueue = processQueue;

// ── Start web server, then connect MCP ──────────────────────────
startWebServer(state);

const transport = new StdioServerTransport();
await mcp.connect(transport);
