"""Click-through ink status pill with a right-scrolling voice waveform."""

import logging
import math
import os
import sys
import time

from PySide6.QtCore import (
    QEasingCurve, QPropertyAnimation, QTimer, QUrl, Qt,
)
from PySide6.QtGui import QColor
from PySide6.QtQuick import QQuickView
from PySide6.QtWidgets import QApplication

from i18n import tr

logger = logging.getLogger(__name__)

# States
STATE_IDLE = "idle"
STATE_RECORDING = "recording"
STATE_RECOGNIZING = "recognizing"
STATE_RESULT = "result"
STATE_ERROR = "error"
STATE_FILTERED = "filtered"
STATE_LOADING = "loading"

_STATE_LABELS = {
    STATE_RECORDING: ("overlay.recording", "#F2ABAE"),
    STATE_RECOGNIZING: ("overlay.recognizing", "#DECFEE"),
    STATE_RESULT: ("overlay.inserted", "#95D6C4"),
    STATE_ERROR: ("overlay.error", "#F2ABAE"),
    STATE_FILTERED: ("overlay.filtered", "#CCC5D2"),
    STATE_LOADING: ("overlay.loading", "#DECFEE"),
}

# QML file path (relative to this file)
_QML_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "overlay.qml")

# Windows click-through constants
if sys.platform == "win32":
    import ctypes
    WS_EX_LAYERED = 0x80000
    WS_EX_TRANSPARENT = 0x20
    WS_EX_TOOLWINDOW = 0x80
    GWL_EXSTYLE = -20


