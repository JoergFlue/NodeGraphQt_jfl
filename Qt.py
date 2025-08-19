# Qt.py compatibility shim for PyQt6, PyQt5, PySide2
try:
    from PyQt6 import QtCore, QtGui, QtWidgets
    from PyQt6.QtGui import QUndoCommand
    from PyQt6.QtWidgets import QUndoStack
    QtGui.QUndoCommand = QUndoCommand
    QtGui.QUndoStack = QUndoStack
    QUndoCommand = QUndoCommand
    QUndoStack = QUndoStack
except ImportError:
    try:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtGui import QUndoCommand
        from PyQt5.QtWidgets import QUndoStack
        QtGui.QUndoCommand = QUndoCommand
        QtGui.QUndoStack = QUndoStack
        QUndoCommand = QUndoCommand
        QUndoStack = QUndoStack
    except ImportError:
        try:
            from PySide2 import QtCore, QtGui, QtWidgets
            from PySide2.QtGui import QUndoCommand
            from PySide2.QtWidgets import QUndoStack
            QtGui.QUndoCommand = QUndoCommand
            QtGui.QUndoStack = QUndoStack
            QUndoCommand = QUndoCommand
            QUndoStack = QUndoStack
        except ImportError:
            raise ImportError("PyQt6, PyQt5, or PySide2 must be installed for Qt.py compatibility.")

# Optionally, add QtCompat and other helpers if needed
# ...existing code...
