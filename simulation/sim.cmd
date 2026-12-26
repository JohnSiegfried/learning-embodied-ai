@echo off
setlocal
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "PY=D:\robotarm\lerobot\python.exe"
if not exist "%PY%" set "PY=python"
if "%~1"=="test" (
  "%PY%" check.py "%~2"
) else if "%~1"=="course" (
  "%PY%" course.py %2 %3 %4 %5 %6
) else (
  "%PY%" lab.py %*
)
exit /b %errorlevel%
