@echo off
title Data Organizer
cd /d "%~dp0"

echo Starting Backend...
start /min "Backend" python main.py web

timeout /t 3 /nobreak >nul

echo Starting Frontend...
cd src\web\frontend
start /min "Frontend" cmd /c "npm run dev"
cd ..\..\..

timeout /t 5 /nobreak >nul

echo Opening browser...
start http://localhost:5173

echo.
echo System started!
echo Frontend: http://localhost:5173
echo Backend:  http://localhost:5000
echo.
echo Press Ctrl+C to stop or close this window
pause
