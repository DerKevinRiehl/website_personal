@echo off
setlocal
cd /d "%~dp0"
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\run_locally.ps1" %*
if errorlevel 1 (
    echo.
    echo The local preview could not start. See the message above.
    pause
    exit /b 1
)
