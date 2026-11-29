
import shutil
import logging

from pathlib import Path
from config import FILE_CATEGORIES


# Configure logging
logging.basicConfig(
    filename="organizer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def get_files(folder_path):
    """Retrieve files from a specified folder."""

    folder = Path(folder_path)

    try:
        if not folder.exists():
            raise FileNotFoundError(
                f"Folder not found: {folder}"
            )

        if not folder.is_dir():
            raise NotADirectoryError(
                f"Not a directory: {folder}"
            )

        return [
            item for item in folder.iterdir()
            if item.is_file()
        ]

    except OSError as error:
        logging.error("Could not retrieve files: %s", error)
        raise


def get_file_extension(file_path):
    """Identify the extension of a file."""

    file = Path(file_path)

    return file.suffix.lower()


def get_file_category(file_path):
    """Determine the category of a file."""

    extension = get_file_extension(file_path)

    for category, extensions in FILE_CATEGORIES.items():

        if extension in extensions:
            return category

    return "Other"


def organize_file(file_path, destination_folder):
    """Move a file into its destination folder."""

    file_path = Path(file_path)
    destination_folder = Path(destination_folder)

    try:
        if not file_path.is_file():
            raise FileNotFoundError(
                f"Source file not found: {file_path}"
            )

        destination_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        destination_path = destination_folder / file_path.name

        if destination_path.exists():
            logging.warning(
                "Duplicate file skipped: %s",
                file_path.name
            )
            return False

        shutil.move(
            str(file_path),
            str(destination_path)
        )

        logging.info(
            "Moved %s to %s",
            file_path.name,
            destination_folder
        )

        return True

    except (OSError, shutil.Error) as error:

        logging.error(
            "Failed to move %s: %s",
            file_path.name,
            error
        )

        print(f"Error moving {file_path.name}: {error}")

        return False


def preview_organization(folder_path):
    """
    Preview how files would be organized.
    Does not create folders or move files.
    """

    folder = Path(folder_path)
    files = get_files(folder)

    preview_results = []

    for file in files:

        category = get_file_category(file)

        destination_folder = folder / category
        destination_path = destination_folder / file.name

        if destination_path.exists():
            status = "Skipped - destination already exists"
        else:
            status = "Would move"

        preview_results.append({
            "filename": file.name,
            "category": category,
            "destination": destination_folder,
            "status": status
        })

    return preview_results

