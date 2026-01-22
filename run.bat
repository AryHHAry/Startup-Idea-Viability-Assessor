# run.bat - Windows quick start script

@echo off
echo ========================================
echo Startup Idea Viability Assessor
echo Version 1.0.0
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

echo Python installed
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/update dependencies
echo Installing dependencies...
python -m pip install --upgrade pip >nul 2>&1
pip install -r requirements.txt >nul 2>&1
echo Dependencies installed
echo.

REM Run the application
echo ========================================
echo Starting application...
echo ========================================
echo.
echo Access the app at: http://localhost:8501
echo Support: aryhharyanto@proton.me
echo.
echo Press Ctrl+C to stop the application
echo.

streamlit run app.py