
from pathlib import Path
from organizer import get_files, get_file_category, organize_file


def main():

    project_folder = Path(__file__).parent
    sample_folder = project_folder / "sample_files"

    print("\nFILE ORGANIZER")
    print("----------------------------")

    try:
        files = get_files(sample_folder)

        organized_count = 0
        skipped_count = 0

        for file in files:

            category = get_file_category(file)
            destination_folder = sample_folder / category

            success = organize_file(file, destination_folder)

            if success:
                print(f"Organized: {file.name} -> {category}")
                organized_count += 1
            else:
                print(f"Skipped: {file.name}")
                skipped_count += 1

        print("----------------------------")
        print(f"Files organized: {organized_count}")
        print(f"Files skipped: {skipped_count}")

    except (OSError, FileNotFoundError) as error:
        print(f"Application error: {error}")


if __name__ == "__main__":
    main()





