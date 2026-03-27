#!/bin/bash
echo "============================================================"
echo ""
echo "  UI-K AUDIT ASSISTANT"
echo ""
echo "  /              Chatroom (AI Agent)"
echo "  /dashboard     Audit Engagements"
echo "  /AWP_*/        Working Papers Viewer"
echo ""
echo "  http://localhost:8080"
echo ""
echo "============================================================"
echo ""

cd "$(dirname "$0")"

export UI_K_PASSWORD=changeme

# Open browser after short delay
(sleep 3 && open http://localhost:8080) &

claude --dangerously-load-development-channels server:ui-k-channel --model opus --dangerously-skip-permissions
