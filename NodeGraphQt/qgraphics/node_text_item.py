from Qt import QtWidgets, QtCore, QtGui

# Qt6 compatibility for QGraphicsItem.ItemIsFocusable
try:
    ITEM_IS_FOCUSABLE = QtWidgets.QGraphicsItem.GraphicsItemFlag.ItemIsFocusable
except AttributeError:
    ITEM_IS_FOCUSABLE = QtWidgets.QGraphicsItem.ItemIsFocusable

# Qt6 compatibility for cursor shapes
try:
    CURSOR_ARROW = QtCore.Qt.CursorShape.ArrowCursor
    CURSOR_IBEAM = QtCore.Qt.CursorShape.IBeamCursor
except AttributeError:
    CURSOR_ARROW = QtCore.Qt.ArrowCursor
    CURSOR_IBEAM = QtCore.Qt.IBeamCursor

# Qt6 compatibility for text interaction flags
try:
    NO_TEXT_INTERACTION = QtCore.Qt.TextInteractionFlag.NoTextInteraction
    TEXT_EDITABLE = QtCore.Qt.TextInteractionFlag.TextEditable
    TEXT_SELECTABLE_BY_MOUSE = QtCore.Qt.TextInteractionFlag.TextSelectableByMouse
    TEXT_SELECTABLE_BY_KEYBOARD = QtCore.Qt.TextInteractionFlag.TextSelectableByKeyboard
except AttributeError:
    NO_TEXT_INTERACTION = QtCore.Qt.NoTextInteraction
    TEXT_EDITABLE = QtCore.Qt.TextEditable
    TEXT_SELECTABLE_BY_MOUSE = QtCore.Qt.TextSelectableByMouse
    TEXT_SELECTABLE_BY_KEYBOARD = QtCore.Qt.TextSelectableByKeyboard


class NodeTextItem(QtWidgets.QGraphicsTextItem):
    """
    NodeTextItem class used to display and edit the name of a NodeItem.
    """

    def __init__(self, text, parent=None):
        super(NodeTextItem, self).__init__(text, parent)
        self._locked = False
        self.set_locked(False)
        self.set_editable(False)

    def mouseDoubleClickEvent(self, event):
        """
        Re-implemented to jump into edit mode when user clicks on node text.

        Args:
            event (QtWidgets.QGraphicsSceneMouseEvent): mouse event.
        """
        if not self._locked:
            if event.button() == QtCore.Qt.LeftButton:
                self.set_editable(True)
                event.ignore()
                return
        super(NodeTextItem, self).mouseDoubleClickEvent(event)

    def keyPressEvent(self, event):
        """
        Re-implemented to catch the Return & Escape keys when in edit mode.

        Args:
            event (QtGui.QKeyEvent): key event.
        """
        if event.key() == QtCore.Qt.Key_Return:
            current_text = self.toPlainText()
            self.set_node_name(current_text)
            self.set_editable(False)
        elif event.key() == QtCore.Qt.Key_Escape:
            self.setPlainText(self.node.name)
            self.set_editable(False)
        super(NodeTextItem, self).keyPressEvent(event)

    def focusOutEvent(self, event):
        """
        Re-implemented to jump out of edit mode.

        Args:
            event (QtGui.QFocusEvent):
        """
        current_text = self.toPlainText()
        self.set_node_name(current_text)
        self.set_editable(False)
        super(NodeTextItem, self).focusOutEvent(event)

    def set_editable(self, value=False):
        """
        Set the edit mode for the text item.

        Args:
            value (bool):  true in edit mode.
        """
        if self._locked:
            return
        if value:
            self.setTextInteractionFlags(
                TEXT_EDITABLE
                | TEXT_SELECTABLE_BY_MOUSE
                | TEXT_SELECTABLE_BY_KEYBOARD
            )
        else:
            self.setTextInteractionFlags(NO_TEXT_INTERACTION)
            cursor = self.textCursor()
            cursor.clearSelection()
            self.setTextCursor(cursor)

    def set_node_name(self, name):
        """
        Updates the node name through the node "NodeViewer().node_name_changed"
        signal which then updates the node name through the BaseNode object this
        will register it as an undo command.

        Args:
            name (str): new node name.
        """
        name = name.strip()
        if name != self.node.name:
            viewer = self.node.viewer()
            viewer.node_name_changed.emit(self.node.id, name)

    def set_locked(self, state=False):
        """
        Locks the text item so it can not be editable.

        Args:
            state (bool): lock state.
        """
        self._locked = state
        if self._locked:
            self.setFlag(ITEM_IS_FOCUSABLE, False)
            self.setCursor(CURSOR_ARROW)
            self.setToolTip("")
        else:
            self.setFlag(ITEM_IS_FOCUSABLE, True)
            self.setToolTip("double-click to edit node name.")
            self.setCursor(CURSOR_IBEAM)

    @property
    def node(self):
        """
        Get the parent node item.

        Returns:
            NodeItem: parent node qgraphics item.
        """
        return self.parentItem()
