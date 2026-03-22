@echo off
title UI-K Admin Assistant - adminstaff.aitomate.it.com
echo ============================================================
echo.
echo   UI-K ADMIN ASSISTANT (Channels Mode)
echo.
echo   /              Chatroom (AI Agent)
echo   /dashboard     Dashboard
echo.
echo ============================================================
echo.

cd /d "%~dp0"

set UI_K_PASSWORD=changeme
set PORT=8081

:: ---- 1. Start Cloudflare Tunnel (background) ----
echo [1/2] Starting Cloudflare Tunnel...
start "Cloudflare Tunnel" cmd /c "cloudflared tunnel run"

:: ---- 2. Start Claude Code with Channel (foreground) ----
echo [2/2] Starting Claude Code with UI-K channel (port 8081)...
echo.

:: Wait then open browser
timeout /t 3 >nul
start http://localhost:8081

echo ============================================================
echo.
echo   LOCAL:
echo     http://localhost:8081              Chatroom
echo     http://localhost:8081/dashboard    Dashboard
echo.
echo   PUBLIC:
echo     https://adminstaff.aitomate.it.com
echo.
echo ============================================================
echo.

claude --dangerously-load-development-channels server:ui-k-channel --model opus --dangerously-skip-permissions
