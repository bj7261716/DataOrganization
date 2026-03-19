@echo off
title Stop Data Organizer

echo Stopping services...

taskkill /F /IM node.exe >nul 2>&1
taskkill /F /IM python.exe >nul 2>&1

echo.
echo System stopped.
timeout /t 2 /nobreak >nul
