"""
Media Service for handling images, PDFs, and voice messages
"""

import os
import logging
import requests
from typing import Optional, Tuple
from PIL import Image
import io

logger = logging.getLogger(__name__)


class MediaService:
    def __init__(self):
        self.upload_dir = "uploads"
        os.makedirs(self.upload_dir, exist_ok=True)

    def download_media(self, media_url: str, media_type: str) -> Optional[str]:
        """
        Download media from WhatsApp
        
        Args:
            media_url: URL of the media
            media_type: Type of media (image/jpeg, application/pdf, etc.)
        
        Returns:
            Path to downloaded file or None
        """
        try:
            response = requests.get(media_url)
            response.raise_for_status()
            
            # Determine file extension
            extension = self._get_extension(media_type)
            filename = f"{os.urandom(8).hex()}.{extension}"
            filepath = os.path.join(self.upload_dir, filename)
            
            # Save file
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            logger.info(f"Media downloaded: {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Error downloading media: {str(e)}")
            return None

    def process_image(self, image_path: str, max_width: int = 800) -> Optional[str]:
        """
        Process and optimize image
        
        Args:
            image_path: Path to image file
            max_width: Maximum width for resizing
        
        Returns:
            Path to processed image or None
        """
        try:
            img = Image.open(image_path)
            
            # Resize if needed
            if img.width > max_width:
                ratio = max_width / img.width
                new_height = int(img.height * ratio)
                img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
            
            # Convert to RGB if needed
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Save processed image
            processed_path = image_path.replace('.', '_processed.')
            img.save(processed_path, 'JPEG', quality=85)
            
            logger.info(f"Image processed: {processed_path}")
            return processed_path
        except Exception as e:
            logger.error(f"Error processing image: {str(e)}")
            return None

    def extract_text_from_image(self, image_path: str) -> str:
        """
        Extract text from image using OCR
        
        Args:
            image_path: Path to image file
        
        Returns:
            Extracted text
        """
        try:
            # Optional: Install pytesseract and tesseract-ocr for better OCR
            # For now, return placeholder
            logger.info(f"OCR would be performed on: {image_path}")
            return "Image text extraction requires additional OCR setup"
        except Exception as e:
            logger.error(f"Error extracting text from image: {str(e)}")
            return ""

    def analyze_image(self, image_path: str) -> str:
        """
        Analyze image using OpenAI Vision API
        
        Args:
            image_path: Path to image file
        
        Returns:
            Analysis result
        """
        try:
            from openai import OpenAI
            
            client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
            
            with open(image_path, 'rb') as img_file:
                image_data = img_file.read()
            
            import base64
            base64_image = base64.b64encode(image_data).decode('utf-8')
            
            response = client.chat.completions.create(
                model="gpt-4-vision-preview",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                }
                            },
                            {
                                "type": "text",
                                "text": "Analyze this image and provide a detailed description."
                            }
                        ]
                    }
                ],
                max_tokens=1024
            )
            
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Error analyzing image: {str(e)}")
            return "Unable to analyze image at this moment."

    def process_audio(self, audio_path: str) -> Optional[str]:
        """
        Process audio file and convert to text using Whisper API
        
        Args:
            audio_path: Path to audio file
        
        Returns:
            Transcribed text or None
        """
        try:
            from openai import OpenAI
            
            client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
            
            with open(audio_path, 'rb') as audio_file:
                transcript = client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file
                )
            
            logger.info(f"Audio transcribed successfully")
            return transcript.text
        except Exception as e:
            logger.error(f"Error processing audio: {str(e)}")
            return None

    def _get_extension(self, media_type: str) -> str:
        """Get file extension from media type"""
        extensions = {
            'image/jpeg': 'jpg',
            'image/png': 'png',
            'image/gif': 'gif',
            'application/pdf': 'pdf',
            'audio/mpeg': 'mp3',
            'audio/ogg': 'ogg',
            'audio/wav': 'wav',
            'video/mp4': 'mp4',
        }
        return extensions.get(media_type, 'bin')

    def cleanup_old_files(self, days: int = 7):
        """Clean up old uploaded files"""
        import time
        
        try:
            now = time.time()
            for filename in os.listdir(self.upload_dir):
                filepath = os.path.join(self.upload_dir, filename)
                if os.path.isfile(filepath):
                    if os.stat(filepath).st_mtime < now - days * 86400:
                        os.remove(filepath)
                        logger.info(f"Deleted old file: {filename}")
        except Exception as e:
            logger.error(f"Error cleaning up files: {str(e)}")
