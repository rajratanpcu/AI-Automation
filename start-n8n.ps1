# N8N Docker Run Script for PowerShell

Write-Host "Starting N8N..." -ForegroundColor Green
Write-Host ""
Write-Host "Command: docker run -it --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n" -ForegroundColor Cyan
Write-Host ""
Write-Host "N8N will be available at: http://localhost:5678" -ForegroundColor Yellow
Write-Host ""

# Run the docker container
docker run -it --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n
