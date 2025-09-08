import sys
import os
from PySide6.QtWidgets import QApplication
from core.application import TrayApplication

if __name__ == "__main__":
    print("--- Starting Enhanced Circle to Search Application ---")
    
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    main_controller = TrayApplication(app)

    sys.exit(app.exec())