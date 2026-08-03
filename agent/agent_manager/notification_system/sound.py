import time
import winsound


def play_stealth_sound(sound_type="info"):
    sound_flag = winsound.MB_ICONHAND if sound_type == "error" else winsound.MB_ICONASTERISK
    winsound.MessageBeep(sound_flag)


if __name__ == "__main__":
    print("Тестуємо звук повідомлення...")
    play_stealth_sound("info")

    # Чекаємо трохи, щоб звуки не наклалися (оскільки відтворення асинхронне)
    time.sleep(2)

    print("Тестуємо звук помилки...")
    play_stealth_sound("error")