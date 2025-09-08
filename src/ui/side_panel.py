from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton

class SidePanelWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Recognized Text")
        self.setGeometry(100, 100, 300, 400)
        
        self.layout = QVBoxLayout()
        
        self.label = QLabel("Recognized Text:")
        self.layout.addWidget(self.label)
        
        self.text_edit = QTextEdit()
        self.text_edit.setReadOnly(True)
        self.layout.addWidget(self.text_edit)
        
        self.close_button = QPushButton("Close")
        self.close_button.clicked.connect(self.close)
        self.layout.addWidget(self.close_button)
        
        self.setLayout(self.layout)

    def set_text(self, text):
        self.text_edit.setPlainText(text)

    def show_panel(self, rect):
        self.move(rect.x(), rect.y())
        self.show()