
from pathlib import Path
from organizer import get_files, get_file_extension, get_file_category


def main():
    # Step 1: Locate the sample_files folder
    project_folder = Path(__file__).parent
    sample_folder = project_folder / "sample_files"

    # Step 2: Retrieve files
    files = get_files(sample_folder)

    # Step 3: Display results
    print("\nFILE ORGANIZER")
    print("----------------------------")

    for file in files:
        extension = get_file_extension(file)
        category = get_file_category(file)

        print(f"File: {file.name}")
        print(f"Extension: {extension}")
        print(f"Category: {category}")
        print("----------------------------")

    # Step 4: Display total
    print(f"Total files found: {len(files)}")


# Start application
if __name__ == "__main__":
    main()



