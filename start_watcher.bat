@echo off
cd /d "C:\Users\91771\.gemini\antigravity\scratch\mcx-paper-trader"
start "MCX Live Watcher" /min pythonw.exe live_watcher.py
start "MCX Live Web Server" /min pythonw.exe live_server.py
timeout /t 2 >nul
start http://127.0.0.1:8766
echo MCX Live Watcher + Web App (http://127.0.0.1:8766) started.
