@echo off
cd /d "%~dp0"
".venv\Scripts\python.exe" validate_scale.py
if errorlevel 1 pause
