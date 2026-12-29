"""Fluent Icon Pack generator for Ocal Media Player.
Renders official Windows 11 Segoe Fluent Icons with pure QPainter vector fallbacks.
"""
from pathlib import Path
from PySide6.QtGui import (
    QIcon, QPixmap, QPainter, QColor, QPen, QBrush, QPainterPath, QFont, QFontDatabase
)
from PySide6.QtCore import Qt, QRect, QRectF, QPointF

_CACHE = {}
_FONT_FAMILY = None


def _init_font():
    global _FONT_FAMILY
    if _FONT_FAMILY is not None:
        return _FONT_FAMILY

    # Try bundled font first
    font_path = Path(__file__).resolve().parent.parent / 'assets' / 'SegoeFluentIcons.ttf'
    if font_path.is_file():
        fid = QFontDatabase.addApplicationFont(str(font_path))
        if fid != -1:
            fams = QFontDatabase.applicationFontFamilies(fid)
            if fams:
                _FONT_FAMILY = fams[0]
                return _FONT_FAMILY

    # Fall back to installed system families
    available = QFontDatabase.families()
    if 'Segoe Fluent Icons' in available:
        _FONT_FAMILY = 'Segoe Fluent Icons'
    elif 'Segoe MDL2 Assets' in available:
        _FONT_FAMILY = 'Segoe MDL2 Assets'
    else:
        _FONT_FAMILY = ''
    return _FONT_FAMILY


FLUENT_GLYPHS = {
    'home': '\uE80F',
    'arrow_left': '\uE72B',
    'back': '\uE72B',
    'music': '\uEC4F',
    'video': '\uE714',
    'heart_outline': '\uEB51',
    'heart_fill': '\uEB52',
    'history': '\uE81C',
    'nowplaying': '\uE768',
    'keyboard': '\uE765',
    'info': '\uE946',
    'open_files': '\uE8E5',
    'open_file': '\uE8E5',
    'folder': '\uED25',
    'stream': '\uE774',
    'shuffle': '\uE8B1',
    'repeat': '\uE8EE',
    'refresh': '\uE72C',
    'prev': '\uE892',
    'next': '\uE893',
    'play': '\uE768',
    'pause': '\uE769',
    'volume': '\uE767',
    'vol_high': '\uE767',
    'vol_mid': '\uE994',
    'vol_low': '\uE993',
    'mute': '\uE74F',
    'vol_mute': '\uE74F',
    'fullscreen': '\uE740',
    'restore': '\uE73F',
    'more': '\uE712',
    'bookmark': '\uE734',
    'subtitles': '\uED1E',
    'camera': '\uE722',
    'cap_min': '\uE921',
    'cap_max': '\uE922',
    'cap_restore': '\uE923',
    'cap_close': '\uE8BB',
    'view_list': '\uEA37',
    'view_grid': '\uF0E2',
    'settings': '\uE713',
    'gear': '\uE713',
    'check': '\uE73E',
    'download': '\uE896',
    'palette': '\uE790',
    'search': '\uE721',
    'aspect_ratio': '\uE799',
}


def get_navigation_icon(name, color, selected_color):
    """Keep checked navigation icons legible on the solid accent surface."""
    icon = QIcon(get_icon(name, color, 24))
    selected = get_icon(name, selected_color, 24).pixmap(24, 24)
    icon.addPixmap(selected, QIcon.Mode.Normal, QIcon.State.On)
    icon.addPixmap(selected, QIcon.Mode.Active, QIcon.State.On)
    return icon


