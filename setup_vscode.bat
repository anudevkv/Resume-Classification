@echo off
echo ========================================
echo VS Code Setup for Resume Classification
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.10 or higher from https://www.python.org/
    pause
    exit /b 1
)

echo [OK] Python is installed
python --version
echo.

REM Check if VS Code is installed
code --version >nul 2>&1
if errorlevel 1 (
    echo [WARNING] VS Code command line tools not found
    echo Please install VS Code from https://code.visualstudio.com/
    echo After installation, restart this script
    pause
    exit /b 1
)

echo [OK] VS Code is installed
code --version
echo.

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created
) else (
    echo [OK] Virtual environment already exists
)
echo.

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)
echo [OK] Virtual environment activated
echo.

REM Upgrade pip
echo [INFO] Upgrading pip...
python -m pip install --upgrade pip
echo [OK] Pip upgraded
echo.

REM Install requirements
echo [INFO] Installing requirements...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install requirements
    pause
    exit /b 1
)
echo [OK] Requirements installed
echo.

REM Initialize database
echo [INFO] Initializing database...
python init_db.py
if errorlevel 1 (
    echo [WARNING] Database initialization failed or database already exists
)
echo [OK] Database initialized
echo.

REM Open VS Code
echo [INFO] Opening VS Code...
code .
if errorlevel 1 (
    echo [WARNING] Failed to open VS Code
    echo Please open VS Code manually and open this folder
)
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. VS Code should open automatically
echo 2. Install recommended extensions when prompted
echo 3. Press F5 to run the Flask app
echo 4. Open http://localhost:5000 in your browser
echo.
echo Default admin credentials:
echo Username: admin
echo Password: admin123
echo.
pause


















