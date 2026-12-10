@echo off
cd /d "%~dp0"
echo Iniciando servidor SoloMargin...
start "" http://127.0.0.1:8787/dashboard/
.\.venv\Scripts\python.exe dashboard_server.py
pause
