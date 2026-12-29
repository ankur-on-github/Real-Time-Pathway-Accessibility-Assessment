@echo off
cd /d "%~dp0"
".venv\Scripts\python.exe" map_ground.py
if errorlevel 1 pause
