@echo off
REM FULLY LOCAL AI CHATBOT STARTUP SCRIPT
REM No APIs, No Keys, Everything Local

setlocal enabledelayedexpansion

echo.
echo ========================================
echo FULLY LOCAL AI CHATBOT STARTUP
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/update requirements
echo Installing dependencies...
pip install -q -r requirements.txt

REM Check Ollama
echo.
echo Checking Ollama...
curl -s http://localhost:11434/api/tags >nul
if errorlevel 1 (
    echo.
    echo !! OLLAMA NOT RUNNING !!
    echo.
    echo Please start Ollama:
    echo   1. Download from https://ollama.ai
    echo   2. Run 'ollama serve'
    echo   3. In another terminal, run this script
    echo.
    pause
    exit /b 1
)

echo ✓ Ollama is running

REM Check if model exists
echo Checking models...
curl -s http://localhost:11434/api/tags | findstr /i "mistral" >nul
if errorlevel 1 (
    echo.
    echo No Mistral model found. Pulling...
    ollama pull mistral
)

echo.
echo ========================================
echo READY TO CHAT!
echo ========================================
echo.
echo Commands:
echo   pdf ^<path^>    - Upload PDF for RAG
echo   image ^<path^>  - Extract text from image
echo   audio ^<path^>  - Transcribe audio
echo   status         - Show system info
echo   clear          - Clear conversation
echo   quit           - Exit
echo.

REM Run the chatbot
python app.py

pause
