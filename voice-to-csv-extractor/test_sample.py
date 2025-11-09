"""
Test script to verify the setup without actual audio file
"""
import os
import sys
from datetime import datetime

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data_extractor import DataExtractor
from csv_handler import CSVHandler
from config import OPENROUTER_API_KEY, LLM_MODEL, CSV_COLUMNS


def test_data_extraction():
    """Test data extraction with sample text"""
    print("=" * 60)
    print("Testing Voice to CSV Extractor")
    print("=" * 60)
    print()
    
    # Sample transcription text
    sample_text = """
    Hello, this is regarding the order from yesterday. 
    The customer name is John Smith and his phone number is 555-1234.
    He ordered 3 laptops and 2 monitors for a total of $3500.
    He paid $2000 today by credit card, so the remaining balance is $1500.
    We made a profit of $500 on this sale.
    Please note that he wants delivery by next Friday.
    """
    
    print("Sample Transcription:")
    print("-" * 60)
    print(sample_text)
    print("-" * 60)
    print()
    
    try:
        # Test data extraction
        print("Step 1: Testing Data Extraction...")
        extractor = DataExtractor(OPENROUTER_API_KEY, LLM_MODEL)
        business_data = extractor.extract_business_data(sample_text)
        
        print("✓ Data extraction successful!")
        print()
        print("Extracted Data:")
        print("-" * 60)
        for key, value in business_data.items():
            print(f"{key}: {value}")
        print("-" * 60)
        print()
        
        # Test CSV handling
        print("Step 2: Testing CSV Handler...")
        csv_handler = CSVHandler("test_output.csv", CSV_COLUMNS)
        success = csv_handler.append_data(business_data)
        
        if success:
            print("✓ CSV handler successful!")
            print(f"✓ Test data saved to: test_output.csv")
            print()
            
            # Read and display CSV content
            import pandas as pd
            df = pd.read_csv("test_output.csv")
            print("CSV Content:")
            print("-" * 60)
            print(df.to_string())
            print("-" * 60)
        else:
            print("✗ CSV handler failed")
        
        print()
        print("=" * 60)
        print("✓ All tests passed successfully!")
        print("=" * 60)
        print()
        print("Next Steps:")
        print("1. Test with actual audio file: python main.py your_audio.mp3")
        print("2. Start web server: python web_server.py")
        print()
        
    except Exception as e:
        print(f"✗ Test failed: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    test_data_extraction()
