# API Documentation

Complete API reference for the WhatsApp Chatbot with RAG.

## Base URL

```
http://localhost:5000
```

## Authentication

Currently, no authentication is required. For production, implement API key or JWT authentication.

## Response Format

All responses are JSON:

```json
{
  "success": true,
  "data": {},
  "timestamp": "2024-01-07T12:34:56.789Z",
  "error": null
}
```

## Endpoints

### 1. Health Check

**Endpoint:** `GET /health`

**Purpose:** Verify service is running

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-07T12:34:56.789Z"
}
```

**Status Codes:**
- `200` - Service is healthy

---

### 2. Webhook (WhatsApp)

**Endpoint:** `POST /webhook`

**Purpose:** Receive messages from WhatsApp via Twilio

**Headers:**
- `Content-Type: application/x-www-form-urlencoded`

**Request Body (Form Data):**
```
MessageSid: SMxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
From: whatsapp:+1234567890
To: whatsapp:+1987654321
NumMedia: 0
Body: Hello bot!
```

**Response:**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<Response>
  <Message>Hello from bot!</Message>
</Response>
```

**Status Codes:**
- `200` - Message received and processed
- `400` - Invalid request
- `500` - Processing error

**Example:**
```bash
# Twilio handles this automatically
# Configure in Twilio console
```

---

### 3. Direct Chat

**Endpoint:** `POST /api/chat`

**Purpose:** Chat with the bot without WhatsApp

**Request:**
```json
{
  "user_id": "user123",
  "message": "What is the capital of France?"
}
```

**Response:**
```json
{
  "response": "The capital of France is Paris.",
  "sources": [
    {
      "content": "Paris is the capital and most populous city of France...",
      "metadata": {
        "source": "document.pdf",
        "page": 1
      }
    }
  ],
  "timestamp": "2024-01-07T12:34:56.789Z"
}
```

**Status Codes:**
- `200` - Success
- `400` - Missing message
- `500` - Server error

**Example:**
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user123",
    "message": "Hello!"
  }'
```

---

### 4. Send WhatsApp Message

**Endpoint:** `POST /api/send-message`

**Purpose:** Send message to user via WhatsApp

**Request:**
```json
{
  "to": "+1234567890",
  "message": "Hello from chatbot!"
}
```

**Response:**
```json
{
  "success": true,
  "timestamp": "2024-01-07T12:34:56.789Z"
}
```

**Status Codes:**
- `200` - Message sent
- `400` - Missing parameters
- `500` - Send failed

**Notes:**
- `to` must include country code (e.g., +1 for USA)
- Message max 1600 characters
- Rate limits apply

**Example:**
```bash
curl -X POST http://localhost:5000/api/send-message \
  -H "Content-Type: application/json" \
  -d '{
    "to": "+1234567890",
    "message": "Test message"
  }'
```

---

### 5. Upload Document

**Endpoint:** `POST /api/upload-document`

**Purpose:** Upload PDF for RAG indexing

**Request:**
```
Content-Type: multipart/form-data

file: <binary PDF file>
```

**Response:**
```json
{
  "success": true,
  "filename": "document.pdf",
  "timestamp": "2024-01-07T12:34:56.789Z"
}
```

**Status Codes:**
- `200` - Document uploaded and indexed
- `400` - Invalid file or missing file
- `500` - Processing error

**Constraints:**
- File type: PDF only
- Max size: 50MB
- File path: uploads/

**Example:**
```bash
curl -X POST http://localhost:5000/api/upload-document \
  -F "file=@document.pdf"
