"""
Data extraction module using LLM to extract structured business data
"""
import json
import logging
import requests
from typing import Dict, Optional

logger = logging.getLogger(__name__)


class DataExtractor:
    """Extracts structured business data from transcribed text using LLM"""
    
    def __init__(self, api_key: str, model: str = "openai/gpt-4o-mini"):
        """
        Initialize the data extractor
        
        Args:
            api_key: OpenRouter API key
            model: Model to use for extraction
        """
        self.api_key = api_key
        self.base_url = "https://openrouter.ai/api/v1"
        self.model = model
    
    def extract_business_data(self, transcription: str) -> Dict:
        """
        Extract structured business data from transcription
        
        Args:
            transcription: Transcribed text from audio
            
        Returns:
            Dictionary with extracted business data
        """
        try:
            logger.info("Extracting business data from transcription")
            
            # Create the extraction prompt
            prompt = self._create_extraction_prompt(transcription)
            
            # Prepare the API request
            url = f"{self.base_url}/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://github.com/voice-to-csv",
                "X-Title": "Voice to CSV Extractor"
            }
            
            data = {
                "model": self.model,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are a data extraction specialist. Extract business transaction information accurately and return valid JSON. If information is not found, use empty string or null."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0.1,
                "max_tokens": 1000
            }
            
            # Call the LLM
            response = requests.post(url, headers=headers, json=data, timeout=60)
            
            if response.status_code != 200:
                logger.error(f"API request failed: {response.status_code} - {response.text}")
                return self._get_empty_data_structure()
            
            # Parse the response
            result = response.json()
            response_text = result['choices'][0]['message']['content']
            logger.debug(f"LLM Response: {response_text}")
            
            # Extract JSON from response
            business_data = self._parse_json_response(response_text)
            
            logger.info("Data extraction successful")
            return business_data
            
        except Exception as e:
            logger.error(f"Error during data extraction: {str(e)}")
            return self._get_empty_data_structure()
    
    def _create_extraction_prompt(self, transcription: str) -> str:
        """Create the prompt for data extraction"""
        return f"""
Extract business transaction information from the following transcription.

TRANSCRIPTION:
{transcription}

REQUIRED FIELDS TO EXTRACT:
1. Date - Transaction or conversation date (format: YYYY-MM-DD or any date mentioned)
2. Customer_Name - Name of the customer or client
3. Phone_Number - Phone number if mentioned
4. Items_Products - List of items or products discussed/sold
5. Payment_Received - Amount of payment received
6. Remaining_Balance - Outstanding balance or amount due
7. Total_Amount - Total transaction amount
8. Profit - Profit amount if mentioned
9. Loss - Loss amount if mentioned
10. Payment_Method - Method of payment (cash, card, bank transfer, etc.)
11. Notes - Any additional important notes or context

IMPORTANT INSTRUCTIONS:
- If a field is not found in the transcription, leave it as an empty string ""
- For numeric fields (amounts), extract only the number without currency symbols
- For dates, use YYYY-MM-DD format if possible, otherwise use the format mentioned
- Be accurate and extract only information that is clearly stated
- Do not make assumptions or infer information not present in the text

Return ONLY a valid JSON object with this exact structure:
{{
    "Date": "",
    "Customer_Name": "",
    "Phone_Number": "",
    "Items_Products": "",
    "Payment_Received": "",
    "Remaining_Balance": "",
    "Total_Amount": "",
    "Profit": "",
    "Loss": "",
    "Payment_Method": "",
    "Notes": ""
}}
"""
    
    def _parse_json_response(self, response_text: str) -> Dict:
        """Parse JSON from LLM response"""
        try:
            # Remove markdown code blocks if present
            if "```json" in response_text:
                response_text = response_text.split("```json")[1].split("```")[0]
            elif "```" in response_text:
                response_text = response_text.split("```")[1].split("```")[0]
            
            # Parse JSON
            data = json.loads(response_text.strip())
            
            # Ensure all required fields exist
            required_fields = [
                "Date", "Customer_Name", "Phone_Number", "Items_Products",
                "Payment_Received", "Remaining_Balance", "Total_Amount",
                "Profit", "Loss", "Payment_Method", "Notes"
            ]
            
            for field in required_fields:
                if field not in data:
                    data[field] = ""
            
            return data
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON parsing error: {e}")
            logger.error(f"Response text: {response_text}")
            return self._get_empty_data_structure()
    
    def _get_empty_data_structure(self) -> Dict:
        """Return empty data structure"""
        return {
            "Date": "",
            "Customer_Name": "",
            "Phone_Number": "",
            "Items_Products": "",
            "Payment_Received": "",
            "Remaining_Balance": "",
            "Total_Amount": "",
            "Profit": "",
            "Loss": "",
            "Payment_Method": "",
            "Notes": ""
        }
