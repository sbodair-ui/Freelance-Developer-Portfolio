
from pathlib import Path
from config import FILE_CATEGORIES
import shutil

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
    

def organize_file(file_path, destination_folder):
    """
    Move a file into its destination folder.
    """

    file_path = Path(file_path)
    destination_folder = Path(destination_folder)

    # Create destination folder if necessary
    destination_folder.mkdir(parents=True, exist_ok=True)

    # Build destination file path
    destination_path = destination_folder / file_path.name

    # Prevent overwriting existing files
    if destination_path.exists():
        print(f"Skipped: {file_path.name} already exists.")
        return False

    # Move the file
    shutil.move(str(file_path), str(destination_path))

    return True