```

---

### 6. Get Documents Info

**Endpoint:** `GET /api/documents`

**Purpose:** Get information about indexed documents

**Response:**
```json
{
  "count": 15,
  "indexed": true
}
```

**Status Codes:**
- `200` - Success
- `500` - Error

**Example:**
```bash
curl http://localhost:5000/api/documents
```

---

### 7. Get Conversation History

**Endpoint:** `GET /api/conversation/<user_id>`

**Purpose:** Retrieve conversation history for a user

**Response:**
```json
{
  "user_id": "user123",
  "messages": [
    {
      "role": "user",
      "content": "Hello",
      "timestamp": "2024-01-07T12:34:56.789Z"
    },
    {
      "role": "assistant",
      "content": "Hi there!",
      "timestamp": "2024-01-07T12:34:57.123Z"
    }
  ]
}
```

**Status Codes:**
- `200` - Success (even if empty)
- `500` - Error

**Example:**
```bash
curl http://localhost:5000/api/conversation/user123
```

---

### 8. Get Conversation Summary

**Endpoint:** `GET /api/conversation/<user_id>/summary`

**Purpose:** Get AI-generated summary of conversation

**Response:**
```json
{
  "user_id": "user123",
  "summary": "The user asked about company policies and received information about vacation days and benefits."
}
```

**Status Codes:**
- `200` - Success
- `400` - No conversation
- `500` - Error

**Example:**
```bash
curl http://localhost:5000/api/conversation/user123/summary
```

---

### 9. Clear Conversation

**Endpoint:** `DELETE /api/conversation/<user_id>/clear`

**Purpose:** Clear all conversation history for a user

**Response:**
```json
{
  "success": true,
  "user_id": "user123",
  "message": "Conversation cleared"
}
```

**Status Codes:**
- `200` - Success
- `500` - Error

**Example:**
```bash
curl -X DELETE http://localhost:5000/api/conversation/user123/clear
```

---

### 10. Get Statistics

**Endpoint:** `GET /api/stats`

**Purpose:** Get chatbot statistics

**Response:**
```json
{
  "documents": {
    "count": 15,
    "indexed": true
  },
  "timestamp": "2024-01-07T12:34:56.789Z"
}
```

**Status Codes:**
- `200` - Success
- `500` - Error

**Example:**
```bash
curl http://localhost:5000/api/stats
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Missing 'to' or 'message'"
}
```

### 404 Not Found
```json
{
  "error": "Endpoint not found"
}
```

### 500 Internal Server Error
```json
{
  "error": "Internal server error"
}
```

---

## Rate Limiting

Currently not implemented. For production:

```bash
pip install Flask-Limiter
```

Configure in app.py:
```python
from flask_limiter import Limiter

limiter = Limiter(app)

@app.route('/api/chat', methods=['POST'])
@limiter.limit("10 per minute")
def chat_endpoint():
    ...
```

---

## Authentication (Production)

Add API key authentication:

```python
def require_api_key(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if not api_key or api_key != os.getenv('API_KEY'):
            return jsonify({"error": "Unauthorized"}), 401
        return f(*args, **kwargs)
    return decorated_function

@app.route('/api/chat', methods=['POST'])
@require_api_key
def chat_endpoint():
    ...
```

---

## Examples by Use Case

### Use Case 1: Chat with RAG Documents

1. Upload documents:
```bash
curl -X POST http://localhost:5000/api/upload-document \
  -F "file=@manual.pdf"
```

2. Ask questions:
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user1",
    "message": "What does the manual say about configuration?"
  }'
```

### Use Case 2: WhatsApp Integration

1. User sends WhatsApp message
2. Twilio forwards to POST /webhook
3. Bot processes and responds
4. User receives reply via WhatsApp

### Use Case 3: Bulk Message Sending

```bash
for phone in "+1111111111" "+2222222222" "+3333333333"; do
  curl -X POST http://localhost:5000/api/send-message \
    -H "Content-Type: application/json" \
    -d "{\"to\": \"$phone\", \"message\": \"Scheduled message\"}"
done
```

---

## Testing Tools

### Postman Collection

Create a Postman collection with these endpoints and test locally.

### cURL Examples

All examples in this documentation use cURL and can be copy-pasted into terminal.

### Python Client

```python
import requests

BASE_URL = "http://localhost:5000"

# Chat
response = requests.post(
    f"{BASE_URL}/api/chat",
    json={"user_id": "user1", "message": "Hello"}
)
print(response.json())

# Get documents
response = requests.get(f"{BASE_URL}/api/documents")
print(response.json())
```

---

## Webhooks Configuration

### Twilio Webhook Setup

1. Go to: https://console.twilio.com/
2. Navigate to: Messaging → WhatsApp → Sandbox Settings
3. Set "When a message comes in" to:
   - URL: `https://your-domain.com/webhook`
   - Method: POST
4. Save

### Testing Locally with ngrok

```bash
# Start ngrok
ngrok http 5000

# Update Twilio webhook to:
# https://abc123.ngrok.io/webhook
```

---

## Best Practices

1. **Always use HTTPS** in production
2. **Implement authentication** for API endpoints
3. **Add rate limiting** to prevent abuse
4. **Log all requests** for debugging
5. **Handle errors gracefully** with meaningful messages
6. **Validate input** before processing
7. **Set request timeouts** to prevent hanging
8. **Monitor API performance** and availability

---

## Support

For API issues:
- Check logs: `docker-compose logs -f`
- Verify environment variables
- Test with curl commands
- Review error messages in responses
