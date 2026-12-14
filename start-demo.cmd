@echo off
setlocal
cd /d "%~dp0"
echo Starting the Luminous Ideal School demo on http://127.0.0.1:8010/
echo The two temporary passwords will appear below. Leave this window open.
if not exist ".venv\Scripts\python.exe" (
    python -m venv .venv
    if errorlevel 1 goto failed
)
".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -q -r requirements.txt
if errorlevel 1 goto failed
".venv\Scripts\python.exe" demo.py --temporary --port 8010
if errorlevel 1 goto failed
exit /b 0
:failed
echo Check Python 3.13, PostgreSQL 16 command line tools and whether port 8010 is free.
pause
exit /b 1
