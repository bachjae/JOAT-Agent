from PyQt6.QtWidgets import QWidget, QApplication, QVBoxLayout
from PyQt6.QtCore import Qt, QPoint, pyqtSignal, QTimer
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush
import sys

class OrbWidget(QWidget):
    # Signals for thread-safe UI updates
    state_changed_signal = pyqtSignal(str)

    def __init__(self):
        super().__init__()

        self.orb_size = 100
        self.setFixedSize(self.orb_size, self.orb_size)

        # Transparent background, no border, always on top
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        # Default state
        self.state = "idle"
        self.colors = {
            "idle": QColor(0, 0, 0, 0),        # Invisible
            "listening": QColor(0, 255, 0, 200),  # Green
            "thinking": QColor(255, 165, 0, 200), # Orange
            "speaking": QColor(128, 0, 128, 200)  # Purple
        }

        self.state_changed_signal.connect(self._update_state)

        # Position in top right corner (approximate, will adjust based on screen later)
        self.move(100, 100)

    def set_state(self, new_state: str):
        """Thread-safe way to update the state from other threads."""
        self.state_changed_signal.emit(new_state)

    def _update_state(self, new_state: str):
        if new_state in self.colors:
            self.state = new_state
            if self.state == "idle":
                self.hide()
            else:
                self.show()
                # Move to top right corner of the primary screen
                screen = QApplication.primaryScreen().geometry()
                x = screen.width() - self.orb_size - 50
                y = 50
                self.move(x, y)
                self.update() # Trigger paintEvent

    def paintEvent(self, event):
        if self.state == "idle":
            return

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        color = self.colors.get(self.state, QColor(255, 0, 0, 200)) # Red if unknown

        # Draw the orb
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(color))
        painter.drawEllipse(10, 10, self.orb_size - 20, self.orb_size - 20)

        # Optional: Add an outer glow or stroke
        pen = QPen(QColor(255, 255, 255, 100))
        pen.setWidth(2)
        painter.setPen(pen)
        painter.drawEllipse(10, 10, self.orb_size - 20, self.orb_size - 20)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    orb = OrbWidget()

    # Test state changes
    orb.set_state("listening")

    # Change to thinking after 2 seconds
    QTimer.singleShot(2000, lambda: orb.set_state("thinking"))

    # Change to speaking after 4 seconds
    QTimer.singleShot(4000, lambda: orb.set_state("speaking"))

    # Change to idle after 6 seconds
    QTimer.singleShot(6000, lambda: orb.set_state("idle"))

    sys.exit(app.exec())
