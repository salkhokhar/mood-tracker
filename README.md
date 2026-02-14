# 🌿 Mood Tracker

A beautiful, serene desktop application for tracking and analyzing your emotional journey.

## ✨ Features

- **Beautiful UI**: Serene 2D art style with soft pastel colors and calming design
- **Easy Mood Tracking**: 80+ moods organized by category (Joy, Peace, Love, Confidence, etc.)
- **Statistical Analysis**: Pure statistical insights without AI
  - Average valence and energy levels
  - Emotional stability metrics
  - Mood momentum tracking
  - Frequency analysis
- **Visual Charts**: View your mood patterns through:
  - Category distribution bar charts
  - Valence over time line graphs
  - Energy vs Valence scatter plots
- **Multiple Time Windows**: Analyze your moods over 7, 30, or 90 days
- **CSV Storage**: Simple, portable data storage

## 🚀 How to Run

### Option 1: Run with Python

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**:
   ```bash
   python mood_tracker.py
   ```

### Option 2: Build Standalone .exe

1. **Install PyInstaller**:
   ```bash
   pip install pyinstaller
   ```

2. **Build the executable**:
   ```bash
   pyinstaller --onefile --windowed --name "MoodTracker" mood_tracker.py
   ```

   **If you have a background.png file**, include it:
   ```bash
   pyinstaller --onefile --windowed --name "MoodTracker" --add-data "background.png;." mood_tracker.py
   ```

3. **Find your .exe**:
   - The executable will be in the `dist` folder
   - Double-click `MoodTracker.exe` to run
   - No Python installation required!

## 📖 How to Use

1. **Track Your Mood**:
   - Select how you're feeling from the dropdown
   - Optionally write notes about your thoughts
   - Click "Save Entry"

2. **View Analysis**:
   - Click "Analyze" to see your mood patterns
   - Browse different time periods (7/30/90 days)
   - View statistical summaries and visual charts

3. **Data Storage**:
   - All data is saved in `mood_data.csv` in the same folder
   - You can backup this file to preserve your mood history

## 🎨 Technology

- **GUI**: PySide6 (Qt for Python)
- **Analysis**: pandas (statistical computations only, no AI/ML)
- **Visualizations**: matplotlib
- **Data**: CSV file format

## 📊 Analysis Details

All analysis is **purely statistical** using:
- **Mean** for averages
- **Variance** for emotional stability
- **Mode** for most frequent moods
- **Rolling comparison** for momentum trends
- **Groupby** for category analysis

No machine learning or AI is used.

## 🐛 Troubleshooting

**Issue: "No module named 'PySide6'"**
- Solution: Run `pip install -r requirements.txt`

**Issue: Charts not displaying**
- Solution: Make sure matplotlib is installed: `pip install matplotlib`

**Issue: Background image missing**
- The app will work fine without a background image, just with a solid color
- You can add your own `background.png` to the app folder for a custom background

## 📝 Notes

- First run will create an empty `mood_data.csv` file
- Data persists between sessions
- The app handles empty datasets gracefully
- All timestamps are stored in ISO format for accuracy

---

**Enjoy tracking your emotional journey! 🌸**
