"""
Main Flask application for WhatsApp chatbot
"""

import os
import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from datetime import datetime

# Import services
from src.services.whatsapp_service import WhatsAppService
from src.services.media_service import MediaService
from src.services.rag_service import RAGService
from src.services.chat_service import ChatService

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Initialize services
whatsapp = WhatsAppService()
media = MediaService()
rag = RAGService()
chat = ChatService()


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    })


@app.route('/webhook', methods=['POST'])
def webhook():
    """
    Webhook endpoint for receiving WhatsApp messages from Twilio
    """
    try:
        # Parse incoming message
        incoming_message = whatsapp.parse_incoming_message(request.form)
        
        user_id = incoming_message['from']
        user_message = incoming_message['body']
        media_count = incoming_message['media_count']
        media_urls = incoming_message['media_urls']
        media_types = incoming_message['media_types']
        
        logger.info(f"Received message from {user_id}: {user_message[:50]}")
        
        # Process media if present
        media_text = ""
        if media_count > 0:
            for i, (media_url, media_type) in enumerate(zip(media_urls, media_types)):
                if not media_url:
                    continue
                
                # Download media
                file_path = media.download_media(media_url, media_type)
                if not file_path:
                    continue
                
                # Process based on type
                if 'image' in media_type:
                    analysis = media.analyze_image(file_path)
                    media_text += f"\n[Image {i+1}]: {analysis}"
                elif 'application/pdf' in media_type:
                    # Add PDF to RAG
                    rag.add_pdf_document(file_path)
                    media_text += f"\n[PDF {i+1}]: Document added to knowledge base"
                elif 'audio' in media_type:
                    transcription = media.process_audio(file_path)
                    if transcription:
                        media_text += f"\n[Voice Message]: {transcription}"
        
        # Combine user message with media content
        full_message = user_message
        if media_text:
            full_message += media_text
        
        # Query RAG if documents exist
        rag_result = rag.query(full_message)
        
        # Generate response
        response_text = chat.get_context_aware_response(user_id, full_message, rag_result)
        
        # Send response back to WhatsApp
        whatsapp.send_message(incoming_message['from'], response_text)
        
        # Return success response
        return whatsapp.create_twiml_response(), 200
    
    except Exception as e:
        logger.error(f"Error processing webhook: {str(e)}")
        return whatsapp.create_twiml_response("Sorry, an error occurred."), 500


@app.route('/api/send-message', methods=['POST'])
def send_message():
    """
    API endpoint to send message to a user
    """
    try:
        data = request.json
        to = data.get('to')
        message = data.get('message')
        
        if not to or not message:
            return jsonify({"error": "Missing 'to' or 'message'"}), 400
        
        success = whatsapp.send_message(to, message)
        
        return jsonify({
            "success": success,
            "timestamp": datetime.now().isoformat()
        }), 200 if success else 500
    
    except Exception as e:
        logger.error(f"Error sending message: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/upload-document', methods=['POST'])
def upload_document():
    """
    API endpoint to upload PDF document for RAG
    """
    try:
        if 'file' not in request.files:
            return jsonify({"error": "No file provided"}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({"error": "No file selected"}), 400
        
        if not file.filename.lower().endswith('.pdf'):
            return jsonify({"error": "Only PDF files are supported"}), 400
        
        # Save file
        filepath = os.path.join('uploads', file.filename)
        file.save(filepath)
        
        # Add to RAG
        success = rag.add_pdf_document(filepath)
        
        return jsonify({
            "success": success,
            "filename": file.filename,
            "timestamp": datetime.now().isoformat()
        }), 200 if success else 500
    
    except Exception as e:
        logger.error(f"Error uploading document: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/chat', methods=['POST'])
def chat_endpoint():
    """
    API endpoint for direct chat (without WhatsApp)
    """
    try:
        data = request.json
        user_id = data.get('user_id', 'test-user')
        message = data.get('message')
        
        if not message:
            return jsonify({"error": "No message provided"}), 400
        
        # Query RAG
        rag_result = rag.query(message)
        
        # Generate response
        response = chat.get_context_aware_response(user_id, message, rag_result)
        
        return jsonify({
            "response": response,
            "sources": rag_result['sources'],
            "timestamp": datetime.now().isoformat()
        }), 200
    
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/documents', methods=['GET'])
def get_documents():
    """Get information about loaded documents"""
    try:
        info = rag.get_documents_info()
        return jsonify(info), 200
    except Exception as e:
        logger.error(f"Error getting documents info: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/conversation/<user_id>', methods=['GET'])
def get_conversation(user_id):
    """Get conversation history for a user"""
    try:
        history = chat.get_conversation_history(user_id)
        return jsonify({
            "user_id": user_id,
            "messages": history
        }), 200
    except Exception as e:
        logger.error(f"Error getting conversation: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/conversation/<user_id>/summary', methods=['GET'])
def get_conversation_summary(user_id):
    """Get summary of conversation for a user"""
    try:
        summary = chat.summarize_conversation(user_id)
        return jsonify({
            "user_id": user_id,
            "summary": summary
        }), 200
    except Exception as e:
        logger.error(f"Error getting summary: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/conversation/<user_id>/clear', methods=['DELETE'])
def clear_conversation(user_id):
    """Clear conversation history for a user"""
    try:
        chat.clear_conversation(user_id)
        return jsonify({
            "success": True,
            "user_id": user_id,
            "message": "Conversation cleared"
        }), 200
    except Exception as e:
        logger.error(f"Error clearing conversation: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get chatbot statistics"""
    try:
        stats = {
            "documents": rag.get_documents_info(),
            "timestamp": datetime.now().isoformat()
        }
        return jsonify(stats), 200
    except Exception as e:
        logger.error(f"Error getting stats: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    host = os.getenv('HOST', '0.0.0.0')
    
    logger.info(f"Starting WhatsApp Chatbot on {host}:{port}")
    app.run(host=host, port=port, debug=os.getenv('FLASK_DEBUG', False))
