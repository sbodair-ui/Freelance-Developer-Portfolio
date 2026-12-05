import shutil
import logging

from pathlib import Path
from typing import TypedDict

from config import (
    FILE_CATEGORIES,
    LOG_FILENAME
)

class PreviewResult(TypedDict):
    """Structure of a file organization preview result."""

    filename: str
    category: str
    destination: Path
    status: str

class OrganizationResult(TypedDict):
    """Structure of an actual file organization result."""

    filename: str
    category: str
    status: str


def configure_logging():
    """Configure application logging."""

    logging.basicConfig(
        filename=LOG_FILENAME,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

logger = logging.getLogger("file_organizer")

configure_logging()


def get_files(folder_path: str | Path) -> list[Path]:
    """Retrieve files recursively from a specified folder."""
    folder = Path(folder_path)

    try:
        if not folder.exists():
            raise FileNotFoundError(f"Folder not found: {folder}")

        if not folder.is_dir():
            raise NotADirectoryError(f"Not a directory: {folder}")

        return [
            item for item in folder.rglob("*")
            if item.is_file()
        ]

    except OSError as error:
        logger.error("Could not retrieve files: %s", error)
        raise



def get_file_extension(file_path: str | Path) -> str:
    """Identify the extension of a file."""
    file = Path(file_path)
    return file.suffix.lower()


def get_file_category(file_path: str | Path) -> str:
    """Determine the category of a file."""
    extension = get_file_extension(file_path)

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Other"



def organize_file(
    file_path: str | Path,
    destination_folder: str | Path
) -> str:
    """Move a file into its destination folder."""

    file_path = Path(file_path)
    destination_folder = Path(destination_folder)

    try:
        if not file_path.is_file():
            raise FileNotFoundError(
                f"Source file not found: {file_path}"
            )

        destination_folder.mkdir(parents=True, exist_ok=True)

        destination_path = destination_folder / file_path.name

        # Generate a unique filename if a duplicate exists.
        if destination_path.exists():

            stem = file_path.stem
            extension = file_path.suffix
            counter = 1

            while destination_path.exists():
                new_filename = f"{stem}_{counter}{extension}"
                destination_path = destination_folder / new_filename
                counter += 1

        # Move the file to its destination.
        shutil.move(
            str(file_path),
            str(destination_path)
        )

        logger.info(
            "Moved %s to %s",
            file_path.name,
            destination_path
        )

        return "organized"

    except (OSError, shutil.Error) as error:
        logger.error(
            "Failed to move %s: %s",
            file_path.name,
            error
        )

        return "failed"

def preview_organization(
    folder_path: str | Path
) -> list[PreviewResult]:
    """
    Preview how files would be organized.
    Does not create folders or move files.
    """
    folder = Path(folder_path)
    files = get_files(folder)

    preview_results = []

    # Identify existing category folders
    category_folders = {
        folder / category
        for category in FILE_CATEGORIES
    }

    for file in files:

        # Skip files already inside category folders
        if any(
            category_folder in file.parents
            for category_folder in category_folders
        ):
            continue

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



def generate_organization_report(
    results: list[OrganizationResult],
    report_path: str | Path
) -> Path:
    """Generate a text report from organization results."""

    total_files = len(results)

    organized_count = sum(
        1 for result in results
        if result["status"] == "organized"
    )

    skipped_count = sum(
        1 for result in results
        if result["status"] == "skipped"
    )

    failed_count = sum(
        1 for result in results
        if result["status"] == "failed"
    )

    # Count successfully organized files by category.
    category_counts = {}

    for result in results:
        if result["status"] == "organized":
            category = result["category"]

            category_counts[category] = (
                category_counts.get(category, 0) + 1
            )

    # Build the report.
    report_lines = [
        "FILE ORGANIZER REPORT",
        "=====================",
        "",
        f"Total files scanned: {total_files}",
        f"Files organized: {organized_count}",
        f"Files skipped: {skipped_count}",
        f"Files failed: {failed_count}",
        "",
        "CATEGORY BREAKDOWN",
        "------------------"
    ]

    if category_counts:
        for category in sorted(category_counts):
            report_lines.append(
                f"{category}: {category_counts[category]}"
            )
    else:
        report_lines.append("No files were organized.")

    report_lines.append("")
    report_lines.append("END OF REPORT")

    # Save the report.
    report_file = Path(report_path)

    report_file.write_text(
        "\n".join(report_lines) + "\n",
        encoding="utf-8"
    )

    logger.info(
        "Organization report saved to %s",
        report_file
    )

    return report_file



