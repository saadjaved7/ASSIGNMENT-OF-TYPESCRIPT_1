"""
Google Sheets integration module
"""
import logging
from typing import Dict, List, Optional
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

logger = logging.getLogger(__name__)


class SheetsHandler:
    """Handles Google Sheets operations"""
    
    def __init__(self, credentials_file: str, spreadsheet_id: str):
        """
        Initialize Google Sheets handler
        
        Args:
            credentials_file: Path to Google service account credentials JSON
            spreadsheet_id: Google Sheets spreadsheet ID
        """
        self.credentials_file = credentials_file
        self.spreadsheet_id = spreadsheet_id
        self.client = None
        self.spreadsheet = None
        self.worksheet = None
    
    def connect(self) -> bool:
        """
        Connect to Google Sheets
        
        Returns:
            True if successful, False otherwise
        """
        try:
            # Define the scope
            scope = [
                'https://spreadsheets.google.com/feeds',
                'https://www.googleapis.com/auth/drive'
            ]
            
            # Authenticate
            creds = Credentials.from_service_account_file(
                self.credentials_file,
                scopes=scope
            )
            
            self.client = gspread.authorize(creds)
            
            # Open the spreadsheet
            self.spreadsheet = self.client.open_by_key(self.spreadsheet_id)
            
            # Get the first worksheet
            self.worksheet = self.spreadsheet.sheet1
            
            logger.info(f"Connected to Google Sheets: {self.spreadsheet.title}")
            return True
            
        except FileNotFoundError:
            logger.error(f"Credentials file not found: {self.credentials_file}")
            return False
        except Exception as e:
            logger.error(f"Error connecting to Google Sheets: {str(e)}")
            return False
    
    def append_row(self, data: Dict, columns: List[str]) -> bool:
        """
        Append a row to the spreadsheet
        
        Args:
            data: Dictionary with data to append
            columns: List of column names in order
            
        Returns:
            True if successful, False otherwise
        """
        try:
            if not self.worksheet:
                logger.error("Not connected to Google Sheets")
                return False
            
            # Add entry timestamp
            data['Entry_Time'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            # Prepare row data in correct order
            row_data = [data.get(col, "") for col in columns]
            
            # Append the row
            self.worksheet.append_row(row_data)
            
            logger.info("Data appended to Google Sheets")
            return True
            
        except Exception as e:
            logger.error(f"Error appending row to Google Sheets: {str(e)}")
            return False
    
    def ensure_headers(self, columns: List[str]) -> bool:
        """
        Ensure the spreadsheet has the correct headers
        
        Args:
            columns: List of column names
            
        Returns:
            True if successful, False otherwise
        """
        try:
            if not self.worksheet:
                logger.error("Not connected to Google Sheets")
                return False
            
            # Check if first row exists
            first_row = self.worksheet.row_values(1)
            
            if not first_row or first_row != columns:
                # Update headers
                self.worksheet.update('A1', [columns])
                logger.info("Headers updated in Google Sheets")
            
            return True
            
        except Exception as e:
            logger.error(f"Error ensuring headers: {str(e)}")
            return False
    
    def get_all_records(self) -> List[Dict]:
        """
        Get all records from the spreadsheet
        
        Returns:
            List of dictionaries with all records
        """
        try:
            if not self.worksheet:
                logger.error("Not connected to Google Sheets")
                return []
            
            return self.worksheet.get_all_records()
            
        except Exception as e:
            logger.error(f"Error getting records: {str(e)}")
            return []
