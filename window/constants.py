ASCII_LOGO = """   █████████    █████████   █████
  ███░░░░░███  ███░░░░░███ ░░███ 
 ███     ░░░  ░███    ░███  ░███ 
░███          ░███████████  ░███ 
░███          ░███░░░░░███  ░███ 
░░███     ███ ░███    ░███  ░███ 
 ░░█████████  █████   █████ █████
  ░░░░░░░░░  ░░░░░   ░░░░░ ░░░░░ 

                                 """

SHORTCUTS_TEXT = (
    "ctrl + alt + shift + Q : quit application\n"
    "ctrl + alt + shift + S : open gui\n"
    "ctrl + alt + shift + C : close gui\n"
    "ctrl + alt + shift + A : to ask\n"
    "ctrl + alt + shift + X : load into memory\n"
    "ctrl + alt + shift + F : free up memory"
)


def get_stylesheet(font_family):
    return f"""
        QMainWindow {{
            background-color: #0c0c0c;
        }}
        QWidget {{
            color: #cccccc;
            background-color: #0c0c0c;
            font-family: '{font_family}';
        }}
        QLabel {{
            background-color: transparent;
        }}
        QLineEdit {{
            background-color: #161616;
            border: 1px solid #333333;
            padding: 6px;
            color: #cccccc;
            selection-background-color: #333333;
        }}
        QComboBox {{
            background-color: #161616;
            border: 1px solid #333333;
            padding: 6px;
            color: #cccccc;
        }}
        QComboBox:editable {{
            background-color: #161616;
        }}
        QComboBox QLineEdit {{
            background-color: #161616;
            color: #cccccc;
            border: none;
            padding: 0px;
        }}
        QComboBox::drop-down {{
            subcontrol-origin: padding;
            subcontrol-position: top right;
            width: 25px;
            border-left-width: 1px;
            border-left-color: #333333;
            border-left-style: solid;
        }}
        QComboBox QAbstractItemView {{
            background-color: #161616;
            border: 1px solid #333333;
            color: #cccccc;
            selection-background-color: #222222;
            selection-color: #ffffff;
        }}

        QCheckBox::indicator {{
            width: 16px;
            height: 16px;
            background-color: #161616;
            border: 2px solid #333333;
        }}
        QCheckBox::indicator:hover {{
            border: 2px solid #555555;
        }}

        QCheckBox::indicator:checked {{
            background-color: #161616;
            border: 2px solid #cccccc;
            image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 10'><path d='M2 2 L8 8 M8 2 L2 8' stroke='rgb(204,204,204)' stroke-width='1.5' stroke-linecap='round'/></svg>");
        }}

        QPushButton {{
            background-color: #161616;
            border: 1px solid #333333;
            padding: 6px 18px;
            color: #cccccc;
        }}
        QPushButton:hover {{
            background-color: #222222;
            border: 1px solid #555555;
            color: #ffffff;
        }}
        QPushButton:pressed {{
            background-color: #0c0c0c;
        }}
    """