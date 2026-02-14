"""
Mood Tracker - Main Application
A serene desktop application for tracking and analyzing moods.
"""

import sys
import os
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QLabel, QComboBox, QTextEdit, 
                               QPushButton, QMessageBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPalette, QColor, QPixmap, QPainter

import styles
from mood_data import moods, get_moods_by_category
from data_storage import MoodDataStore
from analysis_window import show_analysis


def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


class MoodTrackerApp(QMainWindow):
    """Main application window for mood tracking."""
    
    def __init__(self):
        super().__init__()
        self.data_store = MoodDataStore()
        self.init_ui()
    
    def init_ui(self):
        """Initialize the user interface."""
        self.setWindowTitle("Mood Tracker")
        self.setGeometry(100, 100, 800, 600)
        
        # Set background color as fallback
        self.setStyleSheet(styles.MAIN_WINDOW_STYLE)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setAlignment(Qt.AlignCenter)
        
        # Create input panel (semi-transparent overlay)
        input_panel = QWidget()
        input_panel.setObjectName("inputPanel")
        input_panel.setStyleSheet(styles.INPUT_PANEL_STYLE)
        input_panel.setMaximumWidth(500)
        
        panel_layout = QVBoxLayout(input_panel)
        panel_layout.setSpacing(20)
        panel_layout.setContentsMargins(30, 30, 30, 30)
        
        # Title
        title_label = QLabel("🌿 Mood Tracker")
        title_label.setObjectName("titleLabel")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet(styles.LABEL_STYLE)
        panel_layout.addWidget(title_label)
        
        # Subtitle
        subtitle_label = QLabel("Track your emotional journey")
        subtitle_label.setObjectName("subtitleLabel")
        subtitle_label.setAlignment(Qt.AlignCenter)
        subtitle_label.setStyleSheet(styles.LABEL_STYLE)
        panel_layout.addWidget(subtitle_label)
        
        # Spacing
        panel_layout.addSpacing(10)
        
        # Mood selection label
        mood_label = QLabel("How are you feeling?")
        mood_label.setStyleSheet(styles.LABEL_STYLE)
        panel_layout.addWidget(mood_label)
        
        # Mood dropdown (grouped by category)
        self.mood_combo = QComboBox()
        self.mood_combo.setStyleSheet(styles.COMBO_BOX_STYLE)
        self._populate_mood_dropdown()
        panel_layout.addWidget(self.mood_combo)
        
        # Note label
        note_label = QLabel("What's on your mind? (optional)")
        note_label.setStyleSheet(styles.LABEL_STYLE)
        panel_layout.addWidget(note_label)
        
        # Note text box
        self.note_text = QTextEdit()
        self.note_text.setStyleSheet(styles.TEXT_EDIT_STYLE)
        self.note_text.setPlaceholderText("Write your thoughts here...")
        self.note_text.setMaximumHeight(120)
        panel_layout.addWidget(self.note_text)
        
        # Buttons
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        
        save_button = QPushButton("Save Entry")
        save_button.setStyleSheet(styles.BUTTON_STYLE)
        save_button.clicked.connect(self.save_entry)
        button_layout.addWidget(save_button)
        
        analyze_button = QPushButton("Analyze")
        analyze_button.setObjectName("analyzeButton")
        analyze_button.setStyleSheet(styles.BUTTON_STYLE)
        analyze_button.clicked.connect(self.show_analysis)
        button_layout.addWidget(analyze_button)
        
        panel_layout.addLayout(button_layout)
        
        # Add panel to main layout
        main_layout.addWidget(input_panel)
    
    def _populate_mood_dropdown(self):
        """Populate the mood dropdown with moods grouped by category."""
        moods_by_category = get_moods_by_category()
        
        # Sort categories for consistent display
        sorted_categories = sorted(moods_by_category.keys())
        
        for category in sorted_categories:
            # Add category header with a clearer look
            header_text = f" {category.upper()} "
            self.mood_combo.addItem(header_text)
            
            # Disable the header
            model = self.mood_combo.model()
            last_index = self.mood_combo.count() - 1
            item = model.item(last_index)
            item.setEnabled(False)
            item.setData(Qt.AlignCenter, Qt.TextAlignmentRole)
            
            # Add moods in this category
            for mood in moods_by_category[category]:
                self.mood_combo.addItem(f"   {mood}")
        
        # Increase the max number of visible items to avoid excessive scrolling
        self.mood_combo.setMaxVisibleItems(15)
        
        # Select first actual mood (index 1)
        self.mood_combo.setCurrentIndex(1)
    
    def save_entry(self):
        """Save the current mood entry."""
        # Get selected mood (remove leading spaces from indentation)
        selected_text = self.mood_combo.currentText().strip()
        
        # Skip if a category header is somehow selected (though they are disabled)
        if selected_text.isupper() and len(selected_text) > 0:
            QMessageBox.warning(self, "Invalid Selection", 
                              "Please select a mood, not a category header.")
            return
        
        # Get mood data
        mood_name = selected_text
        # Fallback check: sometimes capitalization might differ if manually edited
        found_mood = None
        for m in moods:
            if m.lower() == mood_name.lower():
                found_mood = m
                break
        
        if not found_mood:
            QMessageBox.warning(self, "Error", 
                              f"Mood '{mood_name}' not found in database.")
            return
        
        mood_name = found_mood
        mood_data = moods[mood_name]
        category = mood_data["category"]
        valence = mood_data["valence"]
        energy = mood_data["energy"]
        note = self.note_text.toPlainText()
        
        # Save to CSV
        success = self.data_store.save_entry(mood_name, category, valence, energy, note)
        
        if success:
            # Show success message
            QMessageBox.information(self, "Saved", 
                                  f"Your mood '{mood_name}' has been saved! 🌟")
            
            # Clear the note field
            self.note_text.clear()
            
            # Optionally reset to first mood
            self.mood_combo.setCurrentIndex(1)
        else:
            QMessageBox.critical(self, "Error", 
                               "Failed to save entry. Please try again.")
    
    def show_analysis(self):
        """Show the analysis window."""
        show_analysis(self.data_store, self)
    
    def paintEvent(self, event):
        """Custom paint event to draw background image if it exists."""
        super().paintEvent(event)
        
        # Try to load background image
        bg_path = resource_path("image.png")
        if os.path.exists(bg_path):
            painter = QPainter(self)
            pixmap = QPixmap(bg_path)
            
            # Scale to window size while maintaining aspect ratio
            scaled_pixmap = pixmap.scaled(self.size(), Qt.KeepAspectRatioByExpanding, 
                                         Qt.SmoothTransformation)
            
            # Center the image
            x = (self.width() - scaled_pixmap.width()) // 2
            y = (self.height() - scaled_pixmap.height()) // 2
            
            painter.drawPixmap(x, y, scaled_pixmap)


def main():
    """Main entry point for the application."""
    app = QApplication(sys.argv)
    
    # Set application-wide font
    app.setFont(app.font("QApplication"))
    
    window = MoodTrackerApp()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
