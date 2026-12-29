"""Record and playback progress artwork for the Ocal Music deck."""
from math import sin, cos

from PySide6.QtCore import Qt, QRectF, QPointF, QTimer, Signal, QEvent
from PySide6.QtGui import QColor, QConicalGradient, QLinearGradient, QPainter, QPainterPath, QPen, QRegion
from PySide6.QtWidgets import QWidget, QLabel, QSizePolicy, QVBoxLayout


class RecordDeck(QWidget):
    seek_requested = Signal(float)

    def __init__(self, accent):
        super().__init__()
        self.accent = QColor(accent)
        self.cover = None
        self.progress = 0.0
        self.is_playing = False
        self._phase = 0.0
        self._embedded_video = None

        self._wave_timer = QTimer(self)
        self._wave_timer.setInterval(40)
        self._wave_timer.timeout.connect(self._advance_wave)

        self._video_layout = QVBoxLayout(self)
        self._video_layout.setContentsMargins(0, 0, 0, 0)
        self._video_layout.setSpacing(0)

        self.setMinimumSize(300, 260)
        self.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Expanding)
        self.title = QLabel(self)
        self.artist = QLabel(self)
        self.format = QLabel(self)
        for label, size, weight in [(self.title, 29, 800), (self.artist, 14, 600), (self.format, 11, 700)]:
            label.setTextFormat(Qt.TextFormat.PlainText)
            label.setStyleSheet(f'background: transparent; color: white; font-size: {size}px; font-weight: {weight};')
        self.title.setWordWrap(True)
        self.set_track(None, None)

    def set_playing(self, playing: bool):
        playing = bool(playing)
        if playing == self.is_playing:
            return
        self.is_playing = playing
        if playing and self._embedded_video is None:
            self._wave_timer.start()
        else:
            self._wave_timer.stop()
            self.update(0, max(0, self.height() - 64), self.width(), 64)

    def _advance_wave(self):
        self._phase += 0.22
        if self._phase > 628.3185:
            self._phase = 0.0
        self.update(0, max(0, self.height() - 64), self.width(), 64)

    def _update_video_mask(self):
        if self._embedded_video is None:
            return
        w, h = self._embedded_video.width(), self._embedded_video.height()
        if w > 0 and h > 0:
            path = QPainterPath()
            path.addRoundedRect(QRectF(0, 0, w, h), 28.0, 28.0)
            self._embedded_video.setMask(QRegion(path.toFillPolygon().toPolygon()))

    def eventFilter(self, obj, event):
        if obj is self._embedded_video and event.type() in (QEvent.Type.Resize, QEvent.Type.Show):
            self._update_video_mask()
        return super().eventFilter(obj, event)

    def embed_video(self, video_widget):
        if self._embedded_video is video_widget:
            video_widget.show()
            QTimer.singleShot(0, self._update_video_mask)
            return
        self._embedded_video = video_widget
        self._wave_timer.stop()
        for w in (self.title, self.artist, self.format):
            w.hide()
        video_widget.setParent(self)
        self._video_layout.addWidget(video_widget)
        video_widget.installEventFilter(self)
        video_widget.show()
        self._update_video_mask()
        QTimer.singleShot(0, self._update_video_mask)
        self.update()

    def release_video(self):
        if self._embedded_video is None:
            return None
        v = self._embedded_video
        v.removeEventFilter(self)
        self._video_layout.removeWidget(v)
        v.clearMask()
        self._embedded_video = None
        for w in (self.title, self.artist, self.format):
            w.show()
        self.arrange()
        if self.is_playing:
            self._wave_timer.start()
        self.update()
        return v

    def set_track(self, entry, cover):
        self.cover = cover
        self.progress = 0.0
        self.format.setText('NOW PLAYING' if entry else 'OCAL MUSIC')
        self.title.setText(entry['title'] if entry else 'Ready to play')
        self.artist.setText((entry.get('artist') or entry.get('album') or entry['kind']) if entry else 'Choose a track from your library')
        for label in (self.title, self.artist):
            label.setToolTip(label.text())
        self.arrange()
        self.update()

    def mousePressEvent(self, event):
        if self._embedded_video is None and event.button() == Qt.MouseButton.LeftButton:
            h = self.height()
            w = self.width()
            if event.position().y() >= h - 64 and w > 60:
                frac = max(0.0, min(1.0, (event.position().x() - 28.0) / max(1.0, w - 55.0)))
                self.seek_requested.emit(frac)
                event.accept()
                return
        super().mousePressEvent(event)

    def arrange(self):
        w, h = self.width(), self.height()
        stacked = w < 610 and h >= 370
        diameter = min(280, int(w * .62), h - 215) if stacked else min(310, int(w * .39), h - 125)
        x = (w - diameter) // 2 if stacked else 32
        y = 47 if stacked else (h - diameter) // 2 - 5
        self.disc = QRectF(x, y, diameter, diameter)
        left = 18 if stacked else x + diameter + 24
        width = w - left - 18
        align = Qt.AlignmentFlag.AlignCenter if stacked else Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft
        self.format.setGeometry(26, 17, w - 52, 24)
        lines = 2 if stacked else 3
        height = min(self.title.fontMetrics().lineSpacing() * lines + 5,
                     max(44, self.title.heightForWidth(width) + 4))
        top = y + diameter + 10 if stacked else (h - height - 36) // 2
        self.title.setGeometry(left, top, width, height)
        self.artist.setGeometry(left, top + height, width, 28)
        self.artist.setText(self.artist.fontMetrics().elidedText(
            self.artist.toolTip(), Qt.TextElideMode.ElideRight, width))
        self.title.setAlignment(align)
        self.artist.setAlignment(align)

    def resizeEvent(self, event):
        self.arrange()
        self._update_video_mask()

    def paintEvent(self, event):
        if self._embedded_video is not None:
            return
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(Qt.PenStyle.NoPen)
        w, h = self.width(), self.height()
        gradient = QLinearGradient(0, 0, w, h)
        color = self.accent
        for stop, brightness in [(0, 190), (.56, 132), (1, 78)]:
            gradient.setColorAt(stop, QColor.fromHsv(color.hue(), max(0, color.saturation() - 14), brightness))
        p.setBrush(gradient)
        p.drawRoundedRect(self.rect(), 28, 28)
        if self._embedded_video is not None:
            return
        disc = self.disc
        center = disc.center()
        radius = disc.width() / 2
        for i in range(1, 10):
            p.setBrush(QColor(0, 0, 0, 8))
            p.drawEllipse(disc.adjusted(-i, 6, i, 6 + i))
        sheen = QConicalGradient(center, 32)
        for stop, ink in [(0, '#101015'), (.15, '#484851'), (.27, '#121217'), (.5, '#19191e'),
                          (.65, '#444450'), (.8, '#131319'), (1, '#101015')]:
            sheen.setColorAt(stop, QColor(ink))
        p.setBrush(sheen)
        p.setPen(QPen(QColor('#151518'), 4))
        p.drawEllipse(disc)
        p.setBrush(Qt.BrushStyle.NoBrush)
        for r in range(int(radius) - 5, int(radius * .37), -3):
            p.setPen(QPen(QColor(255, 255, 255, 23 if r % 7 else 44), .8))
            p.drawEllipse(center, r, r)
        inner = radius * .37
        p.setBrush(color)
        p.setPen(QPen(QColor('#101014'), 4))
        p.drawEllipse(center, inner, inner)
        if self.cover:
            clip = QPainterPath()
            clip.addEllipse(center, inner, inner)
            p.save()
            p.setClipPath(clip)
            p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
            p.drawPixmap(clip.boundingRect(), self.cover, QRectF(self.cover.rect()))
            p.restore()
        p.setBrush(QColor('#141416'))
        p.setPen(QPen(QColor('white'), 1.5))
        p.drawEllipse(center, inner * .13, inner * .13)
        # Dynamic playback progress waveform bar
        for x in range(28, w - 26, 6):
            fraction = (x - 28) / max(1, w - 55)
            if self.is_playing:
                pulse = 0.55 + 0.45 * abs(sin(fraction * 11.0 - self._phase) * cos(x * 0.19 + self._phase * 0.7))
                amp = 3.0 + abs(sin(fraction * 14.0 + self._phase * 0.45) * sin(x * 0.73 - self._phase * 0.35)) * 16.0 * pulse
            else:
                amp = 2.0 + abs(sin(fraction * 14.0) * sin(x * 0.73)) * 12.0
            alpha = 255 if fraction < self.progress else 110
            p.setPen(QPen(QColor(255, 255, 255, alpha), 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            p.drawLine(QPointF(x, h - 35 - amp), QPointF(x, h - 35 + amp))