class OverlayWindow:
    """Bottom-center status and audio visualization."""

    HEIGHT = 48
    WIDTH = 192
    MARGIN = 32
    RESULT_DISPLAY_MS = 1500
    SAMPLES_PER_SECOND = 24
    BAR_COUNT = 33
    FRAME_INTERVAL_MS = 21

    def __init__(self, enabled: bool = True, recorder=None, parent=None):
        self._enabled = enabled
        self._recorder = recorder
        self._state = STATE_IDLE
        self._opacity = 0.0
        self._root = None
        self._ready = False
        self._levels = [0.0] * self.BAR_COUNT
        self._wave_start = 0.0
        self._last_sample = -1

        self._view = QQuickView()
        self._view.setColor(QColor(0, 0, 0, 0))
        self._view.setResizeMode(QQuickView.ResizeMode.SizeRootObjectToView)
        self._view.setFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
            | Qt.WindowType.WindowDoesNotAcceptFocus
            | Qt.WindowType.WindowTransparentForInput
        )

        self._update_geometry()

        self._hide_timer = QTimer()
        self._hide_timer.setSingleShot(True)
        self._hide_timer.timeout.connect(self.hide)

        self._frame_timer = QTimer()
        self._frame_timer.timeout.connect(self._on_frame)

        self._fade_anim = QPropertyAnimation(self._view, b"opacity")
        self._fade_anim.setDuration(200)
        self._fade_anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self._fade_anim.valueChanged.connect(self._on_opacity_changed)

        self._view.setOpacity(0.0)

        logger.info("Loading QML from: %s", _QML_PATH)
        self._view.setSource(QUrl.fromLocalFile(_QML_PATH))
        if self._view.status() != QQuickView.Status.Ready:
            for error in self._view.errors():
                logger.error("QML error: %s", error.toString())
            logger.error("QML failed to load, overlay disabled")
            return

        self._root = self._view.rootObject()
        if self._root is None:
            logger.error("QML root object is None, overlay disabled")
            return

        self._ready = True
        logger.info("QML overlay ready (view size: %dx%d)", self._view.width(), self._view.height())

    def _update_geometry(self, show_message: bool = False) -> None:
        screen = QApplication.primaryScreen()
        width = 360 if show_message else self.WIDTH
        if screen is not None:
            width = min(width, screen.availableGeometry().width())
        self._view.setWidth(width)
        height = self.HEIGHT
        if self._root is not None:
            height = max(height, math.ceil(self._root.implicitHeight()))
        self._view.setHeight(height)
        if screen is not None:
            geo = screen.availableGeometry()
            self._view.setPosition(geo.x() + (geo.width() - width) // 2,
                                   geo.bottom() - height - self.MARGIN + 1)

    def _set_click_through(self) -> None:
        if sys.platform == "win32":
            try:
                hwnd = int(self._view.winId())
                style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
                ctypes.windll.user32.SetWindowLongW(
                    hwnd, GWL_EXSTYLE,
                    style | WS_EX_LAYERED | WS_EX_TRANSPARENT | WS_EX_TOOLWINDOW,
                )
            except Exception:
                logger.debug("Could not set click-through")
        elif sys.platform == "darwin":
            # Qt.Tool + FramelessWindowHint provides most behavior on macOS.
            # Full click-through would need NSWindow.setIgnoresMouseEvents_(True).
            pass

    def _on_opacity_changed(self, value) -> None:
        self._opacity = float(value)
        if self._opacity <= 0.01:
            self._frame_timer.stop()
            self._view.hide()

    def _show_instant(self) -> None:
        self._fade_anim.stop()
        self._opacity = 1.0
        self._view.setOpacity(1.0)
        self._view.show()
        self._set_click_through()

    def _fade_out(self) -> None:
        self._fade_anim.stop()
        self._fade_anim.setStartValue(self._opacity)
        self._fade_anim.setEndValue(0.0)
        self._fade_anim.start()

    def hide(self) -> None:
        if self._opacity > 0.01:
            self._fade_out()
        else:
            self._frame_timer.stop()
            self._view.hide()

    def close(self) -> None:
        self._hide_timer.stop()
        self._frame_timer.stop()
        self._fade_anim.stop()
        self._view.close()

    def _on_frame(self) -> None:
        if self._state != STATE_RECORDING:
            return
        position = (time.monotonic() - self._wave_start) * self.SAMPLES_PER_SECOND
        sample = int(position)
        if sample > self._last_sample:
            rms = self._recorder.current_rms if self._recorder is not None else 0.0
            level = min(1.0, max(0.0, (rms - 0.0015) / 0.12)) ** 0.65
            # Missing timer ticks are gaps, not copies of the most recent sound.
            advance = min(self.BAR_COUNT, sample - self._last_sample)
            levels = [level] + [0.0] * (advance - 1) + self._levels[:self.BAR_COUNT - advance]
            if levels != self._levels:
                self._root.setProperty("levels", levels)
                self._levels = levels
            self._last_sample = sample
        self._root.setProperty("phase", position - sample if any(self._levels) else 0.0)

    @property
    def enabled(self) -> bool:
        return self._enabled

    @enabled.setter
    def enabled(self, value: bool) -> None:
        self._enabled = value
        if not value and self._ready:
            self._hide_timer.stop()
            self._frame_timer.stop()
            self._fade_anim.stop()
            self._opacity = 0.0
            self._view.setOpacity(0.0)
            self._view.hide()

    def set_state(self, state: str, text: str = "") -> None:
        if not self._enabled or not self._ready:
            logger.debug("Overlay set_state(%s) skipped: enabled=%s, ready=%s",
                         state, self._enabled, self._ready)
            return

        self._hide_timer.stop()
        self._state = state
        if state == STATE_IDLE:
            self._frame_timer.stop()
            self.hide()
            return

        label, color = _STATE_LABELS[state]
        detailed = state in (STATE_LOADING, STATE_FILTERED, STATE_ERROR) and bool(text)
        self._root.setProperty("statusMessage", text if detailed else tr(label))
        self._root.setProperty("indicator", QColor(color))
        self._root.setProperty("mode", state)
        self._update_geometry(detailed)

        self._frame_timer.stop()
        if state == STATE_RECORDING:
            self._wave_start = time.monotonic()
            self._last_sample = -1
            self._levels = [0.0] * self.BAR_COUNT
            self._root.setProperty("levels", self._levels)
            self._on_frame()
            self._frame_timer.setTimerType(Qt.TimerType.PreciseTimer)
            self._frame_timer.start(self.FRAME_INTERVAL_MS)
        self._show_instant()
        if state not in (STATE_RECORDING, STATE_RECOGNIZING):
            self._hide_timer.start(3500 if state == STATE_ERROR else self.RESULT_DISPLAY_MS)
