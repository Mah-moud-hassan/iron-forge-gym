@echo off
title IRON FORGE - Gym Website (Next.js)
cd /d "%~dp0"
if not exist "package.json" if exist "iron-forge-next\package.json" cd /d "iron-forge-next"
if not exist "package.json" (
    echo [IRON FORGE] Could not find package.json next to this launcher.
    echo Extract the zip first, then double-click START_GYM.bat inside the extracted folder.
    pause
    exit /b 1
)
where npm >nul 2>nul
if errorlevel 1 (
    echo [IRON FORGE] Node.js / npm was not found on this PC.
    echo Install Node.js from https://nodejs.org then try again.
    pause
    exit /b 1
)
if not exist "node_modules" (
    echo Installing packages for the first time, this can take a minute...
    call npm install
    if errorlevel 1 (
        echo.
        echo [IRON FORGE] npm install failed. Read the error above.
        pause
        exit /b 1
    )
)
echo.
echo Starting IRON FORGE at http://127.0.0.1:5003
echo Keep this window open. Press Ctrl+C to stop the server.
start "" /min cmd /c "timeout /t 4 /nobreak >nul & start http://127.0.0.1:5003"
call npm run dev
echo.
echo [IRON FORGE] Server stopped.
pause
