from PyQt6.QtCore import QObject
from keyboard_manager.keyboard_listener import KeyboardListenerThread, WorkerSignals


class HotkeyManager(QObject):
    def __init__(self):
        super().__init__()
        self.signals = WorkerSignals()

        # Використовуємо нативний і чистий формат для бібліотеки keyboard
        self.shortcuts_config = {
            'ctrl+alt+shift+q': 'quit_application',
            'ctrl+alt+shift+s': 'open_gui',
            'ctrl+alt+shift+a': 'to_ask',
            'ctrl+alt+shift+x': 'load_into_memory',
            'ctrl+alt+shift+f': 'free_up_memory',
        }

        self.listener_thread = KeyboardListenerThread(self.signals, self.shortcuts_config)

    def action_finished(self):
        if hasattr(self, 'listener_thread'):
            self.listener_thread.action_finished()

    def start(self):
        self.listener_thread.start()

    def stop(self):
        if hasattr(self, 'listener_thread'):
            self.listener_thread.stop()
            self.listener_thread.quit()
            self.listener_thread.wait()