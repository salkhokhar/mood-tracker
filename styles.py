"""
Qt Stylesheet Definitions
Defines the serene, calming aesthetic for the application.
"""


MAIN_WINDOW_STYLE = """
QMainWindow {
    background-color: #E8F4F8;
}
"""


INPUT_PANEL_STYLE = """
QWidget#inputPanel {
    background-color: rgba(255, 255, 255, 0.85);
    border-radius: 20px;
    border: 2px solid rgba(173, 216, 230, 0.5);
}
"""


LABEL_STYLE = """
QLabel {
    color: #4A5568;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 14px;
    font-weight: 300;
    background: transparent;
}

QLabel#titleLabel {
    font-size: 28px;
    font-weight: 400;
    color: #2C5282;
    margin-bottom: 10px;
}

QLabel#subtitleLabel {
    font-size: 12px;
    color: #718096;
    font-style: italic;
}
"""


COMBO_BOX_STYLE = """
QComboBox {
    background-color: #FFFFFF;
    border: 2px solid #BEE3F8;
    border-radius: 10px;
    padding: 8px 12px;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13px;
    color: #2D3748;
    min-height: 30px;
}

QComboBox:hover {
    border: 2px solid #90CDF4;
    background-color: #F7FAFC;
}

QComboBox:focus {
    border: 2px solid #63B3ED;
}

QComboBox::drop-down {
    border: none;
    width: 30px;
}

QComboBox::down-arrow {
    image: none;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 6px solid #4299E1;
    margin-right: 8px;
}

QComboBox QAbstractItemView {
    background-color: #FFFFFF;
    border: 2px solid #90CDF4;
    border-radius: 8px;
    outline: none;
}

QComboBox QAbstractItemView::item {
    padding: 8px;
    color: #2D3748;
    background-color: transparent;
}

QComboBox QAbstractItemView::item:selected {
    background-color: #BEE3F8;
    color: #1A365D;
}

QComboBox QAbstractItemView::item:disabled {
    color: #718096;
    background-color: #EDF2F7;
    font-weight: bold;
}
"""


TEXT_EDIT_STYLE = """
QTextEdit {
    background-color: #FFFFFF;
    border: 2px solid #BEE3F8;
    border-radius: 10px;
    padding: 10px;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13px;
    color: #2D3748;
}

QTextEdit:hover {
    border: 2px solid #90CDF4;
}

QTextEdit:focus {
    border: 2px solid #63B3ED;
}
"""


BUTTON_STYLE = """
QPushButton {
    background-color: #63B3ED;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 24px;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 14px;
    font-weight: 500;
    min-width: 120px;
}

QPushButton:hover {
    background-color: #4299E1;
}

QPushButton:pressed {
    background-color: #3182CE;
}

QPushButton#analyzeButton {
    background-color: #9F7AEA;
}

QPushButton#analyzeButton:hover {
    background-color: #805AD5;
}

QPushButton#analyzeButton:pressed {
    background-color: #6B46C1;
}
"""


ANALYSIS_WINDOW_STYLE = """
QDialog {
    background-color: #F7FAFC;
}

QTabWidget::pane {
    border: 2px solid #E2E8F0;
    border-radius: 10px;
    background-color: white;
    padding: 10px;
}

QTabBar::tab {
    background-color: #E2E8F0;
    color: #4A5568;
    padding: 10px 20px;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
    margin-right: 2px;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 12px;
}

QTabBar::tab:selected {
    background-color: white;
    color: #2C5282;
    font-weight: 500;
}

QTabBar::tab:hover {
    background-color: #CBD5E0;
}
"""


STATS_TEXT_STYLE = """
QLabel#statsLabel {
    background-color: #EDF2F7;
    border-radius: 8px;
    padding: 15px;
    color: #2D3748;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13px;
    line-height: 1.6;
}
"""
