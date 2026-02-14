"""
Statistical Analysis Module
Pure statistical analysis using pandas - NO AI/ML
"""

import pandas as pd
from datetime import datetime, timedelta
from collections import Counter


class MoodAnalyzer:
    """Performs statistical analysis on mood data."""
    
    def __init__(self, dataframe):
        """
        Initialize analyzer with mood data.
        
        Args:
            dataframe: pandas DataFrame with mood entries
        """
        self.df = dataframe.copy() if not dataframe.empty else pd.DataFrame()
    
    def analyze_time_window(self, days):
        """
        Analyze mood data for a specific time window.
        
        Args:
            days: Number of days to analyze (7, 30, or 90)
        
        Returns:
            dict: Statistical analysis results
        """
        if self.df.empty:
            return self._empty_analysis()
        
        # Filter data for the time window
        cutoff_date = datetime.now() - timedelta(days=days)
        window_df = self.df[self.df['Timestamp'] >= cutoff_date]
        
        if window_df.empty:
            return self._empty_analysis()
        
        # Statistical calculations
        avg_valence = window_df['Valence'].mean()
        avg_energy = window_df['Energy'].mean()
        valence_variance = window_df['Valence'].var()
        
        # Most frequent mood and category
        most_freq_mood = window_df['Mood'].mode()
        most_freq_mood = most_freq_mood[0] if not most_freq_mood.empty else "N/A"
        
        most_freq_category = window_df['Category'].mode()
        most_freq_category = most_freq_category[0] if not most_freq_category.empty else "N/A"
        
        # Category distribution
        category_counts = window_df['Category'].value_counts().to_dict()
        
        # Mood momentum (compare to previous period)
        momentum = self._calculate_momentum(window_df, days)
        
        return {
            'days': days,
            'entry_count': len(window_df),
            'avg_valence': avg_valence,
            'avg_energy': avg_energy,
            'valence_variance': valence_variance,
            'most_freq_mood': most_freq_mood,
            'most_freq_category': most_freq_category,
            'category_counts': category_counts,
            'momentum': momentum,
            'data': window_df  # For charting
        }
    
    def _calculate_momentum(self, current_df, days):
        """
        Calculate mood momentum by comparing current period to previous period.
        
        Returns:
            str: Trend description (Improving, Declining, Stable)
        """
        if len(current_df) < 2:
            return "Insufficient data"
        
        cutoff_date = datetime.now() - timedelta(days=days)
        previous_cutoff = cutoff_date - timedelta(days=days)
        
        previous_df = self.df[
            (self.df['Timestamp'] >= previous_cutoff) & 
            (self.df['Timestamp'] < cutoff_date)
        ]
        
        if previous_df.empty:
            return "No previous data"
        
        current_avg = current_df['Valence'].mean()
        previous_avg = previous_df['Valence'].mean()
        
        diff = current_avg - previous_avg
        
        if abs(diff) < 0.3:
            return "Stable"
        elif diff > 0:
            return "Improving"
        else:
            return "Declining"
    
    def _empty_analysis(self):
        """Return empty analysis structure."""
        return {
            'days': 0,
            'entry_count': 0,
            'avg_valence': 0,
            'avg_energy': 0,
            'valence_variance': 0,
            'most_freq_mood': "N/A",
            'most_freq_category': "N/A",
            'category_counts': {},
            'momentum': "N/A",
            'data': pd.DataFrame()
        }
    
    def get_valence_over_time(self, days):
        """
        Get valence values over time for line chart.
        
        Returns:
            tuple: (dates, valence_values)
        """
        cutoff_date = datetime.now() - timedelta(days=days)
        window_df = self.df[self.df['Timestamp'] >= cutoff_date]
        
        if window_df.empty:
            return [], []
        
        # Sort by timestamp
        window_df = window_df.sort_values('Timestamp')
        
        return window_df['Timestamp'].tolist(), window_df['Valence'].tolist()
    
    def get_energy_valence_scatter(self, days):
        """
        Get energy and valence values for scatter plot.
        
        Returns:
            tuple: (energy_values, valence_values)
        """
        cutoff_date = datetime.now() - timedelta(days=days)
        window_df = self.df[self.df['Timestamp'] >= cutoff_date]
        
        if window_df.empty:
            return [], []
        
        return window_df['Energy'].tolist(), window_df['Valence'].tolist()
