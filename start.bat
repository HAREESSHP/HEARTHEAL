@echo off
echo ========================================
echo   HeartHeal - Starting Application
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate
echo.

REM Check if .env exists
if not exist ".env" (
    echo Creating .env file from template...
    copy .env.example .env
    echo.
    echo IMPORTANT: Please edit .env file with your MongoDB URI and JWT secret!
    echo Press any key to continue after editing .env...
    pause
)

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt
echo.

REM Start the application
echo Starting HeartHeal...
echo.
echo Application will be available at: http://localhost:5000
echo Admin credentials: admin@heartheal.com / admin123
echo.
echo Press Ctrl+C to stop the server
echo.
python app.py
