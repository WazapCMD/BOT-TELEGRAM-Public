@echo off
title WAZAP BOT ULTRA-MAX v4.0 - CYBER ENGINE
chcp 65001 > nul
cls

:: Détection automatique du chemin Python
set "PYTHON_EXE=python"
where python >nul 2>nul
if %errorlevel% neq 0 (
    if exist "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" (
        set "PYTHON_EXE=%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
    ) else (
        set "PYTHON_EXE=py"
    )
)

echo ===================================================
echo     Verification des dependances Python...
echo ===================================================

"%PYTHON_EXE%" -m pip install -r requirements.txt --quiet --disable-pip-version-check

echo.
echo ===================================================
echo     Lancement du moteur WAZAP BOT...
echo ===================================================
echo.
"%PYTHON_EXE%" wazap_bot.py
pause
