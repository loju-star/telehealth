@echo off
echo Starting FREE AI Betting Assistant Bot with Hugging Face Integration...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if requirements are installed
echo Checking dependencies...
pip show transformers >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Error: Failed to install dependencies
        pause
        exit /b 1
    )
)

REM Check environment variables
if "%TELEGRAM_BOT_TOKEN%"=="" (
    echo Warning: TELEGRAM_BOT_TOKEN environment variable not set
    echo Please set it before running the bot
    echo.
)

echo Starting bot...
echo Press Ctrl+C to stop
echo.

python main.py

pause 