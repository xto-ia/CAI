import os
import sys


def get_resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.abspath(os.path.join(base_path, relative_path))

def get_models_path():
    if getattr(sys, 'frozen', False):
        base_dir = os.path.dirname(sys.executable)
    else:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, "models")

def get_gguf_models():
    models_dir = get_models_path()
    if not os.path.exists(models_dir):
        return []

    gguf_files = []
    for file in os.listdir(models_dir):
        if file.endswith(".gguf"):
            gguf_files.append(file)
    return gguf_files