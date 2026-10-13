"""Manual test runner: opens the real GUI with the actual shutdown call
mocked out, so the button/card/scanline animation can be exercised live
without ever scheduling a real shutdown. Not part of the shipped app.

Run with:
    .venv\\Scripts\\pythonw test_live.py
"""
import sys
import time

from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QIcon

import main as m


def fake_schedule_shutdown(epoch):
    print(f"[TEST MODE] Would have scheduled the shutdown task for {time.ctime(epoch)}  -- not actually scheduled")
    return True


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(m.resource_path('assets', 'icon.png')))
    m.load_bundled_fonts()

    main_window = m.LifeControlButtonApp()
    main_window.schedule_shutdown = fake_schedule_shutdown

    main_window.center_window_on_primary_monitor()
    main_window.show()
    sys.exit(app.exec())
