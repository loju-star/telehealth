@echo off
echo ========================================
echo    FREE AI Betting Assistant Bot
echo ========================================
echo.
echo Starting FREE version with all features unlocked...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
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
    echo Example:
    echo set TELEGRAM_BOT_TOKEN=your_bot_token_here
    echo.
)

echo ========================================
echo    FREE BOT FEATURES
echo ========================================
echo ✅ No payment required
echo ✅ All features unlocked
echo ✅ No account linking needed
echo ✅ Full AI predictions
echo ✅ Daily notifications
echo ✅ All commands available
echo.

echo Starting FREE bot...
echo Press Ctrl+C to stop
echo.

python main.py

pause 