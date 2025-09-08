from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFrame
from PySide6.QtCore import Qt, Signal, QRect

class OverlayWindow(QWidget):
    region_selected = Signal(QRect)

    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setMouseTracking(True)

        self.selection_rect = QRect()
        self.start_point = None

        self.init_ui()

    def init_ui(self):
        self.setLayout(QVBoxLayout())
        self.setFixedSize(800, 600)  # Set a default size for the overlay

        self.label = QLabel("Select a region", self)
        self.label.setStyleSheet("color: white;")
        self.layout().addWidget(self.label)

        self.capture_button = QPushButton("Capture", self)
        self.capture_button.clicked.connect(self.capture_region)
        self.layout().addWidget(self.capture_button)

        self.setStyleSheet("background: rgba(0, 0, 0, 0.5);")  # Semi-transparent background

    def paintEvent(self, event):
        if not self.selection_rect.isNull():
            painter = QPainter(self)
            painter.setPen(Qt.red)
            painter.drawRect(self.selection_rect)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.start_point = event.pos()
            self.selection_rect.setTopLeft(self.start_point)
            self.selection_rect.setBottomRight(self.start_point)
            self.update()

    def mouseMoveEvent(self, event):
        if self.start_point is not None:
            self.selection_rect.setBottomRight(event.pos())
            self.update()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.region_selected.emit(self.selection_rect)
            self.close()

    def show_overlay(self):
        self.selection_rect = QRect()  # Reset the selection rectangle
        self.start_point = None
        self.showFullScreen()  # Show the overlay in full screen

    def capture_region(self):
        self.region_selected.emit(self.selection_rect)
        self.close()