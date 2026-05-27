from pathlib import Path
import shutil

from rules import get_category


def get_unique_destination(destination_path):
    if not destination_path.exists():
        return destination_path

    folder = destination_path.parent
    stem = destination_path.stem
    suffix = destination_path.suffix

    counter = 1

    while True:
        new_path = folder / f"{stem}_{counter}{suffix}"

        if not new_path.exists():
            return new_path

        counter += 1


def organize_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")

    if not folder.is_dir():
        raise NotADirectoryError(f"Path is not a folder: {folder}")

    moved_files = []

    for item in folder.iterdir():

        if item.is_dir():
            continue

        file_extension = item.suffix
        category = get_category(file_extension)

        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)

        destination_path = destination_folder / item.name
        destination_path = get_unique_destination(destination_path)

        shutil.move(str(item), str(destination_path))

        moved_files.append({
            "file_name": item.name,
            "category": category,
            "destination": str(destination_path)
        })

    return moved_files
