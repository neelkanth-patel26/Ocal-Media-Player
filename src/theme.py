"""Ocal Music Design stylesheet for Ocal Media Player with Light & Dark mode support."""
from PySide6.QtCore import Qt, QPoint, QPointF
from PySide6.QtGui import QPainter, QPen, QGuiApplication
from PySide6.QtWidgets import QComboBox, QMenu
from .win11 import get_windows_accent_palette, is_windows_light_theme


def get_stylesheet(palette=None, is_light=None, custom_accent_hex=None):
    """Generate dynamic Ocal Music stylesheet matching OS theme mode & accent palette."""
    if is_light is None:
        is_light = is_windows_light_theme()

    if palette is None:
        palette = get_windows_accent_palette(is_light, custom_accent_hex=custom_accent_hex)

    accent = palette.get('accent', '#0078d4' if is_light else '#60cdff')
    hover = palette.get('hover', '#106ebe' if is_light else '#78d5ff')
    pressed = palette.get('pressed', '#005a9e' if is_light else '#49b3e8')
    base = palette.get('base', '#0078d4')
    text = palette.get('text', '#ffffff' if is_light else '#000000')
    r, g, b = palette.get('rgb', (0, 120, 212) if is_light else (96, 205, 255))

    if is_light:
        # Ocal Music Light Mode Palette
        bg_main = '#ededf0'
        bg_sidebar = '#ededf0'
        bg_card = '#ffffff'
        bg_queue = '#ffffff'
        bg_transport = '#ffffff'
        bg_transport_floating = 'rgba(255, 255, 255, 0.95)'
        bg_drawer = 'rgba(243, 243, 243, 0.96)'

        border_sidebar = '1px solid rgba(0, 0, 0, 0.08)'
        border_drawer = '1px solid rgba(0, 0, 0, 0.12)'
        border_card = '1px solid rgba(0, 0, 0, 0.08)'
        border_transport = '1px solid rgba(0, 0, 0, 0.08)'
        border_transport_floating = '1px solid rgba(0, 0, 0, 0.14)'

        text_primary = '#1b1b1b'
        text_strong = '#111111'
        text_secondary = '#444444'
        text_muted = '#555860'
        text_disabled = '#9e9e9e'

        btn_bg = 'rgba(0, 0, 0, 0.03)'
        btn_border = '1px solid rgba(0, 0, 0, 0.08)'
        btn_hover = 'rgba(0, 0, 0, 0.06)'
        btn_hover_border = 'rgba(0, 0, 0, 0.14)'
        btn_pressed = 'rgba(0, 0, 0, 0.02)'
        btn_disabled_bg = 'rgba(0, 0, 0, 0.02)'

        nav_text = '#333333'
        nav_hover = 'rgba(0, 0, 0, 0.04)'
        nav_checked_bg = 'rgba(0, 0, 0, 0.06)'
        nav_checked_text = '#111111'

        chip_bg = 'rgba(0, 0, 0, 0.04)'
        chip_border = '1px solid rgba(0, 0, 0, 0.08)'
        chip_text = '#555555'
        chip_hover = 'rgba(0, 0, 0, 0.07)'
        chip_checked_bg = f'rgba({r}, {g}, {b}, 0.14)'
        chip_checked_border = f'rgba({r}, {g}, {b}, 0.35)'

        transport_round_color = '#333333'
        transport_round_hover = 'rgba(0, 0, 0, 0.06)'
        transport_round_checked = f'rgba({r}, {g}, {b}, 0.14)'

        input_bg = '#ffffff'
        input_border = '1px solid rgba(0, 0, 0, 0.14)'
        input_focus_bg = '#ffffff'

        table_item_color = '#1b1b1b'
        table_border = '1px solid rgba(0, 0, 0, 0.04)'
        table_hover = 'rgba(0, 0, 0, 0.04)'
        table_selected = f'rgba({r}, {g}, {b}, 0.12)'
        table_header_bg = '#ffffff'
        table_header_color = '#666666'
        table_header_border = '1px solid rgba(0, 0, 0, 0.08)'

        list_item_color = '#222222'
        list_item_hover = 'rgba(0, 0, 0, 0.04)'
        list_item_selected = f'rgba({r}, {g}, {b}, 0.12)'

        grid_bg = '#ffffff'
        grid_border = '1px solid rgba(0, 0, 0, 0.08)'
        grid_hover = '#fafafa'
        grid_hover_border = 'rgba(0, 0, 0, 0.16)'
        grid_selected = f'rgba({r}, {g}, {b}, 0.12)'
        grid_text = '#1b1b1b'

        slider_groove = 'rgba(0, 0, 0, 0.14)'
        slider_border = '#ffffff'

        scrollbar_handle = 'rgba(0, 0, 0, 0.20)'
        scrollbar_hover = 'rgba(0, 0, 0, 0.35)'

        menu_bg = '#ffffff'
        menu_border = '1px solid rgba(0, 0, 0, 0.12)'
        menu_text = '#111111'
        menu_item_hover = 'rgba(0, 0, 0, 0.05)'
        menu_separator = 'rgba(0, 0, 0, 0.08)'

        tooltip_bg = '#ffffff'
        tooltip_border = '1px solid rgba(0, 0, 0, 0.12)'
        tooltip_text = '#111111'

        caption_btn_color = '#333333'
        caption_btn_hover = 'rgba(0, 0, 0, 0.06)'
        caption_btn_pressed = 'rgba(0, 0, 0, 0.03)'

        dialog_bg = '#ededf0'
        dialog_text = '#1b1b1b'

    else:
        # Ocal Music Dark Mode Palette
        bg_main = '#18181b'
        bg_sidebar = '#181818'
        bg_card = '#222226'
        bg_queue = '#222226'
        bg_transport = '#222226'
        bg_transport_floating = 'rgba(24, 24, 24, 0.94)'
        bg_drawer = 'rgba(24, 24, 24, 0.96)'

        border_sidebar = '1px solid rgba(255, 255, 255, 0.06)'
        border_drawer = '1px solid rgba(255, 255, 255, 0.12)'
        border_card = '1px solid rgba(255, 255, 255, 0.08)'
        border_transport = '1px solid rgba(255, 255, 255, 0.08)'
        border_transport_floating = '1px solid rgba(255, 255, 255, 0.14)'

        text_primary = '#f4f4f5'
        text_strong = '#ffffff'
        text_secondary = '#cccccc'
        text_muted = '#b3b8c4'
        text_disabled = '#555555'

        btn_bg = 'rgba(255, 255, 255, 0.06)'
        btn_border = '1px solid rgba(255, 255, 255, 0.08)'
        btn_hover = 'rgba(255, 255, 255, 0.10)'
        btn_hover_border = 'rgba(255, 255, 255, 0.14)'
        btn_pressed = 'rgba(255, 255, 255, 0.04)'
        btn_disabled_bg = 'rgba(255, 255, 255, 0.02)'

        nav_text = '#cccccc'
        nav_hover = 'rgba(255, 255, 255, 0.05)'
        nav_checked_bg = 'rgba(255, 255, 255, 0.08)'
        nav_checked_text = '#ffffff'

        chip_bg = 'rgba(255, 255, 255, 0.05)'
        chip_border = '1px solid rgba(255, 255, 255, 0.08)'
        chip_text = '#a0a0a0'
        chip_hover = 'rgba(255, 255, 255, 0.09)'
        chip_checked_bg = f'rgba({r}, {g}, {b}, 0.18)'
        chip_checked_border = f'rgba({r}, {g}, {b}, 0.40)'

        transport_round_color = '#d0d0d0'
        transport_round_hover = 'rgba(255, 255, 255, 0.08)'
        transport_round_checked = f'rgba({r}, {g}, {b}, 0.20)'

        input_bg = 'rgba(255, 255, 255, 0.06)'
        input_border = '1px solid rgba(255, 255, 255, 0.08)'
        input_focus_bg = 'rgba(255, 255, 255, 0.09)'

        table_item_color = '#e0e0e0'
        table_border = '1px solid rgba(255, 255, 255, 0.04)'
        table_hover = 'rgba(255, 255, 255, 0.04)'
        table_selected = f'rgba({r}, {g}, {b}, 0.14)'
        table_header_bg = '#222226'
        table_header_color = '#8d8d8d'
        table_header_border = '1px solid rgba(255, 255, 255, 0.08)'

        list_item_color = '#d0d0d0'
        list_item_hover = 'rgba(255, 255, 255, 0.05)'
        list_item_selected = f'rgba({r}, {g}, {b}, 0.16)'

        grid_bg = '#222226'
        grid_border = '1px solid rgba(255, 255, 255, 0.07)'
        grid_hover = 'rgba(255, 255, 255, 0.08)'
        grid_hover_border = 'rgba(255, 255, 255, 0.16)'
        grid_selected = f'rgba({r}, {g}, {b}, 0.18)'
        grid_text = '#ededf0'

        slider_groove = 'rgba(255, 255, 255, 0.20)'
        slider_border = '#222226'

        scrollbar_handle = 'rgba(255, 255, 255, 0.20)'
        scrollbar_hover = 'rgba(255, 255, 255, 0.35)'

        menu_bg = '#222226'
        menu_border = '1px solid rgba(255, 255, 255, 0.12)'
        menu_text = '#ffffff'
        menu_item_hover = 'rgba(255, 255, 255, 0.08)'
        menu_separator = 'rgba(255, 255, 255, 0.08)'

        tooltip_bg = '#2b2b2b'
        tooltip_border = '1px solid rgba(255, 255, 255, 0.12)'
        tooltip_text = '#ffffff'

        caption_btn_color = '#cccccc'
        caption_btn_hover = 'rgba(255, 255, 255, 0.09)'
        caption_btn_pressed = 'rgba(255, 255, 255, 0.05)'

        dialog_bg = '#242424'
        dialog_text = '#ffffff'


    return f"""
QWidget {{
    color: {text_primary};
    font-family: "Plus Jakarta Sans", "Segoe UI Variable Text", "Segoe UI", -apple-system, sans-serif;
    font-size: 12px;
}}
QMainWindow, QWidget#canvas {{
    background: {bg_main};
}}
QFrame#sidebar {{
    background: transparent;
    border: none;
}}
QFrame#left_drawer {{
    background: #191a20;
    border: none;
}}
QFrame#left_drawer QFrame#sidebar {{
    background: transparent;
    border: none;
}}
QFrame#card, QFrame#queue {{
    background: {bg_card};
    border: none;
    border-radius: 28px;
}}
QFrame#right_drawer {{
    background: #191a20;
    border: none;
}}
QFrame#right_drawer QFrame#queue {{
    background: transparent;
    border: none;
}}
QFrame#transport {{
    background: {bg_transport};
    border: none;
    border-radius: 28px;
}}
QFrame#video_top_bar, QFrame#transport[floating="true"] {{
    background: #191a20;
    border: none;
    border-radius: 26px;
}}
QFrame#video_top_bar {{
    border-radius: 29px;
}}
QLabel#videoTitle {{
    font-size: 16px;
    font-weight: 700;
    color: #ffffff;
}}
QFrame#video_top_bar QPushButton#chip, QFrame#transport[floating="true"] QComboBox {{
    background: #2b2d36;
    border: none;
    border-radius: 17px;
    color: #ffffff;
    font-size: 13px;
    font-weight: 600;
    min-height: 34px;
    padding: 0 26px 0 14px;
    qproperty-iconSize: 22px 22px;
}}
QFrame#video_top_bar QPushButton#chip:hover, QFrame#video_top_bar QPushButton#caption_btn:hover,
QFrame#transport[floating="true"] QComboBox:hover {{
    background: #3a3d49;
}}
QFrame#transport[floating="true"] QComboBox QAbstractItemView {{
    color: white;
    background: #25262d;
    selection-background-color: #464750;
}}
QFrame#transport[floating="true"] QPushButton#transport_round {{
    color: #ffffff;
    padding: 0;
    qproperty-iconSize: 26px 26px;
}}
QFrame#transport[floating="true"] QPushButton#play {{
    qproperty-iconSize: 24px 24px;
}}
QFrame#transport[floating="true"] QPushButton#transport_round:hover {{
    background: rgba(255, 255, 255, 0.14);
}}
QFrame#transport[floating="true"] QPushButton#transport_round:pressed {{
    background: rgba(255, 255, 255, 0.24);
}}
QFrame#transport[floating="true"] QSlider:horizontal {{
    min-height: 24px;
    height: 24px;
}}
QFrame#transport[floating="true"] QSlider::groove:horizontal {{
    height: 4px;
    background: rgba(255, 255, 255, 0.30);
    border-radius: 2px;
}}
QFrame#transport[floating="true"] QSlider::sub-page:horizontal {{
    background: {accent};
    border-radius: 2px;
}}
QFrame#transport[floating="true"] QSlider::handle:horizontal {{
    background: #ffffff;
    width: 14px;
    height: 14px;
    margin: -5px 0;
    border-radius: 7px;
    border: 2px solid {accent};
}}
QFrame#transport[floating="true"] QSlider::handle:horizontal:hover {{
    background: {accent};
    width: 16px;
    height: 16px;
    margin: -6px 0;
    border-radius: 8px;
    border: 2px solid #ffffff;
}}
QLabel {{
    background: transparent;
    color: {text_primary};
}}
QLabel#brand {{
    font-size: 24px;
    font-weight: 700;
    color: {text_strong};
    letter-spacing: -0.2px;
}}
QLabel#eyebrow {{
    font-size: 10px;
    color: {text_muted};
    font-weight: 600;
    letter-spacing: 1.2px;
    padding-left: 4px;
}}
QLabel#heading {{
    font-size: 22px;
    font-weight: 600;
    color: {text_strong};
    letter-spacing: -0.4px;
}}
QLabel#muted {{
    color: {text_muted};
    font-size: 12px;
}}
QLabel#section {{
    font-size: 15px;
    font-weight: 600;
    color: {text_strong};
}}
QLabel#badge {{
    background: rgba({r}, {g}, {b}, 0.15);
    color: {accent};
    border-radius: 6px;
    padding: 4px 8px;
    font-size: 10px;
    font-weight: 600;
}}
QPushButton {{
    background: {bg_card};
    color: {text_primary};
    border: {btn_border};
    border-radius: 16px;
    padding: 7px 12px;
    font-weight: 500;
    font-size: 12px;
}}
QPushButton:hover {{
    background: {btn_hover};
    border-color: {btn_hover_border};
}}
QPushButton:pressed {{
    background: {btn_pressed};
    border-color: {btn_border};
}}
QPushButton:focus {{
    outline: none;
    border-color: {btn_hover_border};
}}
QPushButton:disabled {{
    color: {text_disabled};
    background: {btn_disabled_bg};
    border-color: transparent;
}}
QPushButton#primary {{
    background: {accent};
    color: {text};
    border: 1px solid {accent};
    font-weight: 600;
}}
QPushButton#primary:hover {{
    background: {hover};
    border-color: {hover};
}}
QPushButton#primary:pressed {{
    background: {pressed};
    border-color: {pressed};
}}
QPushButton#nav {{
    background: {bg_card};
    color: {text_strong};
    border: 1px solid transparent;
    border-radius: 20px;
    min-height: 24px;
    padding: 7px 13px;
    font-size: 13px;
    font-weight: 700;
    qproperty-iconSize: 16px 16px;
}}
QPushButton#nav:hover {{
    background: rgba({r}, {g}, {b}, 0.15);
}}
QPushButton#nav:checked {{
    background: {accent};
    color: {text};
}}
QPushButton#nav:checked:hover {{
    background: {hover};
    color: {text};
}}
QPushButton#nav:checked:pressed {{
    background: {pressed};
    color: {text};
}}
QPushButton#nav:focus {{
    outline: none;
    border-color: transparent;
}}
QPushButton#chip {{
    border-radius: 15px;
    padding: 6px 13px;
    font-size: 12px;
    font-weight: 500;
    background: {chip_bg};
    border: 1px solid transparent;
    color: {chip_text};
}}
QPushButton#chip:hover {{
    background: {chip_hover};
    color: {text_strong};
}}
QPushButton#chip:checked {{
    color: {text};
    background: {accent};
    border: 1px solid transparent;
    font-weight: 600;
}}
QPushButton#chip:checked:hover {{
    background: {hover};
    border-color: transparent;
    color: {text};
}}
QPushButton#chip:checked:pressed {{
    background: {pressed};
    border-color: transparent;
    color: {text};
}}
QPushButton#chip:focus {{
    outline: none;
    border-color: transparent;
}}
QPushButton#transport_round {{
    background: transparent;
    border: none;
    border-radius: 17px;
    padding: 4px;
    color: {transport_round_color};
    qproperty-iconSize: 20px 20px;
}}
QPushButton#transport_round:hover {{
    background: {transport_round_hover};
    color: {text_strong};
}}
QPushButton#transport_round:checked {{
    background: {transport_round_checked};
    color: {accent};
}}
QPushButton#play {{
    background: {accent};
    color: {text};
    border: none;
    border-radius: 23px;
    qproperty-iconSize: 20px 20px;
}}
QPushButton#play:hover {{
    background: {hover};
}}
QPushButton#play:pressed {{
    background: {pressed};
}}
QPushButton#caption_btn {{
    background: transparent;
    border: none;
    border-radius: 6px;
    padding: 0px;
    min-width: 38px;
    max-width: 38px;
    min-height: 32px;
    max-height: 32px;
    color: {caption_btn_color};
    qproperty-iconSize: 12px 12px;
}}
QPushButton#caption_btn:hover {{
    background: {caption_btn_hover};
    color: {text_strong};
}}
QPushButton#caption_btn:pressed {{
    background: {caption_btn_pressed};
}}
QPushButton#caption_close {{
    background: transparent;
    border: none;
    border-radius: 6px;
    padding: 0px;
    min-width: 38px;
    max-width: 38px;
    min-height: 32px;
    max-height: 32px;
    color: {caption_btn_color};
    qproperty-iconSize: 12px 12px;
}}
QPushButton#caption_close:hover {{
    background: #e81123;
    color: #ffffff;
}}
QPushButton#caption_close:pressed {{
    background: #c4101f;
    color: #ffffff;
}}
QLineEdit {{
    background: {input_bg};
    border: {input_border};
    border-radius: 18px;
    padding: 9px 16px;
    color: {text_strong};
    selection-background-color: {accent};
    selection-color: {text};
}}
QLineEdit:focus {{
    border: 2px solid {accent};
    background: {input_focus_bg};
}}
QTableWidget {{
    border: none;
    background: transparent;
    gridline-color: transparent;
    selection-background-color: transparent;
    selection-color: {text_strong};
    outline: none;
}}
QTableWidget::item {{
    padding: 8px 10px;
    border-radius: 0px;
    border-bottom: none;
    color: {table_item_color};
}}
QTableWidget::item:hover {{
    background: transparent;
    border-radius: 0px;
}}
QTableWidget::item:selected {{
    background: transparent;
    color: {text_strong};
    border-radius: 0px;
}}
QHeaderView::section {{
    color: {table_header_color};
    background: {table_header_bg};
    border: none;
    border-bottom: {table_header_border};
    padding: 8px 10px;
    font-size: 10px;
    font-weight: 600;
}}
QListWidget {{
    background: transparent;
    border: none;
    outline: none;
}}
QListWidget::item {{
    padding: 8px 10px;
    border-radius: 6px;
    margin-bottom: 3px;
    color: {list_item_color};
}}
QListWidget::item:hover {{
    background: {list_item_hover};
    color: {text_strong};
}}
QListWidget::item:selected {{
    background: {list_item_selected};
    color: {accent};
}}
QComboBox {{
    border: {btn_border};
    border-radius: 8px;
    padding: 6px 28px 6px 12px;
    background: {bg_card};
    color: {text_strong};
    font-weight: 500;
}}
QComboBox:hover {{
    background: {btn_hover};
    border-color: {btn_hover_border};
}}
QComboBox::drop-down {{
    border: none;
    width: 24px;
    background: transparent;
}}
QComboBox::down-arrow {{
    image: none;
    width: 0px;
    height: 0px;
}}
QComboBox QAbstractItemView {{
    background: {bg_card};
    border: {menu_border};
    border-radius: 6px;
    color: {text_strong};
    selection-background-color: {chip_checked_bg};
    selection-color: {accent};
    padding: 4px;
    outline: none;
}}
QSlider:horizontal {{
    min-height: 24px;
    height: 24px;
}}
QSlider::groove:horizontal {{
    height: 4px;
    background: {slider_groove};
    border-radius: 2px;
}}
QSlider::sub-page:horizontal {{
    background: {accent};
    border-radius: 2px;
}}
QSlider::handle:horizontal {{
    background: {accent};
    width: 14px;
    height: 14px;
    margin: -5px 0;
    border-radius: 7px;
    border: 2px solid {slider_border};
}}
QSlider::handle:horizontal:hover {{
    background: {hover};
    width: 16px;
    height: 16px;
    margin: -6px 0;
    border-radius: 8px;
}}
QScrollBar:vertical {{
    width: 6px;
    background: transparent;
}}
QScrollBar::handle:vertical {{
    background: {scrollbar_handle};
    border-radius: 3px;
    min-height: 25px;
}}
QScrollBar::handle:vertical:hover {{
    background: {scrollbar_hover};
}}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    height: 0;
}}
QScrollBar:horizontal {{
    height: 0px;
    width: 0px;
    background: transparent;
    border: none;
}}
QScrollBar::handle:horizontal,
QScrollBar::add-line:horizontal,
QScrollBar::sub-line:horizontal,
QScrollBar::add-page:horizontal,
QScrollBar::sub-page:horizontal {{
    width: 0px;
    height: 0px;
    background: transparent;
    border: none;
}}
QListWidget#grid_view {{
    background: transparent;
    border: none;
    outline: none;
    padding: 6px 2px;
}}
QListWidget#grid_view::item {{
    background: {grid_bg};
    border: {grid_border};
    border-radius: 18px;
    padding: 10px;
    color: {grid_text};
    font-size: 12px;
    font-weight: 500;
    text-align: center;
}}
QListWidget#grid_view::item:hover {{
    background: {grid_hover};
    border-color: {grid_hover_border};
}}
QListWidget#grid_view::item:selected {{
    background: {grid_selected};
    border: 1px solid {accent};
    color: {text_strong};
}}
QPushButton#view_toggle {{
    background: {bg_card};
    border: {btn_border};
    border-radius: 18px;
    padding: 3px 4px;
    min-width: 32px;
    max-width: 32px;
    min-height: 28px;
    max-height: 28px;
    qproperty-iconSize: 16px 16px;
}}
QPushButton#view_toggle:hover {{
    background: {btn_hover};
    border-color: {btn_hover_border};
}}
QPushButton#view_toggle:checked {{
    background: {accent};
    border: 1px solid {accent};
    color: {text};
}}
QPushButton#view_toggle:checked:hover {{
    background: {hover};
    border-color: {hover};
    color: {text};
}}
QPushButton#view_toggle:checked:pressed {{
    background: {pressed};
    border-color: {pressed};
    color: {text};
}}
QMenu {{
    background: {menu_bg};
    border: {menu_border};
    border-radius: 10px;
    padding: 6px;
    color: {menu_text};
}}
QMenu::item {{
    padding: 7px 14px;
    border-radius: 6px;
    color: {menu_text};
}}
QMenu::icon {{
    padding-left: 4px;
    padding-right: 6px;
}}
QMenu::item:selected {{
    background: {menu_item_hover};
    color: {text_strong};
}}
QMenu::item:checked {{
    color: {accent};
    font-weight: 600;
}}
QMenu::item:disabled {{
    color: {text_disabled};
}}
QMenu::separator {{
    height: 1px;
    background: {menu_separator};
    margin: 4px 0;
}}
QToolTip {{
    background: {tooltip_bg};
    color: {tooltip_text};
    border: {tooltip_border};
    border-radius: 4px;
    padding: 5px 8px;
    font-size: 12px;
}}
QDialog, QMessageBox {{
    background: {dialog_bg};
    color: {dialog_text};
}}
"""


