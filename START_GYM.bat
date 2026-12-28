@echo off
title IRON FORGE - Gym Website
cd /d "%~dp0"
if not exist "app.py" if exist "iron-forge-gym\app.py" cd /d "iron-forge-gym"
if not exist "app.py" (
    echo [IRON FORGE] Could not find app.py next to this launcher.
    echo Extract the zip first, then double-click START_GYM.bat inside the extracted folder.
    pause
    exit /b 1
)
set "PY="
python --version >nul 2>nul
if not errorlevel 1 set "PY=python"
if not defined PY (
    py --version >nul 2>nul
    if not errorlevel 1 set "PY=py"
)
if not defined PY (
    echo [IRON FORGE] Python was not found on this PC.
    echo Install Python from python.org and tick "Add python.exe to PATH", then try again.
    pause
    exit /b 1
)
echo Using %PY%
echo Installing requirements...
%PY% -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo [IRON FORGE] Installing requirements failed. Read the error above.
    pause
    exit /b 1
)
echo.
echo Starting IRON FORGE at http://127.0.0.1:5003
echo Keep this window open. Press Ctrl+C to stop the server.
start "" /min cmd /c "timeout /t 2 /nobreak >nul & start http://127.0.0.1:5003"
%PY% app.py
echo.
echo [IRON FORGE] Server stopped.
pause
