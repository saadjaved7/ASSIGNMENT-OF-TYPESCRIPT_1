"""
CSV file handling module
"""
import os
import csv
import logging
from datetime import datetime
from typing import Dict, List
import pandas as pd

logger = logging.getLogger(__name__)


class CSVHandler:
    """Handles CSV file operations for business data"""
    
    def __init__(self, csv_file: str, columns: List[str]):
        """
        Initialize CSV handler
        
        Args:
            csv_file: Path to CSV file
            columns: List of column names
        """
        self.csv_file = csv_file
        self.columns = columns
        self._ensure_csv_exists()
    
    def _ensure_csv_exists(self):
        """Create CSV file with headers if it doesn't exist"""
        if not os.path.exists(self.csv_file):
            logger.info(f"Creating new CSV file: {self.csv_file}")
            df = pd.DataFrame(columns=self.columns)
            df.to_csv(self.csv_file, index=False)
    
    def append_data(self, data: Dict) -> bool:
        """
        Append data to CSV file
        
        Args:
            data: Dictionary with business data
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Add entry timestamp
            data['Entry_Time'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            # Ensure all columns are present
            row_data = {}
            for col in self.columns:
                row_data[col] = data.get(col, "")
            
            # Read existing data
            df = pd.read_csv(self.csv_file)
            
            # Append new row
            new_row = pd.DataFrame([row_data])
            df = pd.concat([df, new_row], ignore_index=True)
            
            # Save to CSV
            df.to_csv(self.csv_file, index=False)
            
            logger.info(f"Data appended to CSV: {self.csv_file}")
            return True
            
        except Exception as e:
            logger.error(f"Error appending data to CSV: {str(e)}")
            return False
    
    def read_all_data(self) -> pd.DataFrame:
        """
        Read all data from CSV
        
        Returns:
            DataFrame with all data
        """
        try:
            return pd.read_csv(self.csv_file)
        except Exception as e:
            logger.error(f"Error reading CSV: {str(e)}")
            return pd.DataFrame(columns=self.columns)
    
    def get_row_count(self) -> int:
        """Get number of rows in CSV (excluding header)"""
        try:
            df = pd.read_csv(self.csv_file)
            return len(df)
        except Exception as e:
            logger.error(f"Error counting rows: {str(e)}")
            return 0