STYLE = get_stylesheet()


class CleanMenu(QMenu):
    """Frameless, rounded QMenu without sharp corner artifacts on Windows."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowFlags(
            self.windowFlags()
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.NoDropShadowWindowHint
        )

    def addMenu(self, title):
        sub = CleanMenu(self)
        sub.setTitle(title)
        super().addMenu(sub)
        return sub


class CleanComboBox(QComboBox):
    """Web-component style dropdown that opens a crisp rounded QMenu without scroll-arrow bars."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def paintEvent(self, event):
        super().paintEvent(event)
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        col = self.palette().color(self.foregroundRole())
        col.setAlpha(185)
        p.setPen(QPen(col, 1.6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        cx = self.width() - 14.0
        cy = self.height() / 2.0
        p.drawLine(QPointF(cx - 3.5, cy - 1.5), QPointF(cx, cy + 2.0))
        p.drawLine(QPointF(cx, cy + 2.0), QPointF(cx + 3.5, cy - 1.5))
        p.end()

    def showPopup(self):
        if self.count() == 0:
            return
        menu = QMenu(self)
        menu.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        menu.setWindowFlags(
            menu.windowFlags()
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.NoDropShadowWindowHint
        )
        menu.setMinimumWidth(max(self.width(), 120))
        for idx in range(self.count()):
            act = menu.addAction(self.itemText(idx))
            act.setCheckable(True)
            act.setChecked(idx == self.currentIndex())
            act.triggered.connect(lambda checked=False, i=idx: self.setCurrentIndex(i))

        menu_size = menu.sizeHint()
        pos = self.mapToGlobal(QPoint(0, self.height() + 6))
        screen = QGuiApplication.screenAt(pos) or QGuiApplication.primaryScreen()
        if screen is not None:
            avail = screen.availableGeometry()
            if pos.y() + menu_size.height() > avail.bottom():
                pos = self.mapToGlobal(QPoint(0, -menu_size.height() - 6))
            if pos.x() + menu_size.width() > avail.right():
                pos.setX(max(avail.left(), avail.right() - menu_size.width()))
        menu.exec(pos)
        menu.deleteLater()
