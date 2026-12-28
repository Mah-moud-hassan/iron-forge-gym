@echo off
title IRON FORGE - Gym Website
cd /d "%~dp0"
if not exist "app.py" if exist "iron-forge-gym\app.py" cd /d "iron-forge-gym"
if not exist "app.py" (
    echo [IRON FORGE] Could not find app.py next to this launcher.
    pause
    exit /b 1
)
set "PY=python"
where python >nul 2>nul
if errorlevel 1 set "PY=py"
echo Installing requirements...
%PY% -m pip install -r requirements.txt
echo.
echo Starting IRON FORGE at http://127.0.0.1:5003
start "" http://127.0.0.1:5003
%PY% app.py
pause
