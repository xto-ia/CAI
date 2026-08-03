from .sound import *
from .blink import *
from config_manager import ConfigManager

class NotificationSystem:
    def __init__(self):
        self.success_blink_interval = 0.1
        self.success_blink_count = 3

        self.error_blink_count = 2
        self.error_blink_interval = 0.3

        self.start_blink_count = 1
        self.start_blink_interval = 0.1

        self.config_manager = ConfigManager()

    def error_msg(self):
        if self.config_manager.load().play_sound_check:
            play_stealth_sound("info")

        if self.config_manager.load().caps_blink_check:
            blink_caps_lock(self.error_blink_count, self.error_blink_interval)

    def success_msg(self):
        if self.config_manager.load().play_sound_check:
            play_stealth_sound("error")

        if self.config_manager.load().caps_blink_check:
            blink_caps_lock(self.success_blink_count, self.success_blink_interval)

    def start_process_msg(self):
        if self.config_manager.load().caps_blink_check:
            blink_caps_lock(self.start_blink_count, self.start_blink_interval)