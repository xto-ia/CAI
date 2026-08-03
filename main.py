from window import *
from keyboard_manager import *
from agent import *

def main():
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(get_resource_path("resources/icon.png")))
    app.setQuitOnLastWindowClosed(False)

    window = Window()
    hotkey_manager = HotkeyManager()

    def shutdown_app():
        hotkey_manager.stop()
        app.quit()

    # '<ctrl>+<alt>+<shift>+Q': 'quit application',
    # '<ctrl>+<alt>+<shift>+S': 'open gui',
    # '<ctrl>+<alt>+<shift>+A': 'to ask',
    # '<ctrl>+<alt>+<shift>+X': 'load into memory',
    # '<ctrl>+<alt>+<shift>+F': 'free up memory',

    def handle_hotkey(action_name):
        match action_name:
            case 'open_gui':
                window.show_window()
            case 'quit_application':
                shutdown_app()
                return
            case 'to_ask':
                agent_manager.to_ask()
            case 'load_into_memory':
                agent_manager.initialize_agent()
            case 'free_up_memory':
                agent_manager.forced_stop()
        hotkey_manager.action_finished()

    agent_manager = AgentManager()

    hotkey_manager.signals.trigger_action.connect(handle_hotkey)
    window.request_quit.connect(shutdown_app)

    hotkey_manager.start()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()