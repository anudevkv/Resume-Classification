@echo off
echo ========================================
echo  Resume Classification App
echo ========================================
echo.
echo Starting Flask server...
echo.
cd /d "%~dp0"
python app.py
echo.
echo If Flask app doesn't start, check for errors above.
pause




