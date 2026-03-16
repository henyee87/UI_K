@echo off
title Audit Working Papers Viewer - ABC SDN. BHD.
echo ============================================================
echo.
echo   ABC SDN. BHD.
echo   Company No: 202512345678 (1178871-D)
echo.
echo   AUDIT WORKING PAPERS
echo   Financial Year End: 31 May 2025
echo   Reporting Framework: MPERS
echo.
echo ============================================================
echo.
echo   DELIVERABLES:
echo   -------------
echo   [A]  Planning & Risk Assessment
echo   [B]  Internal Control
echo   [C]  Assets Testing
echo   [D]  Liabilities & Equity
echo   [E]  Income Statement
echo   [F]  Completion
echo   [G]  Outstanding Items
echo.
echo ============================================================
echo.
echo Starting local server...
echo.

cd /d "%~dp0"

:: Try to open browser after 2 seconds
start "" cmd /c "timeout /t 2 >nul && start http://localhost:8000/audit_viewer.html"

:: Start Python server
echo Server running at: http://localhost:8000/audit_viewer.html
echo.
echo Press Ctrl+C to stop the server when done.
echo ============================================================
echo.

python server.py

:: If Python fails, try python3
if %errorlevel% neq 0 (
    echo.
    echo Python not found. Trying python3...
    python3 server.py
)

:: If still fails, show error
if %errorlevel% neq 0 (
    echo.
    echo ============================================================
    echo ERROR: Python is not installed.
    echo.
    echo Please install Python from:
    echo https://www.python.org/downloads/
    echo ============================================================
    pause
)