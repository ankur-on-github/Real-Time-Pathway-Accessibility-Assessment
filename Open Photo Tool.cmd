@echo off
cd /d "%~dp0"
".venv\Scripts\python.exe" photo_gaps.py
if errorlevel 1 pause
