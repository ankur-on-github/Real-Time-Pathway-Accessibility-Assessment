@echo off
cd /d "%~dp0"
".venv\Scripts\python.exe" main.py simulate
if errorlevel 1 goto done
".venv\Scripts\python.exe" main.py verify --simulate
:done
pause
