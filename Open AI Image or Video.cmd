@echo off
cd /d "%~dp0"
".venv\Scripts\python.exe" main.py segment --pick
if errorlevel 1 pause
