import time
import keyboard
from PyQt6.QtCore import QObject, pyqtSignal, QThread


class WorkerSignals(QObject):
    trigger_action = pyqtSignal(str)


class KeyboardListenerThread(QThread):
    def __init__(self, signals, shortcuts_config):
        super().__init__()
        self.signals = signals
        self.shortcuts_config = shortcuts_config
        self._is_running = True
        self.is_processing = False

    def make_callback(self, action_name):
        def callback():
            # Запобігаємо спаму та повторному виклику, поки дія обробляється
            if self.is_processing:
                return

            self.is_processing = True
            self.signals.trigger_action.emit(action_name)

        return callback

    def action_finished(self):
        """Скидає флаг блокування після завершення дії."""
        self.is_processing = False

    def run(self):
        """Реєструє глобальні хуки для Windows та тримає потік активним."""
        for hotkey, action_name in self.shortcuts_config.items():
            try:
                # keyboard.add_hotkey реєструє глобальний хук (працює у фоні)
                keyboard.add_hotkey(hotkey, self.make_callback(action_name))
            except ValueError as e:
                print(f"Помилка реєстрації хоткея '{hotkey}': {e}")

        # Тримаємо потік живим, поки програма працює
        while self._is_running:
            time.sleep(0.1)

    def stop(self):
        """Коректно зупиняє слухача та знімає всі глобальні хуки ОС."""
        self._is_running = False
        keyboard.unhook_all()