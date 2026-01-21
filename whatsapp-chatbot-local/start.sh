#!/bin/bash
# FULLY LOCAL AI CHATBOT STARTUP SCRIPT
# macOS/Linux version

echo ""
echo "========================================"
echo "FULLY LOCAL AI CHATBOT STARTUP"
echo "========================================"
echo ""

# Create virtual environment if needed
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Check Ollama
echo ""
echo "Checking Ollama..."
if ! curl -s http://localhost:11434/api/tags > /dev/null; then
    echo ""
    echo "!! OLLAMA NOT RUNNING !!"
    echo ""
    echo "Please start Ollama:"
    echo "  1. brew install ollama  (or download from ollama.ai)"
    echo "  2. ollama serve"
    echo "  3. In another terminal, run this script"
    echo ""
    exit 1
fi

echo "✓ Ollama is running"

# Check if model exists
echo "Checking models..."
if ! curl -s http://localhost:11434/api/tags | grep -q "mistral"; then
    echo ""
    echo "No Mistral model found. Pulling..."
    ollama pull mistral
fi

echo ""
echo "========================================"
echo "READY TO CHAT!"
echo "========================================"
echo ""
echo "Commands:"
echo "  pdf <path>    - Upload PDF for RAG"
echo "  image <path>  - Extract text from image"
echo "  audio <path>  - Transcribe audio"
echo "  status        - Show system info"
echo "  clear         - Clear conversation"
echo "  quit          - Exit"
echo ""

# Run the chatbot
python app.py
