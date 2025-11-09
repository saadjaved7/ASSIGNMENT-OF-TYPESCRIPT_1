"""
Main application for Voice to CSV Business Data Extractor
"""
import os
import sys
import logging
from datetime import datetime
from typing import Optional

# Import modules
from config import (
    OPENROUTER_API_KEY,
    LLM_MODEL,
    CSV_OUTPUT_FILE,
    CSV_COLUMNS,
    GOOGLE_SHEETS_ID,
    GOOGLE_CREDENTIALS_FILE,
    LOG_FILE,
    LOG_LEVEL
)
from transcriber import AudioTranscriber
from data_extractor import DataExtractor
from csv_handler import CSVHandler
from sheets_handler import SheetsHandler


# Setup logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class VoiceToCSVExtractor:
    """Main application class"""
    
    def __init__(self):
        """Initialize the application"""
        logger.info("Initializing Voice to CSV Extractor")
        
        # Validate API key
        if not OPENROUTER_API_KEY:
            logger.error("OPENROUTER_API_KEY not found in environment variables")
            raise ValueError("Missing OPENROUTER_API_KEY")
        
        # Initialize components
        self.transcriber = AudioTranscriber(OPENROUTER_API_KEY)
        self.data_extractor = DataExtractor(OPENROUTER_API_KEY, LLM_MODEL)
        self.csv_handler = CSVHandler(CSV_OUTPUT_FILE, CSV_COLUMNS)
        
        # Initialize Google Sheets (optional)
        self.sheets_handler = None
        if GOOGLE_SHEETS_ID and os.path.exists(GOOGLE_CREDENTIALS_FILE):
            self.sheets_handler = SheetsHandler(GOOGLE_CREDENTIALS_FILE, GOOGLE_SHEETS_ID)
            if self.sheets_handler.connect():
                self.sheets_handler.ensure_headers(CSV_COLUMNS)
                logger.info("Google Sheets integration enabled")
            else:
                logger.warning("Google Sheets integration failed, will use CSV only")
                self.sheets_handler = None
        else:
            logger.info("Google Sheets not configured, using CSV only")
    
    def process_audio_file(self, audio_file_path: str) -> bool:
        """
        Process a single audio file
        
        Args:
            audio_file_path: Path to the audio file
            
        Returns:
            True if successful, False otherwise
        """
        try:
            logger.info(f"Processing audio file: {audio_file_path}")
            
            # Step 1: Transcribe audio
            logger.info("Step 1: Transcribing audio...")
            transcription = self.transcriber.transcribe_audio(audio_file_path)
            
            if not transcription:
                logger.error("Transcription failed")
                return False
            
            logger.info(f"Transcription: {transcription[:200]}...")
            
            # Step 2: Extract business data
            logger.info("Step 2: Extracting business data...")
            business_data = self.data_extractor.extract_business_data(transcription)
            
            logger.info(f"Extracted data: {business_data}")
            
            # Step 3: Save to CSV
            logger.info("Step 3: Saving to CSV...")
            csv_success = self.csv_handler.append_data(business_data)
            
            if not csv_success:
                logger.error("Failed to save to CSV")
                return False
            
            logger.info(f"Data saved to CSV: {CSV_OUTPUT_FILE}")
            
            # Step 4: Save to Google Sheets (if enabled)
            if self.sheets_handler:
                logger.info("Step 4: Saving to Google Sheets...")
                sheets_success = self.sheets_handler.append_row(business_data, CSV_COLUMNS)
                
                if sheets_success:
                    logger.info("Data saved to Google Sheets")
                else:
                    logger.warning("Failed to save to Google Sheets, but CSV saved successfully")
            
            logger.info("Processing completed successfully!")
            return True
            
        except Exception as e:
            logger.error(f"Error processing audio file: {str(e)}")
            return False
    
    def process_directory(self, directory_path: str) -> int:
        """
        Process all audio files in a directory
        
        Args:
            directory_path: Path to directory containing audio files
            
        Returns:
            Number of files processed successfully
        """
        from config import SUPPORTED_AUDIO_FORMATS
        
        processed_count = 0
        
        try:
            # Get all audio files
            audio_files = [
                f for f in os.listdir(directory_path)
                if os.path.splitext(f)[1].lower() in SUPPORTED_AUDIO_FORMATS
            ]
            
            logger.info(f"Found {len(audio_files)} audio files in {directory_path}")
            
            for audio_file in audio_files:
                audio_path = os.path.join(directory_path, audio_file)
                logger.info(f"\nProcessing: {audio_file}")
                
                if self.process_audio_file(audio_path):
                    processed_count += 1
                    logger.info(f"✓ Successfully processed: {audio_file}")
                else:
                    logger.error(f"✗ Failed to process: {audio_file}")
            
            logger.info(f"\nProcessed {processed_count}/{len(audio_files)} files successfully")
            return processed_count
            
        except Exception as e:
            logger.error(f"Error processing directory: {str(e)}")
            return processed_count


def main():
    """Main entry point"""
    print("=" * 60)
    print("Voice to CSV Business Data Extractor")
    print("=" * 60)
    print()
    
    try:
        # Initialize application
        app = VoiceToCSVExtractor()
        
        # Check command line arguments
        if len(sys.argv) < 2:
            print("Usage:")
            print("  python main.py <audio_file_path>")
            print("  python main.py <directory_path>")
            print()
            print("Example:")
            print("  python main.py voice_message.mp3")
            print("  python main.py ./audio_files/")
            sys.exit(1)
        
        input_path = sys.argv[1]
        
        # Check if input is file or directory
        if os.path.isfile(input_path):
            # Process single file
            success = app.process_audio_file(input_path)
            if success:
                print(f"\n✓ Successfully processed: {input_path}")
                print(f"✓ Data saved to: {CSV_OUTPUT_FILE}")
            else:
                print(f"\n✗ Failed to process: {input_path}")
                sys.exit(1)
        
        elif os.path.isdir(input_path):
            # Process directory
            count = app.process_directory(input_path)
            print(f"\n✓ Successfully processed {count} files")
            print(f"✓ Data saved to: {CSV_OUTPUT_FILE}")
        
        else:
            print(f"Error: {input_path} is not a valid file or directory")
            sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
        sys.exit(0)
    
    except Exception as e:
        logger.error(f"Application error: {str(e)}")
        print(f"\nError: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
