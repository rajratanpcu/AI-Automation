"""
Chat Service for handling conversation logic and LLM interactions
"""

import os
import logging
from typing import Optional, Dict
from datetime import datetime
from openai import OpenAI

logger = logging.getLogger(__name__)


class ChatService:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.model = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
        self.conversation_history = {}

    def get_conversation_history(self, user_id: str) -> list:
        """Get conversation history for a user"""
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        return self.conversation_history[user_id]

    def add_message(self, user_id: str, role: str, content: str):
        """Add message to conversation history"""
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        
        self.conversation_history[user_id].append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })

    def generate_response(self, user_id: str, user_message: str, context: Optional[str] = None) -> str:
        """
        Generate AI response to user message
        
        Args:
            user_id: Unique user identifier
            user_message: User's message
            context: Optional context (e.g., RAG results)
        
        Returns:
            AI-generated response
        """
        try:
            # Add user message to history
            self.add_message(user_id, "user", user_message)
            
            # Build system message
            system_message = """You are a helpful WhatsApp assistant. 
Be concise and friendly. Keep responses under 200 characters when possible for WhatsApp.
If you have context from documents, use it to provide accurate answers."""
            
            if context:
                system_message += f"\n\nContext from documents:\n{context}"
            
            # Prepare messages
            messages = [{"role": "system", "content": system_message}]
            messages.extend(self.get_conversation_history(user_id))
            
            # Get response from OpenAI
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=500,
                temperature=0.7
            )
            
            ai_message = response.choices[0].message.content
            
            # Add AI response to history
            self.add_message(user_id, "assistant", ai_message)
            
            logger.info(f"Response generated for user {user_id}")
            return ai_message
        except Exception as e:
            logger.error(f"Error generating response: {str(e)}")
            return "Sorry, I encountered an error. Please try again."

    def clear_conversation(self, user_id: str):
        """Clear conversation history for a user"""
        if user_id in self.conversation_history:
            del self.conversation_history[user_id]
            logger.info(f"Conversation cleared for user {user_id}")

    def get_context_aware_response(self, user_id: str, user_message: str, rag_result: Dict) -> str:
        """
        Generate response with RAG context
        
        Args:
            user_id: User identifier
            user_message: User message
            rag_result: Result from RAG query
        
        Returns:
            AI response with context
        """
        context = ""
        if rag_result['sources']:
            context = "Based on the documents:\n"
            for i, source in enumerate(rag_result['sources'][:2], 1):
                context += f"{i}. {source['content'][:200]}...\n"
        
        # If RAG has answer, use it
        if rag_result['answer'] and "No documents loaded" not in rag_result['answer']:
            # Use RAG answer but still generate with chat context
            context = rag_result['answer']
        
        return self.generate_response(user_id, user_message, context)

    def summarize_conversation(self, user_id: str) -> str:
        """Generate a summary of the conversation"""
        try:
            history = self.get_conversation_history(user_id)
            if not history:
                return "No conversation history."
            
            # Build conversation text
            conversation_text = "\n".join([
                f"{msg['role']}: {msg['content']}"
                for msg in history[-10:]  # Last 10 messages
            ])
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "Summarize the following conversation in 2-3 sentences."
                    },
                    {
                        "role": "user",
                        "content": conversation_text
                    }
                ],
                max_tokens=100
            )
            
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Error summarizing conversation: {str(e)}")
            return "Unable to summarize conversation."
