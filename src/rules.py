FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".odt"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".webm"],
    "Audio": [".mp3", ".wav", ".m4a", ".flac"],
    "Spreadsheets": [".xlsx", ".xls", ".csv"],
    "Code": [".py", ".js", ".html", ".css", ".json", ".sql"],
    "Zip Files": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Deb Files": [".deb"],
    "Others": []
}

def get_category(file_extension):

    file_extension = file_extension.lower()

    for category, extensions in FILE_CATEGORIES.items():

        if file_extension in extensions:
            return category

    return "Others"
