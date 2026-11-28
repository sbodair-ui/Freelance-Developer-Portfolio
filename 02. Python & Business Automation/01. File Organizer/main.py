
from pathlib import Path

from organizer import (
    get_files,
    get_file_category,
    organize_file
)


def main():

    # Locate sample folder
    project_folder = Path(__file__).parent
    sample_folder = project_folder / "sample_files"

    # Retrieve files
    files = get_files(sample_folder)

    print("\nFILE ORGANIZER")
    print("----------------------------")

    organized_count = 0

    for file in files:

        category = get_file_category(file)

        # Create category folder path
        destination_folder = sample_folder / category

        # Move file
        success = organize_file(file, destination_folder)

        if success:
            print(f"Organized: {file.name} -> {category}")
            organized_count += 1

    print("----------------------------")
    print(f"Files organized: {organized_count}")


if __name__ == "__main__":
    main()




