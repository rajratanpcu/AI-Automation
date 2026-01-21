@echo off
REM N8N Docker Run Script for Windows

echo Starting N8N...
echo.
echo Command: docker run -it --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n
echo.
echo N8N will be available at: http://localhost:5678
echo.
pause

docker run -it --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n

pause
