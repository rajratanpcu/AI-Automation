# N8N Quick Start (Single Docker Container)

This is the simplest way to run n8n locally without Docker Compose.

## Prerequisites

- Docker installed on your system
- Port 5678 available

## Start N8N - Choose One Method

### Method 1: Run .bat file (Easiest for Windows)
```batch
Double-click: start-n8n.bat
```

### Method 2: Run PowerShell script
```powershell
powershell -ExecutionPolicy Bypass -File start-n8n.ps1
```

### Method 3: Run Command Directly
```bash
docker run -it --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n
```

## Access N8N

Once started, open your browser:
```
http://localhost:5678
```

## Stop N8N

Press `Ctrl + C` in the terminal where n8n is running.

## Remove Container

If you need to completely remove the container:
```bash
docker rm n8n
```

## Restart N8N

After stopping, you can restart it with:
```bash
docker start n8n
```

Or run the script again (it will ask if you want to remove the existing container).

## Reset All Data

To remove the container and its volume:
```bash
docker rm n8n
docker volume rm n8n_data
```

Then run the command again to start fresh.

## Useful Docker Commands

### View running containers
```bash
docker ps
```

### View all containers (including stopped)
```bash
docker ps -a
```

### View container logs
```bash
docker logs n8n
```

### Execute command in container
```bash
docker exec -it n8n /bin/bash
```

## Command Breakdown

```
docker run          # Create and run a new container
  -it               # Interactive terminal (keep STDIN open, allocate pseudo-TTY)
  --name n8n        # Container name
  -p 5678:5678      # Map port 5678 to port 5678
  -v n8n_data:...   # Mount volume for persistent data
  n8nio/n8n         # Image name
```

## Next Steps

1. Start n8n using one of the methods above
2. Open http://localhost:5678
3. Create your first workflow
4. Add integrations and build automations

## Resources

- [n8n Documentation](https://docs.n8n.io/)
- [Docker Hub - n8n](https://hub.docker.com/r/n8nio/n8n)
