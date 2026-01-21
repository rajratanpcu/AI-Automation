"""
Local LLM Service using Ollama
Runs completely offline - no API keys needed
"""

import os
import logging
import requests
from typing import Optional

logger = logging.getLogger(__name__)


class LocalLLMService:
    def __init__(self):
        self.base_url = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
        self.model = os.getenv('OLLAMA_MODEL', 'mistral')
        self.conversation_history = {}
        self._verify_connection()

    def _verify_connection(self):
        """Verify Ollama is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=2)
            if response.status_code == 200:
                logger.info("✓ Connected to Ollama")
                models = response.json().get('models', [])
                logger.info(f"Available models: {[m['name'] for m in models]}")
            else:
                logger.error("✗ Cannot connect to Ollama")
        except Exception as e:
            logger.error(f"✗ Ollama not running: {str(e)}")
            logger.info("Install Ollama: https://ollama.ai")
            logger.info(f"Run: ollama serve")
            logger.info(f"Pull model: ollama pull {self.model}")

    def generate_response(self, user_id: str, user_message: str, context: Optional[str] = None) -> str:
        """
        Generate response using local Ollama model
        
        Args:
            user_id: User identifier
            user_message: User's message
            context: Optional context from RAG
        
        Returns:
            AI-generated response
        """
        try:
            # Build prompt with context
            system_prompt = """You are a helpful AI assistant. Be concise and friendly.
Keep responses under 500 characters when possible.
Answer based on provided context if available."""

            if context:
                prompt = f"""{system_prompt}

Context:
{context}

Question: {user_message}

Answer:"""
            else:
                prompt = f"""{system_prompt}

Question: {user_message}

Answer:"""

            # Call Ollama API
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "temperature": 0.7,
                },
                timeout=60
            )

            if response.status_code == 200:
                result = response.json()
                answer = result.get('response', '').strip()
                logger.info(f"Response generated for {user_id}")
                return answer
            else:
                logger.error(f"Ollama error: {response.status_code}")
                return "Sorry, I encountered an error. Please try again."

        except requests.exceptions.ConnectionError:
            logger.error("Cannot connect to Ollama")
            return """Ollama is not running. Please:
1. Install Ollama from https://ollama.ai
2. Run 'ollama serve'
3. Pull model: ollama pull mistral"""
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            return "Sorry, I encountered an error. Please try again."

    def get_conversation_history(self, user_id: str) -> list:
        """Get conversation history for a user"""
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        return self.conversation_history[user_id]

    def add_message(self, user_id: str, role: str, content: str):
        """Add message to conversation history"""
        from datetime import datetime
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        
        self.conversation_history[user_id].append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })

    def clear_conversation(self, user_id: str):
        """Clear conversation history"""
        if user_id in self.conversation_history:
            del self.conversation_history[user_id]
            logger.info(f"Conversation cleared for {user_id}")
