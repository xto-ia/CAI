from PyQt6.QtWidgets import (
    QMainWindow, QLabel, QVBoxLayout, QHBoxLayout, QGridLayout,
    QWidget, QSystemTrayIcon, QMenu, QComboBox, QLineEdit,
    QCheckBox, QPushButton, QApplication, QSpacerItem, QSizePolicy, QFrame
)
from PyQt6.QtGui import QIcon, QAction, QFontDatabase, QIntValidator
from PyQt6.QtCore import Qt, pyqtSignal

from .utils import *
from .constants import *
from config_manager import *


class Window(QMainWindow):
    request_quit = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle(" ")
        self.setFixedSize(600, 600)

        font_path = get_resource_path("resources/font.ttf")
        font_id = QFontDatabase.addApplicationFont(font_path)

        if font_id != -1:
            font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
        else:
            font_family = QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont).family()

        self.config_manager = ConfigManager()

        self.setStyleSheet(get_stylesheet(font_family))

        self.setup_ui()
        self.setup_tray()
        self.load_settings()
        self.connect_signals()

    def connect_signals(self):
        self.model_combo.currentTextChanged.connect(self.save_data)
        self.context_input.textChanged.connect(self.save_data)
        self.language_input.textChanged.connect(self.save_data)
        self.vram_input.textChanged.connect(self.save_data)
        self.always_active_check.toggled.connect(self.save_data)
        self.play_sound_check.toggled.connect(self.save_data)
        self.life_time_input.textChanged.connect(self.save_data)
        self.caps_blinking_check.toggled.connect(self.save_data)

    def setup_ui(self):
        main_widget = QWidget()
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(24, 24, 24, 24)

        # --- Upper section ---
        top_layout = QHBoxLayout()

        self.logo_label = QLabel(ASCII_LOGO)
        top_layout.addWidget(self.logo_label, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)

        self.shortcuts_label = QLabel(SHORTCUTS_TEXT)
        self.shortcuts_label.setStyleSheet("color: #555555; font-size: 11px;")
        top_layout.addWidget(self.shortcuts_label, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)

        main_layout.addLayout(top_layout)

        line_divider = QFrame()
        line_divider.setFrameShape(QFrame.Shape.HLine)
        line_divider.setFrameShadow(QFrame.Shadow.Plain)
        line_divider.setStyleSheet("color: #222222; max-height: 1px;")
        main_layout.addWidget(line_divider)
        main_layout.addSpacing(15)

        # --- Middle section ---
        form_layout = QGridLayout()
        form_layout.setVerticalSpacing(16)
        form_layout.setHorizontalSpacing(40)
        form_layout.setColumnMinimumWidth(0, 130)
        form_layout.setColumnStretch(1, 1)

        self.model_label = QLabel("Model")
        self.model_combo = QComboBox()

        available_models = get_gguf_models()
        if available_models:
            self.model_combo.addItems(available_models)
        else:
            self.model_combo.addItem("No models found")

        form_layout.addWidget(self.model_label, 0, 0)
        form_layout.addWidget(self.model_combo, 0, 1)

        self.context_label = QLabel("Context")
        self.context_input = QLineEdit()
        self.context_input.setValidator(QIntValidator(1, 24576))
        form_layout.addWidget(self.context_label, 1, 0)
        form_layout.addWidget(self.context_input, 1, 1)

        self.language_label = QLabel("Language")
        self.language_input = QLineEdit()
        form_layout.addWidget(self.language_label, 2, 0)
        form_layout.addWidget(self.language_input, 2, 1)

        self.life_time_label = QLabel("Life time")
        self.life_time_input = QLineEdit()
        self.life_time_input.setValidator(QIntValidator(1, 24576))
        form_layout.addWidget(self.life_time_label, 3, 0)
        form_layout.addWidget(self.life_time_input, 3, 1)

        self.vram_label = QLabel("Vram buffer")
        self.vram_input = QLineEdit()
        self.vram_input.setValidator(QIntValidator(1, 24576))
        form_layout.addWidget(self.vram_label, 4, 0)
        form_layout.addWidget(self.vram_input, 4, 1)

        self.always_active_label = QLabel("Always active")
        self.always_active_check = QCheckBox()

        self.caps_blinking_label = QLabel("Caps blinking")
        self.caps_blinking_check = QCheckBox()

        active_caps_layout = QHBoxLayout()
        active_caps_layout.setContentsMargins(0, 0, 0, 0)

        active_caps_layout.addWidget(self.always_active_check)
        active_caps_layout.addSpacing(40)

        active_caps_layout.addWidget(self.caps_blinking_label)
        active_caps_layout.addSpacing(53)
        active_caps_layout.addWidget(self.caps_blinking_check)

        active_caps_layout.addStretch()

        form_layout.addWidget(self.always_active_label, 5, 0)
        form_layout.addLayout(active_caps_layout, 5, 1)

        self.play_sound_label = QLabel("Play sound")
        self.play_sound_check = QCheckBox()
        form_layout.addWidget(self.play_sound_label, 6, 0)
        form_layout.addWidget(self.play_sound_check, 6, 1,
                              alignment=Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        self.empty_label = QLabel(" ")
        form_layout.addWidget(self.empty_label, 7, 0)

        main_layout.addLayout(form_layout)
        main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        bottom_divider = QFrame()
        bottom_divider.setFrameShape(QFrame.Shape.HLine)
        bottom_divider.setFrameShadow(QFrame.Shadow.Plain)
        bottom_divider.setStyleSheet("color: #222222; max-height: 1px;")
        main_layout.addWidget(bottom_divider)
        main_layout.addSpacing(5)

        # --- Bottom section ---
        bottom_layout = QHBoxLayout()

        self.restart_button = QPushButton("RESTART MODEL")
        self.restart_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.restart_button.hide()
        bottom_layout.addWidget(self.restart_button,
                                alignment=Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        self.quit_button = QPushButton("FULL EXIT")
        self.quit_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.quit_button.clicked.connect(QApplication.instance().quit)
        bottom_layout.addWidget(self.quit_button, alignment=Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        main_layout.addLayout(bottom_layout)

        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)

    def load_settings(self):
        app_config = self.config_manager.load()

        if self.model_combo.count() > 0 and self.model_combo.itemText(0) != "No models found":
            index = self.model_combo.findText(app_config.model.split('\\')[-1])
            self.model_combo.setCurrentIndex(0 if index == -1 else index)
        elif app_config.model != "None":
            app_config.model = "None"
            self.config_manager.save()

        self.context_input.setText(str(app_config.context))
        self.language_input.setText(app_config.language)
        self.vram_input.setText(str(app_config.vram_buffer))
        self.life_time_input.setText(str(app_config.life_time))
        self.always_active_check.setChecked(app_config.always_active_check)
        self.play_sound_check.setChecked(app_config.play_sound_check)
        self.caps_blinking_check.setChecked(app_config.caps_blink_check)

    def save_data(self):
        data = self.get_from_ui()
        app_config = self.config_manager.get_settings()
        app_config.model = get_resource_path(f"..\\models\\{data[0]}")
        app_config.context = int(data[1]) if data[1] != "" else 1
        app_config.language = data[2]
        app_config.vram_buffer = int(data[3]) if data[3] != "" else 1
        app_config.always_active_check = data[4]
        app_config.play_sound_check = data[5]
        app_config.life_time = int(data[6]) if data[6] != "" else 1
        app_config.caps_blink_check = data[7]
        self.config_manager.save()

    def get_from_ui(self):
        model_name = self.model_combo.currentText()
        context_size = self.context_input.text()
        language = self.language_input.text()
        vram_buffer = self.vram_input.text()
        always_active = self.always_active_check.isChecked()
        play_sound = self.play_sound_check.isChecked()
        life_time = self.life_time_input.text()
        caps_blinking = self.caps_blinking_check.isChecked()
        return (model_name, context_size, language, vram_buffer, always_active, play_sound, life_time, caps_blinking)

    def show_restart_button(self):
        self.restart_button.show()

    def hide_restart_button(self):
        self.restart_button.hide()

    def setup_tray(self):
        self.tray_icon = QSystemTrayIcon(self)
        icon_path = get_resource_path("resources/icon.png")
        self.tray_icon.setIcon(QIcon(icon_path))

        tray_menu = QMenu()
        show_action = QAction("Open", self)
        show_action.triggered.connect(self.show_window)
        tray_menu.addAction(show_action)

        quit_action = QAction("Quit", self)
        quit_action.triggered.connect(self.request_quit.emit)
        tray_menu.addAction(quit_action)

        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()
        self.tray_icon.activated.connect(self.on_tray_activated)

    def on_tray_activated(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            self.show_window()

    def show_window(self):
        self.showNormal()
        self.activateWindow()

    def closeEvent(self, event):
        event.ignore()
        self.hide()