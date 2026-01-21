# n8n Setup with Docker

This setup runs n8n locally using Docker and Docker Compose.

## Prerequisites

- Docker installed on your system
- Docker Compose installed
- At least 2GB of free disk space
- Port 5678 available (or modify in docker-compose.yml)

## Quick Start

### 1. Start n8n

```bash
docker-compose up -d
```

This will:
- Pull the latest n8n image
- Create a PostgreSQL database for storing workflows
- Start both services in the background

### 2. Access n8n

Open your browser and go to:
```
http://localhost:5678
```

### 3. Stop n8n

```bash
docker-compose down
```

## Useful Commands

### View logs
```bash
docker-compose logs -f n8n
```

### Restart services
```bash
docker-compose restart
```

### Remove all data (reset)
```bash
docker-compose down -v
```

### Check running containers
```bash
docker-compose ps
```

## Configuration

### Change Port
Edit `docker-compose.yml` and modify:
```yaml
ports:
  - "5678:5678"  # Change first number to your desired port
```

### Add Credentials
n8n will prompt you to set up credentials the first time you log in.

### Webhooks
For webhooks to work from external services:
- Update `WEBHOOK_URL` in docker-compose.yml with your actual IP/domain
- Example: `WEBHOOK_URL=http://your-ip:5678/`

## Folder Structure

```
.
├── docker-compose.yml    # Docker configuration
├── .env                  # Environment variables
└── README.md            # This file
```

## Volumes

- `n8n_storage`: Stores n8n data and workflows
- `postgres_storage`: Stores database data

Data persists even when containers are stopped.

## Troubleshooting

### Port already in use
```bash
# Find what's using port 5678
netstat -ano | findstr :5678

# Change port in docker-compose.yml or kill the process
```

### Database connection issues
Check the logs:
```bash
docker-compose logs postgres
```

### Reset everything
```bash
docker-compose down -v
docker-compose up -d
```

## Next Steps

1. Open http://localhost:5678
2. Create your first workflow
3. Add connectors/integrations
4. Set up credentials for your services
5. Build and test workflows

## Resources

- [n8n Documentation](https://docs.n8n.io/)
- [n8n Node Library](https://n8n.io/nodes)
- [Docker Compose Docs](https://docs.docker.com/compose/)
