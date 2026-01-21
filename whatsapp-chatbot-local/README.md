# FULLY LOCAL AI CHATBOT
# No APIs, No Keys, Everything Runs Offline

## What's Included

✅ **Ollama** - Local LLM (Mistral, Llama2, etc.)
✅ **Hugging Face** - Local embeddings (no API key)
✅ **FAISS** - Local vector database
✅ **Whisper** - Local speech-to-text
✅ **Tesseract** - Local image OCR
✅ **PyPDF** - Local PDF processing
✅ **CLI Interface** - Interactive terminal chat

## Quick Start (5 minutes)

### Step 1: Install Ollama
Download from: https://ollama.ai

```bash
# After installing, run Ollama server
ollama serve
```

### Step 2: Pull a Model
In another terminal:
```bash
ollama pull mistral
```

### Step 3: Install Python Dependencies
```bash
cd whatsapp-chatbot-local
pip install -r requirements.txt
```

### Step 4: Run the Chatbot
```bash
python app.py
```

That's it! Type your questions in the terminal.

## Optional: Install Additional Tools

### Tesseract OCR (for image text extraction)
**Windows:**
- Download: https://github.com/UB-Mannheim/tesseract/wiki
- Install with default path

**macOS:**
```bash
brew install tesseract
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### FFmpeg (for audio processing)
**Windows:**
- Download: https://ffmpeg.org/download.html
- Add to PATH

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt-get install ffmpeg
```

## Commands in Chat

```
pdf <path>     - Upload PDF for RAG search
image <path>   - Extract text from image
audio <path>   - Transcribe audio file
status         - Show system status
clear          - Clear conversation
quit           - Exit
```

## Examples

### Upload a PDF
```
You: pdf C:\Users\Documents\manual.pdf
Bot: ✓ PDF indexed

You: What's in the manual?
Bot: [Answer from your PDF]
```

### Process an Image
```
You: image C:\Pictures\screenshot.png
Bot: Image processed. Extracted text: [text from image]
```

### Transcribe Audio
```
You: audio C:\Downloads\message.mp3
Bot: [Transcribed text and response]
```

## Configuration

Edit `.env` to change:
```bash
OLLAMA_MODEL=mistral          # Available: mistral, llama2, neural-chat, etc.
WHISPER_MODEL=base            # Available: tiny, base, small, medium, large
EMBEDDINGS_MODEL=...          # Local Hugging Face model
```

## System Requirements

- **CPU**: Any modern processor (dual-core minimum)
- **RAM**: 4GB minimum (8GB recommended for larger models)
- **Disk**: 10GB for models + documents
- **Internet**: Only for initial model downloads

## Supported File Formats

- **Documents**: PDF
- **Images**: JPG, PNG
- **Audio**: MP3, WAV, OGG, M4A
- **Text**: Any text input

## Troubleshooting

### Ollama not connecting
```bash
# Make sure Ollama server is running
ollama serve

# Verify in new terminal:
curl http://localhost:11434/api/tags
```

### Model not found
```bash
# List available models
ollama ls

# Pull a model
ollama pull mistral
```

### Memory issues with large models
```bash
# Use smaller models
ollama pull neural-chat   # Lightweight
ollama pull orca-mini     # Very lightweight
```

### Tesseract/FFmpeg not found
```bash
# Windows: Add to PATH and restart
# macOS/Linux: Install via package manager
```

## Performance Tips

1. **First run is slow**: Models download and initialize
2. **Smaller models are faster**: mistral, neural-chat, orca-mini
3. **GPU acceleration**: Install CUDA for much faster inference
4. **Reduce context**: Fewer documents = faster responses

## Model Recommendations

| Model | Speed | Size | Quality |
|-------|-------|------|---------|
| mistral | Fast | 4GB | Good |
| neural-chat | Very Fast | 5GB | Good |
| orca-mini | Very Fast | 3GB | Fair |
| llama2 | Slow | 4GB | Excellent |

## Data Privacy

✅ All data stays on your computer
✅ No cloud storage
✅ No API calls
✅ No external services
✅ Can work completely offline (after models loaded)

## Advanced: Use Different LLM

### Option 1: GPT4All (Simpler)
```bash
pip install gpt4all
# Then modify local_llm_service.py to use gpt4all
```

### Option 2: LLaMA with llama-cpp-python
```bash
pip install llama-cpp-python
# Download GGML models
```

## Resource Monitoring

While running, monitor:
```bash
# Windows
tasklist | findstr python

# macOS/Linux
ps aux | grep python
```

## Next Steps

1. Run the chatbot
2. Upload your first PDF
3. Ask questions about it
4. Try different models
5. Deploy to Flask server (optional)

## Creating a Web Server

If you want to expose this as a web API:

```bash
# Create flask_server.py
python flask_server.py
# Access at http://localhost:5000
```

## Contributing

To improve:
1. Add new services to src/services/
2. Modify app.py to integrate them
3. Test locally

## License

MIT - Use freely for any purpose

## Support

This is fully self-contained. All issues are local environment setup.
Check logs for details.

---

**Ready to chat?** Run `python app.py` now!
