#import uiautomation as auto
import pyperclip
import time
import ctypes


class NativeTextReader:
    def copy(self, text: str) -> None:
        """Копіює результат у буфер обміну."""
        pyperclip.copy(text)

    def read(self) -> str:
        """Читає виділений текст, залежно від ОС."""
        #text = self._read_windows_uia()

        # # Спроба №2: Якщо UIA не відпрацював (наприклад, у Chrome), робимо Fallback
        # if not text:
        text = self._read_windows_fallback()
        return text

    # def _read_windows_uia(self) -> str:
    #     """Зчитує текст через Microsoft UI Automation без буфера обміну."""
    #     try:
    #         # Отримуємо елемент, який зараз у фокусі
    #         control = auto.GetFocusedControl()
    #         if not control:
    #             return ""
    #
    #         # Перевіряємо, чи підтримує елемент патерн тексту (TextPattern)
    #         if auto.PatternId.TextPatternId in control.GetSupportedPatternIds():
    #             text_pattern = control.GetTextPattern()
    #             selections = text_pattern.GetSelection()
    #             if selections:
    #                 text = selections[0].GetText()
    #                 print(f"UIA Read: {text}")
    #                 return text
    #     except Exception:
    #         # Ігноруємо помилки COM-об'єктів (Access Denied у вікнах адміністратора тощо)
    #         pass
    #     return ""

    def _read_windows_fallback(self) -> str:
        """Надійний Win32 API Fallback через буфер обміну."""
        old_text = pyperclip.paste()

        user32 = ctypes.windll.user32
        VK_CONTROL = 0x11
        VK_C = 0x43
        KEYEVENTF_KEYUP = 0x0002

        modifiers = [0x10, 0x12, 0x5B, 0x5C, 0x11]
        for mod in modifiers:
            user32.keybd_event(mod, 0, KEYEVENTF_KEYUP, 0)

        time.sleep(0.05)

        user32.keybd_event(VK_CONTROL, 0, 0, 0)
        user32.keybd_event(VK_C, 0, 0, 0)
        user32.keybd_event(VK_C, 0, KEYEVENTF_KEYUP, 0)
        user32.keybd_event(VK_CONTROL, 0, KEYEVENTF_KEYUP, 0)

        timeout = 1.0
        start_time = time.time()
        while time.time() - start_time < timeout:
            text = pyperclip.paste()
            if text != "" and text != old_text:
                #print(f"Fallback Read: {text}")
                return text
            time.sleep(0.05)

        return old_text if old_text != "" else ""