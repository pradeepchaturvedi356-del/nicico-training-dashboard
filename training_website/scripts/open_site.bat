@echo off
chcp 65001 >nul
cd /d "%~dp0"
"C:\Users\Administrator\AppData\Local\Programs\Python\Python313\python.exe" "%~dp0serve_site.py"
pause
