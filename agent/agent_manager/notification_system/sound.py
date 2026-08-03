import sys
import time
import subprocess


def play_stealth_sound(sound_type="info"):
    """
    Відтворює системний звук без блокування основного потоку.

    Параметри:
    sound_type (str): "info" для нейтрального повідомлення (за замовчуванням),
                      "error" для звуку помилки/уваги.
    """
    if sys.platform == "win32":
        import winsound
        # MB_ICONASTERISK - стандартний звук інформаційного повідомлення
        # MB_ICONHAND - стандартний звук критичної помилки

        sound_flag = winsound.MB_ICONHAND if sound_type == "error" else winsound.MB_ICONASTERISK
        winsound.MessageBeep(sound_flag)

    elif sys.platform == "darwin":
        # Tink.aiff - дуже легкий і тихий клік.
        # Basso.aiff - низький, більш помітний звук відмови/помилки в macOS.
        sound_file = "Basso.aiff" if sound_type == "error" else "Tink.aiff"
        sound_path = f"/System/Library/Sounds/{sound_file}"

        try:
            subprocess.Popen(["afplay", sound_path],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            pass

    elif sys.platform.startswith("linux"):
        # Використовуємо стандартні звуки теми freedesktop
        if sound_type == "error":
            sound_paths = [
                "/usr/share/sounds/freedesktop/stereo/dialog-error.oga",
                "/usr/share/sounds/freedesktop/stereo/dialog-warning.oga"
            ]
        else:
            sound_paths = [
                "/usr/share/sounds/freedesktop/stereo/message.oga",
                "/usr/share/sounds/freedesktop/stereo/bell.oga"
            ]

        played = False
        # Додаємо aplay як резервну команду, якщо paplay відсутній
        audio_commands = ["paplay", "aplay"]

        for path in sound_paths:
            for cmd in audio_commands:
                try:
                    subprocess.Popen([cmd, path],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    played = True
                    break
                except FileNotFoundError:
                    # Якщо команди (paplay/aplay) немає в системі
                    continue
                except Exception:
                    continue
            if played:
                break

        # Резервний варіант (Terminal Bell), якщо PulseAudio/PipeWire недоступні
        if not played:
            print('\a', end='', flush=True)


if __name__ == "__main__":
    print("Тестуємо звук повідомлення...")
    play_stealth_sound("info")

    # Чекаємо трохи, щоб звуки не наклалися (оскільки відтворення асинхронне)
    time.sleep(2)

    print("Тестуємо звук помилки...")
    play_stealth_sound("error")