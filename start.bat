@echo off
cd /d "%~dp0"
echo Starting Harbor Helpers at http://127.0.0.1:8765
echo Keep this window open. Press Ctrl+C to stop the server.
python server.py %*
if errorlevel 1 pause
