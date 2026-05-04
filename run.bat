@echo off
chcp 65001 >nul
echo.
echo  ========================================
echo   Email Spam Detector - localhost:8080
echo  ========================================
echo.

cd /d "%~dp0"

set PY=C:\msys64\ucrt64\bin\python3.exe
set PYTHONUTF8=1
set TESSDATA_PREFIX=C:\msys64\ucrt64\share\tessdata

echo  Сервер эхэлж байна...
echo  Браузерт нээнэ үү: http://localhost:8080
echo  Зогсоохдоо Ctrl+C дарна уу
echo.

timeout /t 1 >nul
start "" "http://localhost:8080"
"%PY%" app.py

pause
