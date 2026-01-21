"""
Flask API server for the fully-local chatbot
Exposes endpoints for n8n integration: /api/chat, /api/upload-document, /health
"""

import os
import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

from src.services.local_llm_service import LocalLLMService
from src.services.local_rag_service import LocalRAGService
from src.services.local_media_service import LocalMediaService

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

llm = LocalLLMService()
rag = LocalRAGService()
media = LocalMediaService()

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "model": os.getenv('OLLAMA_MODEL', 'mistral')
    })

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json(force=True)
        user_id = data.get('user_id', 'n8n-user')
        message = data.get('message', '')
        if not message:
            return jsonify({"error": "No message provided"}), 400

        rag_result = rag.query(message)
        context = rag_result['answer'] if rag_result['answer'] else None
        response = llm.generate_response(user_id, message, context)

        llm.add_message(user_id, 'user', message)
        llm.add_message(user_id, 'assistant', response)

        return jsonify({
            "response": response,
            "sources": rag_result.get('sources', []),
            "timestamp": datetime.now().isoformat()
        }), 200
    except Exception as e:
        logger.error(f"Error in /api/chat: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/upload-document', methods=['POST'])
def upload_document():
    try:
        if 'file' not in request.files:
            return jsonify({"error": "No file provided"}), 400
        file = request.files['file']
        if file.filename == '':
            return jsonify({"error": "No file selected"}), 400
        if not file.filename.lower().endswith('.pdf'):
            return jsonify({"error": "Only PDF files are supported"}), 400
        filepath = os.path.join('uploads', file.filename)
        file.save(filepath)
        success = rag.add_pdf_document(filepath)
        return jsonify({"success": success, "filename": file.filename}), 200 if success else 500
    except Exception as e:
        logger.error(f"Error in /api/upload-document: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/documents', methods=['GET'])
def documents():
    try:
        return jsonify(rag.get_documents_info()), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    host = os.getenv('HOST', '0.0.0.0')
    port = int(os.getenv('PORT', '5000'))
    logger.info(f"Starting local chatbot Flask server on {host}:{port}")
    app.run(host=host, port=port)
