@echo off
title UI-K Admin Assistant - businesssupport.yyccoe.com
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
set PORT=8080

:: ---- 1. Ensure Cloudflare Tunnel service is running ----
echo [1/2] Checking Cloudflare Tunnel service...
sc query Cloudflared | find "RUNNING" >nul 2>&1
if %errorlevel% neq 0 (
    echo       Tunnel not running, starting service...
    net start Cloudflared >nul 2>&1
    timeout /t 3 >nul
    sc query Cloudflared | find "RUNNING" >nul 2>&1
    if %errorlevel% neq 0 (
        echo       WARNING: Could not start Cloudflare Tunnel service.
        echo       Public URL may not work. Check 'services.msc' for Cloudflared.
    ) else (
        echo       Tunnel service started.
    )
) else (
    echo       Tunnel service already running.
)

:: ---- 2. Start Claude Code with Channel (foreground) ----
echo [2/2] Starting Claude Code with UI-K channel (port 8080)...
echo.

:: Wait then open browser
timeout /t 3 >nul
start http://localhost:8080

echo ============================================================
echo.
echo   LOCAL:
echo     http://localhost:8080              Chatroom
echo     http://localhost:8080/dashboard    Dashboard
echo.
echo   PUBLIC:
echo     https://businesssupport.yyccoe.com
echo.
echo ============================================================
echo.

claude --dangerously-load-development-channels server:ui-k-channel --model opus --dangerously-skip-permissions
