@echo off
cd /d C:\2026.4.20test\pythonproject4\pythonProject
call .venv\Scripts\activate.bat
start /b .venv\Scripts\pythonw.exe app.py
exit