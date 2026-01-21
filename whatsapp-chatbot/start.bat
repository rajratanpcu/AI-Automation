@echo off
REM Start WhatsApp Chatbot with Docker Compose

echo Starting WhatsApp Chatbot...
echo.

REM Check if .env exists
if not exist ".env" (
    echo ERROR: .env file not found!
    echo Please copy .env.example to .env and configure your credentials:
    echo   - TWILIO_ACCOUNT_SID
    echo   - TWILIO_AUTH_TOKEN
    echo   - OPENAI_API_KEY
    echo.
    pause
    exit /b 1
)

REM Start Docker Compose
docker-compose up -d

if errorlevel 1 (
    echo ERROR: Failed to start Docker Compose
    echo Make sure Docker is installed and running
    pause
    exit /b 1
)

echo.
echo WhatsApp Chatbot started successfully!
echo.
echo Access at: http://localhost:5000
echo.
echo Useful commands:
echo   - View logs: docker-compose logs -f chatbot
echo   - Stop: docker-compose down
echo   - Health check: curl http://localhost:5000/health
echo.
pause
