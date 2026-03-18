#!/bin/bash

echo "========================================"
echo "VS Code Setup for Resume Classification"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed or not in PATH"
    echo "Please install Python 3.10 or higher from https://www.python.org/"
    exit 1
fi

echo "[OK] Python is installed"
python3 --version
echo ""

# Check if VS Code is installed
if ! command -v code &> /dev/null; then
    echo "[WARNING] VS Code command line tools not found"
    echo "Please install VS Code from https://code.visualstudio.com/"
    echo "After installation, add VS Code to PATH and restart this script"
    exit 1
fi

echo "[OK] VS Code is installed"
code --version
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "[INFO] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to create virtual environment"
        exit 1
    fi
    echo "[OK] Virtual environment created"
else
    echo "[OK] Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "[INFO] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to activate virtual environment"
    exit 1
fi
echo "[OK] Virtual environment activated"
echo ""

# Upgrade pip
echo "[INFO] Upgrading pip..."
pip install --upgrade pip
echo "[OK] Pip upgraded"
echo ""

# Install requirements
echo "[INFO] Installing requirements..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install requirements"
    exit 1
fi
echo "[OK] Requirements installed"
echo ""

# Initialize database
echo "[INFO] Initializing database..."
python3 init_db.py
if [ $? -ne 0 ]; then
    echo "[WARNING] Database initialization failed or database already exists"
fi
echo "[OK] Database initialized"
echo ""

# Open VS Code
echo "[INFO] Opening VS Code..."
code .
if [ $? -ne 0 ]; then
    echo "[WARNING] Failed to open VS Code"
    echo "Please open VS Code manually and open this folder"
fi
echo ""

echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. VS Code should open automatically"
echo "2. Install recommended extensions when prompted"
echo "3. Press F5 to run the Flask app"
echo "4. Open http://localhost:5000 in your browser"
echo ""
echo "Default admin credentials:"
echo "Username: admin"
echo "Password: admin123"
echo ""


















