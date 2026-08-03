import json
from pathlib import Path
from dataclasses import dataclass, asdict


@dataclass
class AppSettings:
    model: str = "None"
    context: int = 1024
    language: str = "Python"
    vram_buffer: int = 512
    always_active_check: bool = False
    play_sound_check: bool = True
    life_time: int = 180
    caps_blink_check: bool = True


class ConfigManager:
    _instance = None
    _initialized = False

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if self._initialized:
            return

        self.config_dir = Path.home() / f".CAI"
        self.config_file = self.config_dir / "config.json"
        self.settings = AppSettings()

        self._initialized = True

    def load(self) -> AppSettings:
        if not self.config_file.exists():
            self.save()
            return self.settings

        try:
            with open(self.config_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.settings = AppSettings(**data)
        except (json.JSONDecodeError, TypeError) as e:
            ...

        return self.settings

    def get_settings(self):
        return self.settings

    def save(self) -> None:
        self.config_dir.mkdir(parents=True, exist_ok=True)

        with open(self.config_file, "w", encoding="utf-8") as f:
            json.dump(asdict(self.settings), f, indent=4)


# --- Використання у програмі ---
# if __name__ == "__main__":
#     # Ініціалізуємо менеджер
#     config_manager = ConfigManager()
#
#     # Завантажуємо конфігурацію
#     app_config = config_manager.load()
#
#     # Тепер у нас є автодоповнення і типи
#     print(f"Поточна тема: {app_config.theme}")
#
#     # Змінюємо налаштування і зберігаємо
#     app_config.window_width = 1024
#     config_manager.save()