def draw_web_media_glyph(painter, name, color, rect):
    """Draw clean, SVG-style geometric vector icons for media tiles and brand badges."""
    painter.save()
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    sx = rect.width() / 24.0
    sy = rect.height() / 24.0
    painter.translate(rect.x(), rect.y())
    painter.scale(sx, sy)

    col = QColor(color)
    pen = QPen(col, 1.85, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
    painter.setPen(pen)

    if name == 'brand_play':
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(col))
        tri = QPainterPath()
        tri.moveTo(8.5, 5.8)
        tri.lineTo(18.6, 12.0)
        tri.lineTo(8.5, 18.2)
        tri.closeSubpath()
        painter.drawPath(tri)
    elif name == 'video':
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawRoundedRect(QRectF(3.0, 5.0, 18.0, 14.0), 3.0, 3.0)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(col))
        tri = QPainterPath()
        tri.moveTo(10.0, 8.7)
        tri.lineTo(15.8, 12.0)
        tri.lineTo(10.0, 15.3)
        tri.closeSubpath()
        painter.drawPath(tri)
    elif name == 'stream':
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawArc(QRectF(3.5, 3.5, 17.0, 17.0), 40 * 16, 100 * 16)
        painter.drawArc(QRectF(3.5, 3.5, 17.0, 17.0), 220 * 16, 100 * 16)
        painter.drawArc(QRectF(6.8, 6.8, 10.4, 10.4), 40 * 16, 100 * 16)
        painter.drawArc(QRectF(6.8, 6.8, 10.4, 10.4), 220 * 16, 100 * 16)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(col))
        painter.drawEllipse(QPointF(12.0, 12.0), 2.1, 2.1)
    elif name in {'heart_outline', 'heart_fill'}:
        heart = QPainterPath()
        heart.moveTo(12.0, 20.4)
        heart.cubicTo(11.6, 20.1, 3.5, 14.5, 3.5, 8.9)
        heart.cubicTo(3.5, 5.8, 5.9, 3.8, 8.5, 3.8)
        heart.cubicTo(10.2, 3.8, 11.4, 4.7, 12.0, 5.8)
        heart.cubicTo(12.6, 4.7, 13.8, 3.8, 15.5, 3.8)
        heart.cubicTo(18.1, 3.8, 20.5, 5.8, 20.5, 8.9)
        heart.cubicTo(20.5, 14.5, 12.4, 20.1, 12.0, 20.4)
        heart.closeSubpath()
        if name == 'heart_fill':
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QBrush(col))
            painter.drawPath(heart)
        else:
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(col, 1.75, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
            painter.drawPath(heart)
    else:
        # Clean beamed eighth-note vector (Lucide-inspired)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        stem = QPainterPath()
        stem.moveTo(9.0, 17.5)
        stem.lineTo(9.0, 5.8)
        stem.lineTo(19.0, 4.3)
        stem.lineTo(19.0, 15.5)
        painter.drawPath(stem)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(col))
        painter.drawEllipse(QPointF(6.8, 17.8), 2.7, 2.3)
        painter.drawEllipse(QPointF(16.8, 15.8), 2.7, 2.3)

    painter.restore()


def get_centered_icon(name, color='#ffffff', icon_size=15, box_size=36):
    """Return a cached 2x HiDPI QIcon centered inside a fixed-size transparent box (prevents QTableWidget stretching)."""
    key = ('centered', name, color, icon_size, box_size)
    if key in _CACHE:
        return _CACHE[key]

    dpr = 2
    pix = QPixmap(box_size * dpr, box_size * dpr)
    pix.setDevicePixelRatio(dpr)
    pix.fill(Qt.GlobalColor.transparent)
    p = QPainter(pix)
    p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    offset = (box_size - icon_size) / 2.0
    draw_web_media_glyph(p, name, color, QRectF(offset, offset, icon_size, icon_size))
    p.end()
    icon = QIcon(pix)
    icon.addPixmap(pix, QIcon.Mode.Selected, QIcon.State.Off)
    icon.addPixmap(pix, QIcon.Mode.Selected, QIcon.State.On)
    _CACHE[key] = icon
    return icon


