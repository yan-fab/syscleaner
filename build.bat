@echo off
title SysCleaner — Build .exe
cd /d "%~dp0"
echo.
echo ========================================
echo   Compilando SysCleaner para .exe ...
echo ========================================
echo.
pyinstaller --onefile --name SysCleaner --console --clean app.py
echo.
echo ========================================
echo   Build concluido!
echo   Executavel em: dist\SysCleaner.exe
echo ========================================
pause
