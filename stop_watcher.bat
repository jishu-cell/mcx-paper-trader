@echo off
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { $_.Name -like 'python*' -and ($_.CommandLine -like '*mcx-paper-trader*live_watcher.py*' -or $_.CommandLine -like '*mcx-paper-trader*live_server.py*') } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"
echo MCX Live Watcher and Web Server stopped.
