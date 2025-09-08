from pynput import keyboard
from PySide6.QtCore import QObject, Signal
import threading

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
        try:
            with keyboard.GlobalHotKeys({self.hotkey_combination: self._on_activate}) as self.listener:
                self.listener.join()
        except Exception as e:
            print(f"[ERROR] Failed to start hotkey listener: {e}")

    def _on_activate(self):
        self.hotkey_pressed.emit()