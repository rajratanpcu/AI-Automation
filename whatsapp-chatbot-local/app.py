"""
Local CLI Chat Application
No external APIs, all local
"""

import os
import logging
from datetime import datetime
from src.services.local_llm_service import LocalLLMService
from src.services.local_rag_service import LocalRAGService
from src.services.local_media_service import LocalMediaService

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ChatbotApp:
    def __init__(self):
        logger.info("=" * 60)
        logger.info("FULLY LOCAL AI CHATBOT - No APIs, No Keys Needed")
        logger.info("=" * 60)
        
        self.llm = LocalLLMService()
        self.rag = LocalRAGService()
        self.media = LocalMediaService()
        self.user_id = "local-user"

    def chat(self, user_message: str) -> str:
        """Process user message and return response"""
        try:
            # Query RAG if documents loaded
            rag_result = self.rag.query(user_message)
            context = rag_result['answer'] if rag_result['answer'] else None
            
            # Generate response
            response = self.llm.generate_response(self.user_id, user_message, context)
            
            # Add to history
            self.llm.add_message(self.user_id, "user", user_message)
            self.llm.add_message(self.user_id, "assistant", response)
            
            return response
        except Exception as e:
            logger.error(f"Error in chat: {str(e)}")
            return f"Error: {str(e)}"

    def upload_pdf(self, filepath: str) -> bool:
        """Upload PDF for RAG"""
        if os.path.exists(filepath):
            return self.rag.add_pdf_document(filepath)
        else:
            logger.error(f"File not found: {filepath}")
            return False

    def process_image(self, filepath: str) -> str:
        """Process image and extract text"""
        if os.path.exists(filepath):
            processed_path, text = self.media.process_image(filepath)
            return f"Image processed. Extracted text: {text[:200]}"
        else:
            logger.error(f"File not found: {filepath}")
            return "File not found"

    def process_audio(self, filepath: str) -> str:
        """Process audio and transcribe"""
        if os.path.exists(filepath):
            text = self.media.process_audio(filepath)
            if text:
                return self.chat(text)
            else:
                return "Could not transcribe audio"
        else:
            logger.error(f"File not found: {filepath}")
            return "File not found"

    def show_status(self):
        """Show system status"""
        doc_info = self.rag.get_documents_info()
        history = self.llm.get_conversation_history(self.user_id)
        
        print("\n" + "=" * 60)
        print("SYSTEM STATUS")
        print("=" * 60)
        print(f"LLM: {self.llm.model} (Ollama)")
        print(f"Embeddings: {os.getenv('EMBEDDINGS_MODEL', 'all-MiniLM-L6-v2')}")
        print(f"Indexed Documents: {doc_info['count']}")
        print(f"Messages: {len(history)}")
        print("=" * 60 + "\n")

    def run_interactive(self):
        """Run interactive CLI chatbot"""
        print("\n" + "=" * 60)
        print("FULLY LOCAL AI CHATBOT")
        print("=" * 60)
        print("Commands:")
        print("  'pdf <path>'    - Upload PDF")
        print("  'image <path>'  - Process image")
        print("  'audio <path>'  - Transcribe audio")
        print("  'status'        - Show status")
        print("  'clear'         - Clear conversation")
        print("  'quit'          - Exit")
        print("=" * 60 + "\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() == 'quit':
                    print("Goodbye!")
                    break
                
                if user_input.lower() == 'status':
                    self.show_status()
                    continue
                
                if user_input.lower() == 'clear':
                    self.llm.clear_conversation(self.user_id)
                    print("Conversation cleared.")
                    continue
                
                if user_input.lower().startswith('pdf '):
                    filepath = user_input[4:].strip()
                    print("Uploading PDF...")
                    if self.upload_pdf(filepath):
                        print("✓ PDF uploaded and indexed")
                    else:
                        print("✗ Failed to upload PDF")
                    continue
                
                if user_input.lower().startswith('image '):
                    filepath = user_input[6:].strip()
                    print("Processing image...")
                    print(self.process_image(filepath))
                    continue
                
                if user_input.lower().startswith('audio '):
                    filepath = user_input[6:].strip()
                    print("Transcribing audio...")
                    print("Bot:", self.process_audio(filepath))
                    continue
                
                # Regular chat
                print("Bot:", self.chat(user_input))
                
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                logger.error(f"Error: {str(e)}")
                print(f"Error: {str(e)}")


if __name__ == '__main__':
    app = ChatbotApp()
    app.run_interactive()
