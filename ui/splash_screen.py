"""Ink splash screen shown during model loading."""

import sys
from pathlib import Path

from PySide6.QtCore import QPropertyAnimation, QEasingCurve, QTimer, Property, Qt
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QApplication, QHBoxLayout, QLabel, QToolButton, QVBoxLayout, QWidget

from config import ASSETS_DIR
from i18n import tr
from ui.styles import (
    COLOR_ACCENT, COLOR_BORDER, COLOR_HEADER, COLOR_SURFACE_HOVER, COLOR_TEXT_SECONDARY, InkHeader,
)


class SplashScreen(QWidget):
    """Centered startup window with the inkblock mark and loading status."""

    WIDTH = 360
    HEIGHT = 180
    BG_RADIUS = 16
    FADE_DURATION_MS = 300

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self._opacity = 0.0
        self._dot_count = 0

        self.setWindowFlags(
            Qt.WindowType.Window | Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowMinimizeButtonHint
        )
        self.setWindowTitle(tr("settings.app_name"))
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedSize(self.WIDTH, self.HEIGHT)

        self._build_ui()
        self._center_on_screen()
        if sys.platform == "win32" and QApplication.platformName() == "windows":
            from utils.windows_taskbar import TaskbarWindow
            self.winId()
            self._taskbar_window = TaskbarWindow(self.windowHandle(), Path(ASSETS_DIR).parent)

        # Dot animation timer
        self._dot_timer = QTimer(self)
        self._dot_timer.timeout.connect(self._animate_dots)
        self._dot_timer.start(500)
        self._status_base = ""

        # Fade animation
        self._fade_anim = QPropertyAnimation(self, b"splashOpacity", self)
        self._fade_anim.setDuration(self.FADE_DURATION_MS)
        self._fade_anim.setEasingCurve(QEasingCurve.Type.InOutQuad)

        # Start fully visible (no fade-in — main thread blocks during model load
        # so QPropertyAnimation frames would never run)
        self.setWindowOpacity(1.0)
        self._opacity = 1.0

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 12, 24, 15)
        root.setSpacing(5)
        header = QHBoxLayout()
        header.addWidget(InkHeader(), 1)
        minimize = QToolButton(self)
        minimize.setText("−")
        minimize.setToolTip(tr("splash.minimize"))
        minimize.setAccessibleName(tr("splash.minimize"))
        minimize.setFixedSize(32, 28)
        minimize.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        minimize.setStyleSheet(f"""
            QToolButton {{ color: {COLOR_TEXT_SECONDARY}; background: transparent;
                           border: 1px solid transparent; border-radius: 6px; font-size: 18px; }}
            QToolButton:hover, QToolButton:pressed {{ background: {COLOR_SURFACE_HOVER}; }}
            QToolButton:focus {{ border-color: {COLOR_ACCENT}; }}
        """)
        minimize.clicked.connect(self.showMinimized)
        header.addWidget(minimize, 0, Qt.AlignmentFlag.AlignTop)
        root.addLayout(header)
        rule = QWidget()
        rule.setFixedHeight(1)
        rule.setStyleSheet(f"background: {COLOR_BORDER};")
        root.addWidget(rule)
        root.addSpacing(3)
        self._status_label = QLabel(tr("overlay.loading"), self)
        self._status_label.setWordWrap(True)
        self._status_label.setStyleSheet("font-size: 15px; font-weight: 600; padding-left: 0;")
        root.addWidget(self._status_label)
        self._hint_label = QLabel(self)
        self._hint_label.setStyleSheet(f"color: {COLOR_TEXT_SECONDARY}; font-size: 12px; padding-left: 0;")
        self._hint_label.setWordWrap(True)
        self._hint_label.hide()
        root.addWidget(self._hint_label)
        root.addStretch()

    # --- Opacity property for fade ---

    def _get_opacity(self) -> float:
        return self._opacity

    def _set_opacity(self, value: float) -> None:
        self._opacity = value
        self.setWindowOpacity(value)
        if value <= 0.01:
            super().hide()
            self.close()

    splashOpacity = Property(float, _get_opacity, _set_opacity)

    # --- Painting ---

    def paintEvent(self, event) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)

        bg = QColor(COLOR_HEADER)
        p.setBrush(bg)

        p.setPen(Qt.PenStyle.NoPen)

        p.drawRoundedRect(
            self.rect(),
            self.BG_RADIUS, self.BG_RADIUS,
        )
        p.end()

    # --- Positioning ---

    def _center_on_screen(self) -> None:
        screen = QApplication.primaryScreen()
        if screen is None:
            return
        geo = screen.availableGeometry()
        x = geo.x() + (geo.width() - self.WIDTH) // 2
        y = geo.y() + (geo.height() - self.HEIGHT) // 2
        self.move(x, y)

    # --- Dot animation ---

    def _animate_dots(self) -> None:
        if not self._status_base:
            return
        self._dot_count = (self._dot_count + 1) % 4
        dots = "." * self._dot_count if self._dot_count > 0 else ""
        self._status_label.setText(self._status_base + dots)

    # --- Public API ---

    def set_status(self, text: str) -> None:
        """Update status text. Trailing '...' is animated automatically."""
        if text.endswith("..."):
            self._status_base = text[:-3]
            self._dot_count = 0
            self._status_label.setText(self._status_base)
        else:
            self._status_base = ""
            self._status_label.setText(text)

    def set_hint(self, text: str) -> None:
        """Show or hide a secondary hint line below the status."""
        if text:
            self._hint_label.setText(text)
            self._hint_label.show()
        else:
            self._hint_label.hide()

    def show(self) -> None:
        """Show immediately at full opacity (no fade-in)."""
        self.setWindowOpacity(1.0)
        self._opacity = 1.0
        super().show()

    def finish(self) -> None:
        """Fade out and close the splash screen."""
        self._dot_timer.stop()
        self._fade_anim.stop()
        if self.isMinimized():
            self.close()
            return
        self._fade_anim.setStartValue(self._opacity)
        self._fade_anim.setEndValue(0.0)
        self._fade_anim.start()
