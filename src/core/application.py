from PySide6.QtWidgets import QApplication, QSystemTrayIcon, QMenu, QMessageBox
from PySide6.QtGui import QIcon, QAction
from PySide6.QtCore import QObject, Signal, QThread, QRect, QLockFile, Qt
import os
import sys
import threading
import mss
from PIL import Image
import easyocr
import numpy

class HotkeyListener(QObject):
    hotkey_pressed = Signal()

    def __init__(self, hotkey_combination):
        super().__init__()
        self.hotkey_combination = hotkey_combination
        self.listener = None

    def start_listening(self):
        listener_thread = threading.Thread(target=self._run, daemon=True)
        listener_thread.start()

    def _run(self):
        from pynput import keyboard
        with keyboard.GlobalHotKeys({self.hotkey_combination: self._on_activate}) as self.listener:
            self.listener.join()

    def _on_activate(self):
        self.hotkey_pressed.emit()

class OcrWorker(QThread):
    finished = Signal(str)
    error = Signal(str)

    def __init__(self, pil_image: Image):
        super().__init__()
        self.pil_image = pil_image

    def run(self):
        try:
            reader = easyocr.Reader(['en'], gpu=False)
            image_np = numpy.array(self.pil_image)
            result = reader.readtext(image_np)
            recognized_texts = [text for bbox, text, conf in result]
            full_text = "\n".join(recognized_texts)
            self.finished.emit(full_text)
        except Exception as e:
            self.error.emit(f"An error occurred during EasyOCR: {repr(e)}")

class TrayApplication(QObject):
    def __init__(self, app: QApplication):
        super().__init__()
        self.app = app
        self.setup_tray_icon()
        self.setup_hotkey_listener()
        self.ocr_worker = None

    def setup_tray_icon(self):
        # Adjust path to point to the correct location of app_icon.png
        icon_path = os.path.abspath('C:\\Users\\Ganesh\\CircleToSearch\\PyRobust\\assets\\icon.png')
        if not os.path.exists(icon_path):
            print(f"[FATAL ERROR] Icon file not found at: {icon_path}")
            sys.exit(1)

        self.tray_icon = QSystemTrayIcon(QIcon(icon_path), parent=self.app)
        self.tray_icon.setToolTip("Circle-to-Search Enhanced")

        menu = QMenu()
        capture_action = QAction("Capture Region", parent=self.app)
        capture_action.triggered.connect(self.handle_show_overlay)
        menu.addAction(capture_action)

        exit_action = QAction("Exit", parent=self.app)
        exit_action.triggered.connect(self.app.quit)
        menu.addAction(exit_action)

        self.tray_icon.setContextMenu(menu)
        self.tray_icon.show()

    def setup_hotkey_listener(self):
        self.hotkey_listener = HotkeyListener('<ctrl>+<alt>+s')
        self.hotkey_listener.hotkey_pressed.connect(self.handle_show_overlay)
        self.hotkey_listener.start_listening()

    def handle_show_overlay(self):
        # Logic to show overlay for region selection
        pass

    def on_region_selected(self, rect: QRect):
        # Logic to handle the selected region and perform OCR
        pass

    def handle_ocr_result(self, ocr_text):
        # Logic to handle the OCR result
        pass

    def handle_ocr_error(self, error_message):
        QMessageBox.warning(None, "OCR Error", error_message)

if __name__ == "__main__":
    if sys.platform == "win32":
        QGuiApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    lock_file = QLockFile(os.path.join(QDir.tempPath(), "circle-to-search-enhanced.lock"))
    if not lock_file.tryLock(100):
        print("[ERROR] Another instance is already running. Exiting.")
        sys.exit(0)

    main_controller = TrayApplication(app)
    sys.exit(app.exec())