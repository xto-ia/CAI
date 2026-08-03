import time
import keyboard


def blink_caps_lock(blinks_count: int, blink_interval: float) -> None:
    for i in range(blinks_count):
        keyboard.send('caps lock')
        time.sleep(blink_interval)

        keyboard.send('caps lock')
        time.sleep(blink_interval)