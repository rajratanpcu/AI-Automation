"""
Local Media Processing Service
Image OCR, PDF processing - all local, no APIs
"""

import os
import logging
from typing import Optional
from PIL import Image
import subprocess

logger = logging.getLogger(__name__)


class LocalMediaService:
    def __init__(self):
        self.upload_dir = "uploads"
        os.makedirs(self.upload_dir, exist_ok=True)
        self._check_tesseract()
        self._check_ffmpeg()

    def _check_tesseract(self):
        """Check if Tesseract OCR is installed"""
        try:
            result = subprocess.run(['tesseract', '--version'], capture_output=True)
            logger.info("✓ Tesseract OCR available")
        except FileNotFoundError:
            logger.warning("✗ Tesseract not found. For OCR: https://github.com/UB-Mannheim/tesseract/wiki")

    def _check_ffmpeg(self):
        """Check if FFmpeg is installed"""
        try:
            result = subprocess.run(['ffmpeg', '-version'], capture_output=True)
            logger.info("✓ FFmpeg available")
        except FileNotFoundError:
            logger.warning("✗ FFmpeg not found. For audio: https://ffmpeg.org/download.html")

    def process_image(self, image_path: str) -> tuple:
        """
        Process image and extract text
        
        Args:
            image_path: Path to image file
        
        Returns:
            Tuple of (processed_image_path, extracted_text)
        """
        try:
            # Optimize image
            img = Image.open(image_path)
            if img.width > 800:
                ratio = 800 / img.width
                new_height = int(img.height * ratio)
                img = img.resize((800, new_height), Image.Resampling.LANCZOS)
            
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            processed_path = image_path.replace('.', '_processed.')
            img.save(processed_path, 'JPEG', quality=85)
            logger.info(f"✓ Image processed: {processed_path}")
            
            # Extract text with Tesseract
            text = self._extract_text_ocr(processed_path)
            
            return processed_path, text
        except Exception as e:
            logger.error(f"Error processing image: {str(e)}")
            return image_path, ""

    def _extract_text_ocr(self, image_path: str) -> str:
        """Extract text from image using Tesseract"""
        try:
            import pytesseract
            text = pytesseract.image_to_string(image_path)
            logger.info(f"Extracted {len(text)} characters from image")
            return text
        except ImportError:
            logger.warning("pytesseract not installed")
            return ""
        except Exception as e:
            logger.error(f"OCR error: {str(e)}")
            return ""

    def process_audio(self, audio_path: str) -> Optional[str]:
        """
        Transcribe audio using local Whisper model
        
        Args:
            audio_path: Path to audio file
        
        Returns:
            Transcribed text
        """
        try:
            import whisper
            
            model_size = os.getenv('WHISPER_MODEL', 'base')
            logger.info(f"Loading Whisper {model_size} model...")
            
            model = whisper.load_model(model_size)
            result = model.transcribe(audio_path)
            
            text = result.get('text', '')
            logger.info(f"✓ Audio transcribed: {len(text)} characters")
            return text
        except ImportError:
            logger.error("Whisper not installed: pip install openai-whisper")
            return None
        except Exception as e:
            logger.error(f"Whisper error: {str(e)}")
            return None

    def save_uploaded_file(self, file_data: bytes, filename: str) -> str:
        """Save uploaded file"""
        filepath = os.path.join(self.upload_dir, filename)
        with open(filepath, 'wb') as f:
            f.write(file_data)
        logger.info(f"File saved: {filepath}")
        return filepath
