@echo off
REM Quick Launch Script for HR Policy Chatbot
REM Windows users can double-click this file to start the chatbot

echo ============================================================
echo   NovaTech Industries - HR Policy Chatbot
echo ============================================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Please run: python -m venv venv
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if .env has API key
findstr /C:"your_groq_api_key_here" .env >nul
if %errorlevel%==0 (
    echo.
    echo WARNING: Please add your Groq API key to .env file!
    echo Get your key from: https://console.groq.com
    echo.
    echo Press any key to continue anyway or Ctrl+C to exit...
    pause >nul
)

REM Check if PDF exists
if not exist "data\hr_policy.pdf" (
    echo.
    echo WARNING: hr_policy.pdf not found in data folder!
    echo Please add your HR policy PDF.
    echo.
    echo Press any key to continue anyway or Ctrl+C to exit...
    pause >nul
)

REM Start Streamlit
echo.
echo Starting chatbot...
echo The browser will open automatically.
echo.
echo Access URL: http://localhost:8501
echo.
echo Press Ctrl+C to stop the server.
echo ============================================================
echo.

streamlit run frontend\streamlit_app.py

pause
