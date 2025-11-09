"""
Audio transcription module using Whisper via OpenRouter
"""
import os
import requests
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class AudioTranscriber:
    """Handles audio transcription using Whisper API via OpenRouter"""
    
    def __init__(self, api_key: str):
        """
        Initialize the transcriber
        
        Args:
            api_key: OpenRouter API key
        """
        self.api_key = api_key
        self.base_url = "https://api.openai.com/v1"  # Use OpenAI endpoint for Whisper
        
    def transcribe_audio(self, audio_file_path: str, language: str = "en") -> Optional[str]:
        """
        Transcribe audio file to text using Whisper
        
        Args:
            audio_file_path: Path to the audio file
            language: Language code (default: "en")
            
        Returns:
            Transcribed text or None if error occurs
        """
        try:
            # Check if file exists
            if not os.path.exists(audio_file_path):
                logger.error(f"Audio file not found: {audio_file_path}")
                return None
            
            # Check file size
            file_size_mb = os.path.getsize(audio_file_path) / (1024 * 1024)
            if file_size_mb > 25:
                logger.error(f"Audio file too large: {file_size_mb:.2f}MB (max 25MB)")
                return None
            
            logger.info(f"Transcribing audio file: {audio_file_path}")
            
            # Prepare the request
            url = f"{self.base_url}/audio/transcriptions"
            headers = {
                "Authorization": f"Bearer {self.api_key}"
            }
            
            # Open and send the audio file
            with open(audio_file_path, 'rb') as audio_file:
                files = {
                    'file': (os.path.basename(audio_file_path), audio_file, 'audio/mpeg')
                }
                data = {
                    'model': 'whisper-1',
                    'language': language,
                    'response_format': 'text',
                    'prompt': 'Business conversation about sales, customers, payments, and transactions.'
                }
                
                response = requests.post(url, headers=headers, files=files, data=data, timeout=60)
            
            # Check response
            if response.status_code == 200:
                transcription = response.text
                logger.info(f"Transcription successful: {len(transcription)} characters")
                return transcription
            else:
                logger.error(f"Transcription failed: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            logger.error(f"Error during transcription: {str(e)}")
            return None
    
    def transcribe_audio_openrouter(self, audio_file_path: str) -> Optional[str]:
        """
        Alternative method using OpenRouter's audio endpoint (if available)
        
        Args:
            audio_file_path: Path to the audio file
            
        Returns:
            Transcribed text or None if error occurs
        """
        try:
            logger.info(f"Transcribing via OpenRouter: {audio_file_path}")
            
            url = "https://openrouter.ai/api/v1/audio/transcriptions"
            headers = {
                "Authorization": f"Bearer {self.api_key}"
            }
            
            with open(audio_file_path, 'rb') as audio_file:
                files = {
                    'file': (os.path.basename(audio_file_path), audio_file)
                }
                data = {
                    'model': 'whisper-1'
                }
                
                response = requests.post(url, headers=headers, files=files, data=data, timeout=60)
            
            if response.status_code == 200:
                result = response.json()
                return result.get('text', '')
            else:
                logger.warning(f"OpenRouter transcription not available, falling back to OpenAI")
                return self.transcribe_audio(audio_file_path)
                
        except Exception as e:
            logger.warning(f"OpenRouter method failed, using fallback: {str(e)}")
            return self.transcribe_audio(audio_file_path)
