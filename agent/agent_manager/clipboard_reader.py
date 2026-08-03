import tkinter as tk

class TkClipboard:
    def __init__(self):
        self._root = tk.Tk()
        self._root.withdraw()

    def copy(self, text: str) -> None:
        self._root.clipboard_clear()
        self._root.clipboard_append(text)
        self._root.update()

    def paste(self) -> str:
        try:
            return self._root.clipboard_get()
        except tk.TclError:
            return ""

    def close(self) -> None:
        self._root.destroy()