"""
Analysis Visualization Window
Displays statistical summaries and matplotlib charts.
"""

from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                               QTabWidget, QWidget, QScrollArea)
from PySide6.QtCore import Qt
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import styles
from analysis import MoodAnalyzer


class AnalysisWindow(QDialog):
    """Window to display mood analysis and visualizations."""
    
    def __init__(self, data_store, parent=None):
        super().__init__(parent)
        self.data_store = data_store
        self.setWindowTitle("Mood Analysis")
        self.setMinimumSize(1000, 700)
        self.setStyleSheet(styles.ANALYSIS_WINDOW_STYLE)
        
        self.init_ui()
    
    def init_ui(self):
        """Initialize the user interface."""
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("📊 Mood Analysis Dashboard")
        title.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
            color: #2C5282;
            margin: 10px;
        """)
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Load data
        df = self.data_store.load_data()
        
        if df.empty or len(df) == 0:
            self._show_no_data_message(layout)
        else:
            # Create tabbed interface for different time periods
            tabs = QTabWidget()
            
            # Create analyzer
            analyzer = MoodAnalyzer(df)
            
            # Add tabs for each time window
            tabs.addTab(self._create_analysis_tab(analyzer, 7), "Past 7 Days")
            tabs.addTab(self._create_analysis_tab(analyzer, 30), "Past 30 Days")
            tabs.addTab(self._create_analysis_tab(analyzer, 90), "Past 90 Days")
            
            layout.addWidget(tabs)
        
        self.setLayout(layout)
    
    def _show_no_data_message(self, layout):
        """Show a friendly message when no data exists."""
        message = QLabel("📝 No mood entries yet!\n\nStart tracking your moods to see insightful analysis and beautiful charts.")
        message.setStyleSheet("""
            font-size: 16px;
            color: #718096;
            padding: 40px;
        """)
        message.setAlignment(Qt.AlignCenter)
        layout.addWidget(message)
    
    def _create_analysis_tab(self, analyzer, days):
        """Create a tab with analysis for a specific time window."""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Get analysis results
        results = analyzer.analyze_time_window(days)
        
        if results['entry_count'] == 0:
            no_data = QLabel(f"No entries found in the past {days} days.")
            no_data.setStyleSheet("font-size: 14px; color: #718096; padding: 20px;")
            no_data.setAlignment(Qt.AlignCenter)
            layout.addWidget(no_data)
        else:
            # Statistical summary
            stats_label = self._create_stats_summary(results)
            layout.addWidget(stats_label)
            
            # Charts
            charts_widget = self._create_charts(analyzer, days, results)
            layout.addWidget(charts_widget)
        
        widget.setLayout(layout)
        return widget
    
    def _create_stats_summary(self, results):
        """Create a text summary of statistics."""
        summary_text = f"""
<b>📈 Summary Statistics</b><br>
<br>
<b>Total Entries:</b> {results['entry_count']}<br>
<b>Average Valence:</b> {results['avg_valence']:.2f} (emotional positivity)<br>
<b>Average Energy:</b> {results['avg_energy']:.2f} (activity level)<br>
<b>Emotional Stability:</b> {results['valence_variance']:.2f} (lower = more stable)<br>
<b>Most Frequent Mood:</b> {results['most_freq_mood']}<br>
<b>Most Common Category:</b> {results['most_freq_category']}<br>
<b>Mood Momentum:</b> {results['momentum']}<br>
        """.strip()
        
        label = QLabel(summary_text)
        label.setObjectName("statsLabel")
        label.setStyleSheet(styles.STATS_TEXT_STYLE)
        label.setWordWrap(True)
        label.setTextFormat(Qt.RichText)
        
        return label
    
    def _create_charts(self, analyzer, days, results):
        """Create matplotlib charts."""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Create figure with subplots
        fig = Figure(figsize=(10, 8))
        fig.patch.set_facecolor('#F7FAFC')
        
        # Configure matplotlib style
        plt.style.use('seaborn-v0_8-pastel')
        
        # 1. Bar chart - Category distribution
        ax1 = fig.add_subplot(3, 1, 1)
        if results['category_counts']:
            categories = list(results['category_counts'].keys())
            counts = list(results['category_counts'].values())
            bars = ax1.bar(categories, counts, color='#63B3ED', alpha=0.7, edgecolor='#2C5282')
            ax1.set_title('Mood Distribution by Category', fontsize=12, fontweight='bold', color='#2C5282')
            ax1.set_ylabel('Frequency', fontsize=10)
            ax1.tick_params(axis='x', rotation=45, labelsize=9)
            ax1.grid(axis='y', alpha=0.3)
        
        # 2. Line chart - Valence over time
        ax2 = fig.add_subplot(3, 1, 2)
        dates, valence_values = analyzer.get_valence_over_time(days)
        if dates:
            ax2.plot(dates, valence_values, marker='o', color='#9F7AEA', linewidth=2, markersize=5, alpha=0.7)
            ax2.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
            ax2.set_title('Valence Over Time', fontsize=12, fontweight='bold', color='#2C5282')
            ax2.set_ylabel('Valence', fontsize=10)
            ax2.set_xlabel('Date', fontsize=10)
            ax2.tick_params(axis='x', rotation=30, labelsize=8)
            ax2.grid(True, alpha=0.3)
        
        # 3. Scatter plot - Energy vs Valence
        ax3 = fig.add_subplot(3, 1, 3)
        energy_values, valence_values_scatter = analyzer.get_energy_valence_scatter(days)
        if energy_values:
            scatter = ax3.scatter(energy_values, valence_values_scatter, 
                                 c='#48BB78', s=100, alpha=0.6, edgecolors='#2F855A')
            ax3.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
            ax3.axvline(x=0, color='gray', linestyle='--', alpha=0.5)
            ax3.set_title('Energy vs Valence', fontsize=12, fontweight='bold', color='#2C5282')
            ax3.set_xlabel('Energy', fontsize=10)
            ax3.set_ylabel('Valence', fontsize=10)
            ax3.grid(True, alpha=0.3)
        
        fig.tight_layout(pad=2.0)
        
        # Embed in Qt
        canvas = FigureCanvas(fig)
        layout.addWidget(canvas)
        
        widget.setLayout(layout)
        return widget


def show_analysis(data_store, parent=None):
    """Helper function to show the analysis window."""
    window = AnalysisWindow(data_store, parent)
    window.exec()
