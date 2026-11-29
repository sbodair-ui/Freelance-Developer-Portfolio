
def organize_file(file_path, destination_folder):
    """Move a file into its destination folder."""
    file_path = Path(file_path)
    destination_folder = Path(destination_folder)

    try:
        if not file_path.is_file():
            raise FileNotFoundError(f"Source file not found: {file_path}")

        destination_folder.mkdir(parents=True, exist_ok=True)

        destination_path = destination_folder / file_path.name

        if destination_path.exists():
            logging.warning("Duplicate file skipped: %s", file_path.name)
            return "skipped"

        shutil.move(str(file_path), str(destination_path))

        logging.info("Moved %s to %s", file_path.name, destination_folder)
        return "organized"

    except (OSError, shutil.Error) as error:
        logging.error("Failed to move %s: %s", file_path.name, error)
        print(f"Error moving {file_path.name}: {error}")
        return "failed"


