
import argparse

from pathlib import Path

from config import DEFAULT_FOLDER, REPORT_FILENAME

from organizer import (
    get_files,
    get_file_category,
    organize_file,
    preview_organization,
    generate_organization_report
)

from config import (
    DEFAULT_FOLDER,
    REPORT_FILENAME,
    FILE_CATEGORIES
)

def create_parser():
    """Create command-line arguments."""

    parser = argparse.ArgumentParser(
        description="Python File Organizer - Automatically organize files."
    )

    # Choose application mode
    mode = parser.add_mutually_exclusive_group(required=True)

    mode.add_argument(
        "--preview",
        action="store_true",
        help="Preview file organization without moving files."
    )

    mode.add_argument(
        "--organize",
        action="store_true",
        help="Organize files by moving them into category folders."
    )

    # Choose folder
    parser.add_argument(
        "--folder",
        default=DEFAULT_FOLDER,
        help="Folder containing files to organize."
    )

    return parser


def main():

    parser = create_parser()
    args = parser.parse_args()

    # Resolve folder path
    folder = Path(args.folder)

    if not folder.is_absolute():
        folder = Path.cwd() / folder

    print("\nFILE ORGANIZER")
    print("----------------------------")

    try:

        # PREVIEW MODE
        if args.preview:

            print("MODE: PREVIEW\n")

            results = preview_organization(folder)

            move_count = 0
            skipped_count = 0

            for result in results:

                print(
                    f"{result['filename']} -> "
                    f"{result['category']}"
                )

                if result["status"] == "Would move":
                    move_count += 1
                else:
                    skipped_count += 1
                    print(f"  {result['status']}")

            print("----------------------------")
            print(f"Files identified: {len(results)}")
            print(f"Files that would move: {move_count}")
            print(f"Files that would be skipped: {skipped_count}")

            print("\nPREVIEW COMPLETE - NO FILES MOVED")

        # ORGANIZE MODE

        elif args.organize:
            print("MODE: ORGANIZE\n")

            files = [
    file for file in get_files(folder)
    if not any(
        (folder / category) in file.parents
        for category in FILE_CATEGORIES
    )
]
            results = []

            organized_count = 0
            skipped_count = 0
            failed_count = 0

            for file in files:
                category = get_file_category(file)
                destination = folder / category

                status = organize_file(file, destination)

                results.append({
                    "filename": file.name,
                    "category": category,
                    "status": status
                })

                if status == "organized":
                    print(f"Organized: {file.name} -> {category}")
                    organized_count += 1

                elif status == "skipped":
                    print(f"Skipped: {file.name}")
                    skipped_count += 1

                else:
                    print(f"Failed: {file.name}")
                    failed_count += 1

            report_path = Path.cwd() / REPORT_FILENAME

            generate_organization_report(results, report_path)

            print("----------------------------")
            print(f"Files organized: {organized_count}")
            print(f"Files skipped: {skipped_count}")
            print(f"Files failed: {failed_count}")
            print(f"\nReport saved to: {report_path}")
            print("\nORGANIZATION COMPLETE")

    except OSError as error:
        print(f"Application error: {error}")


if __name__ == "__main__":
    main()






