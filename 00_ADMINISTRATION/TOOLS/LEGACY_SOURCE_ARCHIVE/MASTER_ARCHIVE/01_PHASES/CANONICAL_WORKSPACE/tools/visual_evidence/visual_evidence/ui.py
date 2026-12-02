
"""Optional PySide6 UI placeholder (Phase 16A).
Do not use Tkinter/PyQt5. This module only runs if PySide6 is installed.
It must display original and derivative side-by-side with provenance/uncertainty panels when implemented.
"""
from __future__ import annotations

def launch():
    try:
        from PySide6 import QtWidgets, QtCore
    except Exception as e:
        raise RuntimeError('PySide6 not installed; UI unavailable. Install only with explicit approval.') from e
    app = QtWidgets.QApplication([])
    w = QtWidgets.QMainWindow(); w.setWindowTitle('Visual Evidence Workstation (Phase 16A)')
    label = QtWidgets.QLabel('PySide6 UI scaffold. Implement side-by-side viewer, OCR panel, provenance, and human verification controls.')
    label.setAlignment(QtCore.Qt.AlignCenter); w.setCentralWidget(label); w.resize(1000,700); w.show(); app.exec()
