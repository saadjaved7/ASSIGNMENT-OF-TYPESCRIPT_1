"""
Configuration file for Voice to CSV Extractor
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# Model Configuration
WHISPER_MODEL = "openai/whisper-1"  # Whisper model via OpenRouter
LLM_MODEL = "openai/gpt-4o-mini"  # Cost-effective model for data extraction

# Google Sheets Configuration
GOOGLE_SHEETS_ID = os.getenv('GOOGLE_SHEETS_ID')
GOOGLE_CREDENTIALS_FILE = os.getenv('GOOGLE_CREDENTIALS_FILE', 'credentials.json')

# CSV Configuration
CSV_OUTPUT_FILE = "business_data.csv"
CSV_COLUMNS = [
    "Date",
    "Customer_Name",
    "Phone_Number",
    "Items_Products",
    "Payment_Received",
    "Remaining_Balance",
    "Total_Amount",
    "Profit",
    "Loss",
    "Payment_Method",
    "Notes",
    "Entry_Time"
]

# Audio Configuration
SUPPORTED_AUDIO_FORMATS = ['.mp3', '.mp4', '.mpeg', '.mpga', '.m4a', '.wav', '.webm']
MAX_AUDIO_SIZE_MB = 25

# Logging Configuration
LOG_FILE = "app.log"
LOG_LEVEL = "INFO"
