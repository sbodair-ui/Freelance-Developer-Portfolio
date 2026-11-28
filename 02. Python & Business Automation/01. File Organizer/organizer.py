
from pathlib import Path
from config import FILE_CATEGORIES

def get_files(folder_path):
    """
    Retrieve all files from a specified folder.
    """

    folder = Path(folder_path)

    files = []

    for item in folder.iterdir():
        if item.is_file():
            files.append(item)

    return files


def get_file_extension(file_path):
    """
    Identify the extension of a file.
    """

    file = Path(file_path)

    return file.suffix.lower()


def get_file_category(file_path):
    """
    Determine which category a file belongs to.
    """

    extension = get_file_extension(file_path)

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Other"

