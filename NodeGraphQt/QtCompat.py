# Qt.py compatibility shim for PyQt6
try:
    from PyQt6 import QtCore, QtGui, QtWidgets
    from PyQt6.QtGui import QUndoCommand, QUndoStack
    QtGui.QUndoCommand = QUndoCommand
    QtGui.QUndoStack = QUndoStack
    QUndoCommand = QUndoCommand
    QUndoStack = QUndoStack
except ImportError:
    raise ImportError("PyQt6 must be installed for Qt.py compatibility.")

# Optionally, add QtCompat and other helpers if needed
# ...existing code...
