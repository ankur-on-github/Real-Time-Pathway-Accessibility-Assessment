@echo off
cd /d "%~dp0"
".venv\Scripts\python.exe" calibrate.py
if errorlevel 1 pause
