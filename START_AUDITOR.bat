@echo off
title Auditor Platform - auditor.aitomate.it.com
echo ============================================================
echo.
echo   AUDITOR PLATFORM
echo.
echo   /              Chatroom (AI Agent)
echo   /dashboard     Audit Engagements
echo   /AWP_*/        Working Papers Viewer
echo.
echo ============================================================
echo.

cd /d "%~dp0"

:: ---- 1. Start UI-K + Auditor (Node.js) on port 8080 ----
echo [1/2] Starting server (port 8080)...
start "Auditor Server" cmd /c "cd /d "%~dp0UI_K" && node server.js"

:: ---- 2. Start Cloudflare Tunnel ----
echo [2/2] Starting Cloudflare Tunnel...
start "Cloudflare Tunnel" cmd /c "cloudflared tunnel run"

:: Wait then open browser
timeout /t 3 >nul
start http://localhost:8080

echo.
echo ============================================================
echo.
echo   Server running!
echo.
echo   LOCAL:
echo     http://localhost:8080              Chatroom
echo     http://localhost:8080/dashboard    Engagements
echo.
echo   PUBLIC:
echo     https://auditor.aitomate.it.com
echo.
echo ============================================================
pause
