import time
from pathlib import Path

from config import load_config
from watcher import FolderWatcher


def log(message):
    print(message)


def main():
    config = load_config()
    folders = config.get("watch_folders", [])

    if not folders:
        print("No watch folders configured.")
        return

    watchers = []

    for folder in folders:
        folder_path = Path(folder)

        if not folder_path.exists() or not folder_path.is_dir():
            print(f"Skipping invalid folder: {folder}")
            continue

        watcher = FolderWatcher()
        watcher.start(str(folder_path), log)
        watchers.append(watcher)

        print(f"Watching: {folder_path}")

    if not watchers:
        print("No valid folders to watch.")
        return

    print("sorter_io background watcher running.")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        for watcher in watchers:
            watcher.stop()

        print("sorter_io background watcher stopped.")


if __name__ == "__main__":
    main()
