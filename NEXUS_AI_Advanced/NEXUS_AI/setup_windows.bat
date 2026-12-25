@echo off
cd /d "%~dp0"
py -3 -m venv .venv
if errorlevel 1 goto fail
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto fail
echo Setup complete. Install Ollama separately, then run ollama pull qwen2.5:3b.
pause
exit /b 0
:fail
echo Setup failed. Install Python 3.11 or 3.12 and try again.
pause
exit /b 1
