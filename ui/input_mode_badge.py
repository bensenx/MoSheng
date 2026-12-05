"""Click-through Windows input-mode indicator for the focused window."""

from threading import Event

import pywintypes
import win32gui
from PySide6.QtCore import QRectF, QThread, QTimer, Qt, Slot, Signal
from PySide6.QtGui import QColor, QGuiApplication, QPainter
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QLabel

from core.windows_input_mode import BadgeAnchor, badge_anchor, focused_mode
from core.windows_uia_caret import AutomationCaret

# The two English modes deliberately share the exact same nib, including its slit.
_BRUSH = ("M3 36c4-2 4.4-5 5.6-10.5C10.3 18.5 14 15.8 20 14l5.6 4"
          "c-1.7 8.1-5.4 12.3-13 14.7l5.6-6.7c-4.5 4.7-9.6 7.2-15.2 10Z"
          "M20.8 11.8l12-10.1q2.8-1.6 3.5.6.3 1.3-1.5 3.2l-9 10.3Z")
_NIB = ("M20.8 2 33 18.6l-6.1 12.5-17 2.2-3.2-13.1L18.7 3.6l-1 15"
        "a3 3 0 1 0 2.6-.1ZM11 35.2l15.4-2.1-.4 2.3-14.6 2.3Z")
# Chinese IME, English keyboard, respectively. Keep the keyboard ink lighter.
_INK = {False: ("#34204E", "#078878"), True: ("#9174B0", "#B6FFEB")}


def _is_dark_at(point):
    """Sample the transparent edge of the badge on the composited desktop."""
    dc = None
    try:
        dc = win32gui.GetDC(0)
        pixel = win32gui.GetPixel(dc, *point)
        if pixel in (-1, 0xffffffff):
            return None
        red, green, blue = (pixel >> shift & 255 for shift in (0, 8, 16))
        return (299 * red + 587 * green + 114 * blue) < 128000
    except pywintypes.error:
        return None
    finally:
        if dc:
            win32gui.ReleaseDC(0, dc)


class ModeWatcher(QThread):
    changed = Signal(object, object)

    def __init__(self, parent):
        super().__init__(parent)
        self.stopped = Event()

    def run(self):
        previous = None
        with AutomationCaret() as automation:
            while not self.stopped.is_set():
                focus, mode, info = focused_mode()
                anchor = badge_anchor(info, automation) if mode else None
                current = (focus, mode, anchor) if anchor else None
                if current != previous:
                    self.changed.emit(mode, anchor)
                    previous = current
                self.stopped.wait(0.12 if anchor and anchor.caret_height is not None else 0.28)


class InputModeBadge(QLabel):
    def __init__(self):
        super().__init__(None, Qt.WindowType.Tool | Qt.WindowType.FramelessWindowHint
                         | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.WindowDoesNotAcceptFocus
                         | Qt.WindowType.WindowTransparentForInput)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self._watcher = None
        self._icons = {}
        self._dark = False
        self._sample_point = None
        self._background_timer = QTimer(self)
        self._background_timer.setInterval(800)
        self._background_timer.timeout.connect(self._refresh_ink)
        self._corner_timeout = QTimer(self)
        self._corner_timeout.setSingleShot(True)
        self._corner_timeout.timeout.connect(self.hide)

    def set_enabled(self, enabled: bool):
        if enabled and self._watcher is None:
            self._watcher = ModeWatcher(self)
            self._watcher.changed.connect(self._mode_changed, Qt.ConnectionType.QueuedConnection)
            self._watcher.start()
        elif not enabled and self._watcher is not None:
            watcher, self._watcher = self._watcher, None
            watcher.stopped.set()
            watcher.wait()
            watcher.deleteLater()
            self.display(None, None)

    @Slot(object, object)
    def _mode_changed(self, mode: str | None, anchor: BadgeAnchor | None):
        if self._watcher is not None and self.sender() is self._watcher:
            self.display(mode, anchor)

    def display(self, mode: str | None, anchor: BadgeAnchor | None):
        # Windows Qt keeps native monitor origins even at fractional scaling.
        # Its screen name can be the monitor's model, while GDI uses DISPLAYn.
        screen = next((s for s in QGuiApplication.screens()
                       if anchor and s.geometry().topLeft().toTuple() == anchor.monitor_origin), None)
        self._corner_timeout.stop()
        if not mode or screen is None:
            self.hide()
            return

        work = screen.availableGeometry()
        origin = screen.geometry().topLeft()
        scale = screen.devicePixelRatio()
        x = origin.x() + round(anchor.position[0] / scale)
        bottom = origin.y() + round(anchor.position[1] / scale)
        size = 20 if anchor.caret_height is None else 16
        width = size + 6 if mode == "中?" else size
        if anchor.caret_height is None:
            label_x, label_y = x - width - 8, bottom - size - 8
        else:
            label_x = x + 3
            if label_x + width > work.right() + 1:
                label_x = x - width - 3
            label_y = bottom - round(anchor.caret_height / scale) - size // 2
        left = max(work.left(), min(label_x, work.right() + 1 - width))
        top = max(work.top(), min(label_y, work.bottom() + 1 - size))
        self.setGeometry(left, top, width, size)
        self.setText(mode)
        # Qt window coordinates are logical; GetPixel takes physical screen pixels.
        self._sample_point = (origin.x() + round((left - origin.x() + width - 1) * scale),
                              origin.y() + round((top - origin.y() + size // 2) * scale))
        if not self._background_timer.isActive() and QGuiApplication.platformName() == "windows":
            self._refresh_ink()
            self._background_timer.start()
        if anchor.caret_height is None:
            self._corner_timeout.start(1500)
        self.show()
        self.update()

    def _refresh_ink(self):
        dark = _is_dark_at(self._sample_point)
        if dark is not None and self._dark != dark:
            self._dark = dark
            self.update()

    def hideEvent(self, event):
        self._background_timer.stop()
        super().hideEvent(event)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        mode = self.text()
        ink = _INK[self._dark][mode == "EN"]
        if mode == "中?":
            # Windows identified a Chinese IME but could not read its conversion mode.
            font = self.font()
            font.setPixelSize(12)
            font.setBold(True)
            painter.setFont(font)
            painter.setPen(QColor(ink))
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, mode)
        else:
            key = (mode, ink)
            if key not in self._icons:
                path = _BRUSH if mode == "中" else _NIB
                svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">'
                       f'<path fill="{ink}" fill-rule="evenodd" d="{path}"/></svg>')
                self._icons[key] = QSvgRenderer(svg.encode(), self)
            self._icons[key].render(painter, QRectF(self.rect()))
        painter.end()
