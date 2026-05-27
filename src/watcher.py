import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from organizer import organize_folder


class SortHandler(FileSystemEventHandler):
    def __init__(self, folder_path, callback=None):
        self.folder_path = folder_path
        self.callback = callback

    def on_created(self, event):
        if event.is_directory:
            return

        time.sleep(1)

        moved_files = organize_folder(self.folder_path)

        if self.callback:
            for file in moved_files:
                self.callback(f"Auto-moved {file['file_name']} → {file['category']}")


class FolderWatcher:
    def __init__(self):
        self.observer = None

    def start(self, folder_path, callback=None):
        if self.observer:
            return

        handler = SortHandler(folder_path, callback)
        self.observer = Observer()
        self.observer.schedule(handler, folder_path, recursive=False)
        self.observer.start()

    def stop(self):
        if self.observer:
            self.observer.stop()
            self.observer.join()
            self.observer = None
