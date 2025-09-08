from PySide6.QtWidgets import QSystemTrayIcon, QMenu, QAction, QMessageBox
from PySide6.QtGui import QIcon
import os

class TrayIcon:
    def __init__(self, app):
        self.app = app
        self.tray_icon = None
        self.setup_tray_icon()

    def setup_tray_icon(self):
        icon_path = os.path.join(os.path.dirname(__file__), "../../assets/icons/app_icon.png")
        if not os.path.exists(icon_path):
            print(f"[FATAL ERROR] Icon file not found at: {icon_path}")
            return

        self.tray_icon = QSystemTrayIcon(QIcon(icon_path), parent=self.app)
        self.tray_icon.setToolTip("Circle to Search Enhanced")

        menu = QMenu()
        capture_action = QAction("Capture Region", parent=self.app)
        capture_action.triggered.connect(self.handle_capture)
        menu.addAction(capture_action)

        exit_action = QAction("Exit", parent=self.app)
        exit_action.triggered.connect(self.app.quit)
        menu.addAction(exit_action)

        self.tray_icon.setContextMenu(menu)
        self.tray_icon.show()

    def handle_capture(self):
        QMessageBox.information(None, "Capture", "Capture region functionality to be implemented.")