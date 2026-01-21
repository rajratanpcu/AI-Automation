# Detailed Setup Guide

## Complete Installation Steps

### Prerequisites Checklist

- [ ] Python 3.11+ installed
- [ ] Docker & Docker Compose (optional but recommended)
- [ ] OpenAI API key
- [ ] Twilio account with WhatsApp enabled
- [ ] ngrok or similar for local testing (optional)

### Step 1: Clone/Setup Project

```bash
cd whatsapp-chatbot
```

### Step 2: Create Environment File

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```bash
# Get from https://console.twilio.com
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_PHONE_NUMBER=+14155552671

# Get from https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxx
OPENAI_MODEL=gpt-4

# Optional configurations
LLM_PROVIDER=openai
PORT=5000
HOST=0.0.0.0
```

### Step 3: Install Dependencies

#### Using Docker (Recommended)

```bash
docker-compose build
docker-compose up -d
```

#### Using Local Python

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py
```

### Step 4: Verify Installation

```bash
# Check if running
curl http://localhost:5000/health

# Should return:
# {"status": "healthy", "timestamp": "2024-01-07T..."}
```

### Step 5: Configure Twilio Webhooks

1. Go to [Twilio Console](https://console.twilio.com)
2. Navigate to: Messaging → WhatsApp → Sandbox Settings
3. Set webhook URL:
   - Webhook URL: `https://your-domain.com/webhook`
   - Method: POST
4. Click "Save"

#### For Local Testing with ngrok

```bash
# Install ngrok
# Then run:
ngrok http 5000

# Copy the HTTPS URL (e.g., https://abc123.ngrok.io)
# Use in Twilio: https://abc123.ngrok.io/webhook
```

### Step 6: Test the Chatbot

#### Via WhatsApp
1. Save the Twilio WhatsApp Business number to your contacts
2. Send a test message
3. Should receive an automated response

#### Via API
```bash
# Direct chat test
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test-user",
    "message": "Hello chatbot!"
  }'

# Health check
curl http://localhost:5000/health

# Get stats
curl http://localhost:5000/api/stats
```

## Configuration Options

### LLM Providers

#### OpenAI (Default)
```bash
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-xxx
OPENAI_MODEL=gpt-4
```

#### Hugging Face
```bash
LLM_PROVIDER=huggingface
HUGGINGFACE_API_KEY=hf_xxx
```

#### Local Ollama
```bash
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
```

### Vector Databases

#### FAISS (Default - Local)
```bash
VECTOR_DB_TYPE=faiss
# Uses local storage in data/vector_store
```

#### Pinecone (Cloud)
```bash
VECTOR_DB_TYPE=pinecone
PINECONE_API_KEY=xxx
PINECONE_ENVIRONMENT=us-west1-gcp
```

### File Upload Settings
```bash
MAX_FILE_SIZE=50000000      # 50MB
ALLOWED_EXTENSIONS=pdf,jpg,jpeg,png,mp3,wav,ogg
```

## Troubleshooting

### 1. Port 5000 Already in Use

**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**macOS/Linux:**
```bash
lsof -i :5000
kill -9 <PID>
```

Or change PORT in .env

### 2. OpenAI API Key Errors

```
AuthenticationError: Incorrect API key provided
```

- Verify API key in `.env`
- Check at https://platform.openai.com/api-keys
- Ensure account has available credits

### 3. Twilio Connection Issues

```
Error: Invalid account SID or auth token
```

- Verify credentials in `.env`
- Get from https://console.twilio.com
- Check credentials format (SID starts with "AC")

### 4. Webhook Not Receiving Messages

- Ensure webhook URL is HTTPS
- Twilio cannot reach HTTP URLs
- Check firewall/network settings
- Use ngrok for local testing

### 5. Memory/Performance Issues

```bash
# Reduce chunk size in rag_service.py
chunk_size=500  # From 1000

# Limit retrieval results
search_kwargs={"k": 2}  # From 3

# For Docker, increase memory
# Edit docker-compose.yml:
# mem_limit: 2g
```

### 6. PDF Not Being Processed

- Ensure file is valid PDF
- Check file size < 50MB
- Try different PDF format
- Check logs: `docker-compose logs -f`

## Docker Useful Commands

```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild image
docker-compose build --no-cache

# Remove all data
docker-compose down -v

# Execute command in container
docker-compose exec chatbot bash

# Check resource usage
docker stats
```

## Performance Tuning

### For High-Volume Usage

1. **Use Redis for caching**
```bash
pip install redis
# Add to docker-compose.yml
```

2. **Implement async processing**
```bash
pip install celery
```

3. **Switch to production WSGI**
```bash
pip install gunicorn
# Run: gunicorn -w 4 app:app
```

4. **Use Pinecone instead of FAISS**
```bash
pip install pinecone-client
# Update .env
```

## Database Setup (Optional)

For persistent conversation storage:

```bash
pip install sqlalchemy flask-sqlalchemy

# Create models in src/models/
# Initialize in app.py
```

## Monitoring and Logging

### View Real-time Logs
```bash
# Docker
docker-compose logs -f chatbot

# Local
# Logs printed to console
```

### Configure Log Levels
Edit `app.py`:
```python
logging.basicConfig(level=logging.DEBUG)  # More verbose
```

### Log Files
Configure in app.py for file logging:
```python
handler = logging.FileHandler('app.log')
```

## Testing API Endpoints

### Using Postman

1. Import endpoints from API.md
2. Set `{{host}}` to `http://localhost:5000`
3. Set authentication headers if needed
4. Test each endpoint

### Using curl

```bash
# Upload document
curl -X POST http://localhost:5000/api/upload-document \
  -F "file=@path/to/document.pdf"

# Chat
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id":"user1","message":"test"}'

# Send message
curl -X POST http://localhost:5000/api/send-message \
  -H "Content-Type: application/json" \
  -d '{"to":"+1234567890","message":"test"}'
```

## Production Deployment

### AWS Deployment

1. Push image to ECR
2. Deploy with ECS/Fargate
3. Use RDS for persistent storage
4. CloudFront for CDN
5. CloudWatch for monitoring

### Heroku Deployment

```bash
heroku login
heroku create your-app-name
git push heroku main
heroku config:set OPENAI_API_KEY=sk-xxx
```

### Self-Hosted

1. Use nginx as reverse proxy
2. Setup SSL with Let's Encrypt
3. Use systemd for process management
4. Setup monitoring with Prometheus

## Next Steps

1. Test with WhatsApp messages
2. Upload sample documents
3. Customize prompts in chat_service.py
4. Setup user authentication
5. Configure production deployment
6. Setup monitoring and alerts
