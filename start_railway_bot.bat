@echo off
echo Starting FREE AI Betting Assistant Bot for Railway deployment...

REM Activate virtual environment
call venv\Scripts\activate

REM Set Railway environment variables (for local testing)
set PORT=8080
set RAILWAY_ENVIRONMENT=development

REM Start the bot
python main.py

pause
