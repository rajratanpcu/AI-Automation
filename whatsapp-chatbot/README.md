# WhatsApp AI Chatbot with RAG

An advanced WhatsApp chatbot powered by OpenAI with Retrieval-Augmented Generation (RAG) capabilities. Supports text, voice, images, and PDF documents.

## Features

✅ **Multi-format Support**
- Text messages
- Voice messages (Whisper transcription)
- Image analysis (GPT-4 Vision)
- PDF documents (RAG)

✅ **RAG (Retrieval-Augmented Generation)**
- Vector database (FAISS)
- PDF document indexing
- Semantic search
- Context-aware responses

✅ **Advanced Chat Features**
- Conversation history
- Context awareness
- Message summarization
- Multi-user support

✅ **Easy Integration**
- Twilio WhatsApp API
- REST API endpoints
- Docker support
- Webhook integration

## Project Structure

```
whatsapp-chatbot/
├── app.py                    # Main Flask application
├── requirements.txt          # Python dependencies
├── docker-compose.yml       # Docker Compose configuration
├── Dockerfile              # Docker image definition
├── .env.example            # Environment variables template
├── README.md               # This file
├── SETUP.md               # Detailed setup guide
├── API.md                 # API documentation
├── src/
│   ├── __init__.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── whatsapp_service.py    # WhatsApp/Twilio integration
│   │   ├── media_service.py       # Image, PDF, voice processing
│   │   ├── rag_service.py         # RAG and vector database
│   │   └── chat_service.py        # Chat and LLM integration
│   └── utils/
├── uploads/                # Uploaded files storage
└── data/                   # RAG vector store
```

## Prerequisites

- Python 3.11+ or Docker
- OpenAI API key
- Twilio account with WhatsApp integration
- At least 4GB RAM recommended

## Quick Start

### Option 1: Docker (Recommended)

```bash
# Clone/Navigate to project
cd whatsapp-chatbot

# Copy and configure environment
cp .env.example .env
# Edit .env with your credentials

# Build and start
docker-compose up -d

# View logs
docker-compose logs -f chatbot
```

### Option 2: Local Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your credentials

# Run application
python app.py
```

The chatbot will be available at `http://localhost:5000`

## Configuration

### Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
# WhatsApp/Twilio
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890

# OpenAI
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-4

# Server
PORT=5000
HOST=0.0.0.0
```

## API Endpoints

### Webhook
```
POST /webhook
```
Receives WhatsApp messages from Twilio (configured in Twilio console)

### Chat
```
POST /api/chat
Body: {"user_id": "user123", "message": "Hello"}
```
Direct chat interface without WhatsApp

### Send Message
```
POST /api/send-message
Body: {"to": "+1234567890", "message": "Hello"}
```
Send WhatsApp message programmatically

### Upload Document
```
POST /api/upload-document
Form-data: file (PDF file)
```
Upload PDF for RAG indexing

### Get Documents
```
GET /api/documents
```
Get information about indexed documents

### Conversation History
```
GET /api/conversation/{user_id}
```
Get conversation history for a user

### Conversation Summary
```
GET /api/conversation/{user_id}/summary
```
Get AI-generated summary of conversation

### Clear Conversation
```
DELETE /api/conversation/{user_id}/clear
```
Clear conversation history for a user

### Health Check
```
GET /health
```
Check if service is running

### Statistics
```
GET /api/stats
```
Get chatbot statistics

## Setting Up Twilio WhatsApp Integration

1. **Create Twilio Account**: [twilio.com](https://www.twilio.com)

2. **Setup WhatsApp Sandbox**:
   - Go to Programmable Messaging → WhatsApp → Sandbox
   - Save your WhatsApp Business Phone Number

3. **Configure Webhook**:
   - Webhook URL: `https://your-domain.com/webhook` (HTTPS required)
   - Method: POST
   - Set in Twilio console under Messaging > Webhooks

4. **Get Credentials**:
   - Account SID: Dashboard
   - Auth Token: Dashboard
   - Phone Number: WhatsApp Sandbox settings

## Processing Capabilities

### Text Messages
- Direct LLM response
- RAG-enhanced if documents loaded
- Conversation history aware

### Voice Messages (.ogg, .mp3, .wav)
- Transcribed using Whisper API
- Treated as text input
- Full RAG support

### Images (.jpg, .png)
- Analyzed using GPT-4 Vision
- Text extraction via OCR
- Context added to responses

### PDF Documents (.pdf)
- Automatically indexed with RAG
- Chunked and embedded
- Searchable with semantic search

## Usage Examples

### 1. Upload a Document
```bash
curl -X POST http://localhost:5000/api/upload-document \
  -F "file=@document.pdf"
```

### 2. Chat with Context
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user123",
    "message": "What is mentioned about AI in the documents?"
  }'
```

### 3. Send WhatsApp Message
```bash
curl -X POST http://localhost:5000/api/send-message \
  -H "Content-Type: application/json" \
  -d '{
    "to": "+1234567890",
    "message": "Hello from WhatsApp Bot!"
  }'
```

## Troubleshooting

### Port Already in Use
```bash
# On Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# On Linux/Mac
lsof -i :5000
kill -9 <PID>
```

### OpenAI API Errors
- Check API key validity
- Check account credits
- Check rate limits

### Twilio Integration Issues
- Verify phone numbers with country codes
- Check webhook URL is HTTPS
- Verify Twilio credentials

### Document Processing Issues
- Ensure PDF files are valid
- Check file size (max 50MB)
- Verify sufficient disk space

## Performance Optimization

- **Vector DB**: Currently using FAISS (in-memory). For production, consider Pinecone or Weaviate
- **Caching**: Implement Redis for conversation caching
- **Async Processing**: Use Celery for long-running tasks
- **Rate Limiting**: Add rate limiting for API endpoints

## Security Considerations

- Always use HTTPS for webhooks
- Keep API keys in environment variables
- Implement rate limiting
- Validate file uploads
- Sanitize user inputs
- Use strong authentication for admin endpoints

## Advanced Features

### Custom RAG Configuration
Edit `src/services/rag_service.py` to:
- Change chunk size
- Adjust retriever search parameters
- Switch vector database providers
- Customize prompts

### Custom LLM Models
Change `OPENAI_MODEL` in `.env` to:
- `gpt-4` - Most capable
- `gpt-3.5-turbo` - Faster, cheaper
- Custom Hugging Face models

### Database Integration
Add SQLAlchemy models for:
- Persistent conversation storage
- User profiles
- Usage analytics
- Audit logs

## Resources

- [Twilio WhatsApp API](https://www.twilio.com/whatsapp)
- [OpenAI API](https://openai.com/api/)
- [LangChain Documentation](https://python.langchain.com/)
- [FAISS Vector Database](https://github.com/facebookresearch/faiss)

## License

MIT License - See LICENSE file

## Support

For issues, questions, or suggestions:
1. Check the SETUP.md and API.md files
2. Review error logs
3. Check Twilio and OpenAI status pages

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push and create a Pull Request

## Future Enhancements

- [ ] Multi-language support
- [ ] Image generation capabilities
- [ ] Scheduled messages
- [ ] Advanced analytics dashboard
- [ ] Custom knowledge base management UI
- [ ] Integration with more LLM providers
- [ ] Telegram and Slack support
