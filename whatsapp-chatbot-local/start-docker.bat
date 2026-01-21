@echo off
REM FULLY LOCAL AI CHATBOT - DOCKER VERSION
REM Everything runs in containers, no local dependencies needed

echo.
echo ========================================
echo FULLY LOCAL AI CHATBOT (Docker)
echo ========================================
echo.
echo This will:
echo   1. Pull Docker images (if needed)
echo   2. Start Ollama server
echo   3. Pull Mistral LLM model
echo   4. Start chatbot
echo.

REM Check Docker
docker --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Docker not found!
    echo Please install Docker Desktop: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

echo ✓ Docker found
echo.

REM Build and start
echo Building images...
docker-compose build

echo.
echo Starting services...
docker-compose up

pause
