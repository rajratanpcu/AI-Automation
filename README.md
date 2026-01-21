# AI ChatBot Projects Suite

A comprehensive collection of WhatsApp AI chatbots with different deployment options. Choose between cloud-based (with APIs) or fully local (offline) implementations.

## 📋 Project Overview

This repository contains three different chatbot implementations:

### 1. **WhatsApp ChatBot** (Cloud-Based with APIs)
- Advanced RAG (Retrieval-Augmented Generation) capabilities
- Multi-format support: text, voice, images, PDFs
- OpenAI GPT-4 integration
- Twilio WhatsApp API integration
- Vector database (FAISS) for semantic search
- Perfect for production environments

### 2. **WhatsApp ChatBot Local** (Fully Offline)
- No APIs or keys required
- Runs completely offline
- Local LLM (Ollama: Mistral, Llama2, etc.)
- Local embeddings (Hugging Face)
- Local RAG with FAISS
- Speech-to-text (Whisper)
- Image OCR (Tesseract)
- Great for privacy-focused solutions

### 3. **n8n Workflow Automation**
- Visual workflow automation platform
- WhatsApp chatbot integration
- Webhook support
- Pre-built workflows for WhatsApp

## 📁 Project Structure

```
.
├── README.md                          # This file
├── QUICK_START.md                     # Quick start guide
├── docker-compose.yml                 # Main Docker setup
├── start-n8n.bat / start-n8n.ps1      # n8n startup scripts
│
├── whatsapp-chatbot/                  # Cloud-based chatbot
│   ├── app.py                         # Flask application
│   ├── requirements.txt               # Python dependencies
│   ├── docker-compose.yml             # Docker configuration
│   ├── Dockerfile                     # Container definition
│   ├── API.md                         # API documentation
│   ├── SETUP.md                       # Detailed setup guide
│   ├── src/
│   │   ├── services/                  # Service modules
│   │   │   ├── whatsapp_service.py    # Twilio integration
│   │   │   ├── chat_service.py        # OpenAI integration
│   │   │   ├── rag_service.py         # RAG system
│   │   │   └── media_service.py       # Media processing
│   │   └── utils/                     # Utility functions
│   ├── uploads/                       # Uploaded files
│   └── data/                          # Vector store
│
├── whatsapp-chatbot-local/            # Local offline chatbot
│   ├── app.py                         # CLI application
│   ├── flask_server.py                # Optional Flask server
│   ├── requirements.txt               # Python dependencies
│   ├── docker-compose.yml             # Docker configuration
│   ├── Dockerfile                     # Container definition
│   ├── src/
│   │   └── services/                  # Service modules
│   │       ├── local_llm_service.py   # Ollama integration
│   │       ├── local_rag_service.py   # Local RAG
│   │       └── local_media_service.py # Media processing
│   ├── uploads/                       # Uploaded files
│   └── data/                          # Local vector store
│
└── n8n/                               # n8n automation
    └── workflows/
        └── whatsapp-chatbot.json      # WhatsApp workflow
```

## 🚀 Quick Start

### Option 1: Cloud-Based ChatBot (with APIs)

```bash
cd whatsapp-chatbot
cp .env.example .env
# Edit .env with your OpenAI and Twilio credentials
docker-compose up -d
```

Access at: `http://localhost:5000`

### Option 2: Local Offline ChatBot (No APIs)

```bash
# Install Ollama first from https://ollama.ai
cd whatsapp-chatbot-local
pip install -r requirements.txt
python app.py
```

### Option 3: n8n Workflow Automation

```bash
docker-compose up -d
```

Access at: `http://localhost:5678`

## 📋 Prerequisites

### For Cloud-Based Version
- Python 3.11+ or Docker
- OpenAI API key
- Twilio account with WhatsApp integration
- 4GB RAM minimum

### For Local Offline Version
- Python 3.8+
- Ollama (download from https://ollama.ai)
- 8GB RAM recommended
- FFmpeg (for audio)
- Tesseract (for OCR)

### For n8n
- Docker & Docker Compose
- 2GB free disk space
- Port 5678 available

## ✨ Features

### Cloud-Based Chatbot
✅ GPT-4 Vision for image analysis
✅ Voice transcription (Whisper)
✅ PDF RAG with semantic search
✅ Conversation history
✅ Multi-user support
✅ REST API endpoints
✅ Webhook integration

### Local Offline Chatbot
✅ Completely offline - no internet required
✅ Privacy-focused (no data sent to external APIs)
✅ Fast response times
✅ Customizable local models
✅ No API key management
✅ CLI and optional web interface

## 📚 Documentation

- **[Cloud ChatBot Setup](whatsapp-chatbot/SETUP.md)** - Detailed configuration guide
- **[Cloud ChatBot API](whatsapp-chatbot/API.md)** - REST API documentation
- **[Local ChatBot Info](whatsapp-chatbot-local/README.md)** - Offline setup guide
- **[n8n Workflows](n8n/)** - Automation workflows

## 🐳 Docker Commands

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down

# Remove all data (reset)
docker-compose down -v

# Check running containers
docker-compose ps
```

## 🔧 Configuration

Each project has its own configuration:
- **Cloud**: `.env` file with OpenAI and Twilio keys
- **Local**: Configuration in `app.py` for Ollama model selection
- **n8n**: Environment variables in `docker-compose.yml`

## 🐛 Troubleshooting

**Port already in use:**
```bash
# Windows
netstat -ano | findstr :5000  # or :5678 for n8n

# Linux/Mac
lsof -i :5000
```

**Docker issues:**
```bash
docker-compose down -v  # Reset everything
docker-compose up -d --build  # Rebuild from scratch
```

**Ollama issues (Local only):**
```bash
ollama serve  # Start Ollama in separate terminal
ollama list   # Check available models
ollama pull mistral  # Download a model
```

## 🔄 Git & GitHub Setup

### Initialize Git Repository

```bash
# Initialize git in the project directory
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: AI ChatBot Projects Suite"

# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Update Remote URL

```bash
# If you already have a remote configured
git remote set-url origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
```

## 📖 License

This project is open source and available under the MIT License.

## 👥 Support

For issues or questions:
1. Check the specific project's README
2. Review the SETUP.md or API.md files
3. Check Docker logs: `docker-compose logs`

## 🔗 Links

- [OpenAI API](https://openai.com/api/)
- [Twilio WhatsApp](https://www.twilio.com/whatsapp)
- [n8n Automation](https://n8n.io/)
- [Ollama Local Models](https://ollama.ai/)
- [FAISS Vector Database](https://github.com/facebookresearch/faiss)
