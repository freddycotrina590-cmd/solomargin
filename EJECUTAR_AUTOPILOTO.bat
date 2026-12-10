@echo off
cd /d "%~dp0"
echo Ejecutando los 7 agentes en modo Autopilot (Build + QA + Git Push + IndexNow)...
.\.venv\Scripts\python.exe orchestrator.py --mode autopilot
pause
