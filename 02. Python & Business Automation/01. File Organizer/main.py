
from pathlib import Path

from organizer import preview_organization


def main():

    # Locate sample folder
    project_folder = Path(__file__).parent
    sample_folder = project_folder / "sample_files"

    print("\nFILE ORGANIZER - PREVIEW MODE")
    print("----------------------------")

    try:
        results = preview_organization(sample_folder)

        move_count = 0
        skipped_count = 0

        for result in results:

            filename = result["filename"]
            category = result["category"]
            status = result["status"]

            print(f"{filename} -> {category}")

            if status == "Would move":
                move_count += 1
            else:
                skipped_count += 1
                print(f"  {status}")

        print("----------------------------")
        print(f"Files identified: {len(results)}")
        print(f"Files that would move: {move_count}")
        print(f"Files that would be skipped: {skipped_count}")

        print("\nPREVIEW COMPLETE - NO FILES MOVED")

    except OSError as error:
        print(f"Application error: {error}")


if __name__ == "__main__":
    main()
)





