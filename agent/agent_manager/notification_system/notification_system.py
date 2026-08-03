from .sound import *

class NotificationSystem:
    def __init__(self):
        self.play_sound = True

    def error_msg(self):
        if self.play_sound:
            play_stealth_sound("info")

    def msg(self):
        if self.play_sound:
            play_stealth_sound("error")