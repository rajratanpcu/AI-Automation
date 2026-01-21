"""
WhatsApp Service for handling incoming and outgoing messages
"""

import os
import logging
from typing import Optional, Dict, List
from twilio.rest import Client
from twilio.twiml.messaging_response import MessagingResponse

logger = logging.getLogger(__name__)


class WhatsAppService:
    def __init__(self):
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.phone_number = os.getenv('TWILIO_PHONE_NUMBER')
        self.client = Client(self.account_sid, self.auth_token)

    def send_message(self, to: str, body: str, media_url: Optional[str] = None) -> bool:
        """
        Send a WhatsApp message
        
        Args:
            to: Recipient phone number with country code (e.g., +1234567890)
            body: Message text
            media_url: Optional media URL (image, video, document)
        
        Returns:
            True if sent successfully, False otherwise
        """
        try:
            message = self.client.messages.create(
                from_=f"whatsapp:{self.phone_number}",
                to=f"whatsapp:{to}",
                body=body,
                media_url=[media_url] if media_url else None
            )
            logger.info(f"Message sent to {to}: {message.sid}")
            return True
        except Exception as e:
            logger.error(f"Failed to send message to {to}: {str(e)}")
            return False

    def send_media_message(self, to: str, body: str, media_urls: List[str]) -> bool:
        """
        Send WhatsApp message with multiple media attachments
        
        Args:
            to: Recipient phone number
            body: Message text
            media_urls: List of media URLs
        
        Returns:
            True if sent successfully, False otherwise
        """
        try:
            message = self.client.messages.create(
                from_=f"whatsapp:{self.phone_number}",
                to=f"whatsapp:{to}",
                body=body,
                media_url=media_urls
            )
            logger.info(f"Media message sent to {to}: {message.sid}")
            return True
        except Exception as e:
            logger.error(f"Failed to send media message to {to}: {str(e)}")
            return False

    def parse_incoming_message(self, data: Dict) -> Dict:
        """
        Parse incoming WhatsApp message from Twilio webhook
        
        Args:
            data: Request form data from Twilio
        
        Returns:
            Parsed message data
        """
        return {
            'from': data.get('From', '').replace('whatsapp:', ''),
            'to': data.get('To', '').replace('whatsapp:', ''),
            'body': data.get('Body', ''),
            'message_sid': data.get('MessageSid'),
            'media_count': int(data.get('NumMedia', 0)),
            'media_urls': [data.get(f'MediaUrl{i}') for i in range(int(data.get('NumMedia', 0)))],
            'media_types': [data.get(f'MediaContentType{i}') for i in range(int(data.get('NumMedia', 0)))],
            'timestamp': data.get('Timestamp')
        }

    def create_twiml_response(self, message: str = "") -> str:
        """
        Create TwiML response for WhatsApp
        
        Args:
            message: Message to send
        
        Returns:
            TwiML XML response
        """
        response = MessagingResponse()
        if message:
            response.message(message)
        return str(response)
