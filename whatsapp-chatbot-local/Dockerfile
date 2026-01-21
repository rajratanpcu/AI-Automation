FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    ffmpeg \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Download Whisper model at build time
RUN python -c "import whisper; whisper.load_model('base')"

# Copy code
COPY . .

# Create directories
RUN mkdir -p uploads data

# Run Flask API server for n8n integration
CMD ["python", "flask_server.py"]