def get_icon(name, color='#ffffff', size=24):
    """Return a cached 2x HiDPI QIcon rendered via the Segoe Fluent Icon pack."""
    key = (name, color, size)
    if key in _CACHE:
        return _CACHE[key]

    fam = _init_font()
    dpr = 2
    pix = QPixmap(size * dpr, size * dpr)
    pix.setDevicePixelRatio(dpr)
    pix.fill(Qt.GlobalColor.transparent)
    p = QPainter(pix)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.setRenderHint(QPainter.RenderHint.TextAntialiasing)

    # If the glyph is in Fluent Icon Pack and font is available
    if fam and name in FLUENT_GLYPHS:
        char = FLUENT_GLYPHS[name]
        pixel_size = max(9, int(size * 0.68))
        f = QFont(fam)
        f.setPixelSize(pixel_size)
        f.setStyleStrategy(QFont.StyleStrategy.PreferAntialias)
        p.setFont(f)
        p.setPen(QColor(color))
        p.drawText(QRect(0, 0, size, size), Qt.AlignmentFlag.AlignCenter, char)
        p.end()
        icon = QIcon(pix)
        _CACHE[key] = icon
        return icon

    # Specialized rendering for back10 / fwd10 with numeric vector paths
    if name in {'back10', 'fwd10'}:
        scale = size / 24.0
        p.scale(scale, scale)
        col = QColor(color)
        pen = QPen(col, 1.7, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
        p.setPen(pen)

        # Outer circular arc with arrowhead
        arc_rect = QRectF(3.0, 3.6, 18.0, 18.0)
        if name == 'back10':
            # Counter-clockwise arc
            p.drawArc(arc_rect, int(35 * 16), int(280 * 16))
            p.setBrush(QBrush(col))
            arrow = QPainterPath()
            arrow.moveTo(11.2, 1.8)
            arrow.lineTo(11.2, 6.4)
            arrow.lineTo(7.4, 4.1)
            arrow.closeSubpath()
            p.drawPath(arrow)
        else:
            # Clockwise arc
            p.drawArc(arc_rect, int(145 * 16), int(-280 * 16))
            p.setBrush(QBrush(col))
            arrow = QPainterPath()
            arrow.moveTo(12.8, 1.8)
            arrow.lineTo(12.8, 6.4)
            arrow.lineTo(16.6, 4.1)
            arrow.closeSubpath()
            p.drawPath(arrow)

        # Vector numeric '10' (crisp, high-contrast, perfectly centered)
        p.setBrush(Qt.BrushStyle.NoBrush)
        num_pen = QPen(col, 1.6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
        p.setPen(num_pen)

        # '1'
        one = QPainterPath()
        one.moveTo(7.8, 11.1)
        one.lineTo(9.5, 9.4)
        one.lineTo(9.5, 16.2)
        p.drawPath(one)

        # '0'
        p.drawRoundedRect(QRectF(11.7, 9.4, 4.4, 6.8), 2.2, 2.2)

        p.end()
        icon = QIcon(pix)
        _CACHE[key] = icon
        return icon

    # Vector path fallback for any unmapped symbols
    scale = size / 24.0
    p.scale(scale, scale)
    pen = QPen(QColor(color), 1.6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
    p.setPen(pen)
    brush = QBrush(QColor(color))

    if name == 'home':
        path = QPainterPath()
        path.moveTo(4, 11)
        path.lineTo(12, 4.5)
        path.lineTo(20, 11)
        path.lineTo(17.5, 11)
        path.lineTo(17.5, 19)
        path.lineTo(6.5, 19)
        path.lineTo(6.5, 11)
        path.closeSubpath()
        p.drawPath(path)
    elif name in {'arrow_left', 'back'}:
        p.drawLine(6, 12, 18, 12)
        p.drawLine(6, 12, 11, 7)
        p.drawLine(6, 12, 11, 17)
    elif name == 'music':
        p.setBrush(brush)
        p.drawEllipse(QRectF(5, 13.5, 5, 4))
        p.drawEllipse(QRectF(14, 11.5, 5, 4))
        p.drawLine(10, 15, 10, 5.5)
        p.drawLine(19, 13, 19, 4)
        p.drawLine(10, 5.5, 19, 4)
        p.drawLine(10, 7.5, 19, 6)
    elif name == 'video':
        p.drawRoundedRect(QRectF(4, 5, 16, 14), 2.5, 2.5)
        p.setBrush(brush)
        path = QPainterPath()
        path.moveTo(10, 8.5)
        path.lineTo(15.5, 12)
        path.lineTo(10, 15.5)
        path.closeSubpath()
        p.drawPath(path)
    elif name == 'play':
        p.setBrush(brush)
        path = QPainterPath()
        path.moveTo(8.5, 6)
        path.lineTo(18, 12)
        path.lineTo(8.5, 18)
        path.closeSubpath()
        p.drawPath(path)
    elif name == 'pause':
        p.setBrush(brush)
        p.drawRoundedRect(QRectF(7, 6, 3.5, 12), 1, 1)
        p.drawRoundedRect(QRectF(13.5, 6, 3.5, 12), 1, 1)

    p.end()
    icon = QIcon(pix)
    icon.addPixmap(pix, QIcon.Mode.Selected, QIcon.State.Off)
    icon.addPixmap(pix, QIcon.Mode.Selected, QIcon.State.On)
    _CACHE[key] = icon
    return icon
