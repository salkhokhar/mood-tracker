"""
Data Storage Module
Handles CSV persistence for mood entries.
"""

import csv
import os
from datetime import datetime
import pandas as pd


class MoodDataStore:
    """Manages CSV storage for mood tracking data."""
    
    def __init__(self, filename="mood_data.csv"):
        """Initialize the data store with a CSV file."""
        self.filename = filename
        self.columns = ["Timestamp", "Mood", "Category", "Valence", "Energy", "Note"]
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create CSV file with headers if it doesn't exist."""
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(self.columns)
    
    def save_entry(self, mood, category, valence, energy, note):
        """
        Save a new mood entry to the CSV file.
        
        Args:
            mood: The mood name
            category: The mood category
            valence: Valence score (-2 to +2)
            energy: Energy score (-2 to +2)
            note: User's written note
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            timestamp = datetime.now().isoformat()
            
            with open(self.filename, 'a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([timestamp, mood, category, valence, energy, note])
            
            return True
        except Exception as e:
            print(f"Error saving entry: {e}")
            return False
    
    def load_data(self):
        """
        Load all mood data from CSV.
        
        Returns:
            pandas.DataFrame: All mood entries with parsed timestamps
        """
        try:
            if not os.path.exists(self.filename):
                return pd.DataFrame(columns=self.columns)
            
            df = pd.read_csv(self.filename)
            
            # Return empty dataframe if no data rows
            if len(df) == 0:
                return pd.DataFrame(columns=self.columns)
            
            # Parse timestamps
            df['Timestamp'] = pd.to_datetime(df['Timestamp'])
            
            return df
        except Exception as e:
            print(f"Error loading data: {e}")
            return pd.DataFrame(columns=self.columns)
    
    def get_entry_count(self):
        """Get the total number of entries."""
        df = self.load_data()
        return len(df)
