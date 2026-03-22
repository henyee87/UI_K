@echo off
echo ============================================
echo   UI-K Audit Assistant (Channels Mode)
echo ============================================
echo.
echo Web UI will be available at http://localhost:8080
echo Press Ctrl+C to stop.
echo.

set UI_K_PASSWORD=changeme

claude --dangerously-load-development-channels server:ui-k-channel --model opus --dangerously-skip-permissions
