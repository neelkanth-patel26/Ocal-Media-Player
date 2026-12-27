"""Record and playback progress artwork for the Ocal Music deck."""
from math import sin

from PySide6.QtCore import Qt, QRectF, QPointF
from PySide6.QtGui import QColor, QConicalGradient, QLinearGradient, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QWidget, QLabel, QSizePolicy


class RecordDeck(QWidget):
    def __init__(self, accent):
        super().__init__()
        self.accent = QColor(accent)
        self.cover = None
        self.progress = 0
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

    def set_track(self, entry, cover):
        self.cover = cover
        self.progress = 0
        self.format.setText('NOW PLAYING' if entry else 'OCAL MUSIC')
        self.title.setText(entry['title'] if entry else 'Ready to play')
        self.artist.setText((entry.get('artist') or entry.get('album') or entry['kind']) if entry else 'Choose a track from your library')
        for label in (self.title, self.artist):
            label.setToolTip(label.text())
        self.arrange()
        self.update()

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

    def paintEvent(self, event):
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
        # Stylized progress scale, independent of the audio signal.
        for x in range(28, w - 26, 6):
            fraction = (x - 28) / (w - 55)
            amp = 2 + abs(sin(fraction * 14) * sin(x * .73)) * 14
            alpha = 255 if fraction < self.progress else 110
            p.setPen(QPen(QColor(255, 255, 255, alpha), 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
            p.drawLine(QPointF(x, h - 35 - amp), QPointF(x, h - 35 + amp))
