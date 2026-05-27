import json
from pathlib import Path

CONFIG_DIR = Path.home() / ".config" / "sorter_io"
CONFIG_FILE = CONFIG_DIR / "config.json"


def save_config(data):
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    with open(CONFIG_FILE, "w") as file:
        json.dump(data, file, indent=4)


def load_config():
    if not CONFIG_FILE.exists():
        return {}

    with open(CONFIG_FILE, "r") as file:
        return json.load(file)
