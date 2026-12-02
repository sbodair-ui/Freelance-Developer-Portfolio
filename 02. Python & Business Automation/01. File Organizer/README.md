# Python File Organizer

A Python automation tool that organizes files into categorized folders based on their file extensions. This project demonstrates practical Python programming, file-system automation, error handling, logging, and software testing.

## Project Overview

The Python File Organizer helps reduce the time spent manually organizing files. It scans a selected directory, identifies file types, and moves files into appropriate category folders.

It also includes a preview mode so users can see what changes would be made before moving files.

## Features

- **Automatic File Organization:** Sorts files into folders based on their extensions.
- **Multiple File Categories:** Supports documents, spreadsheets, images, videos, audio, and archives.
- **Preview Mode:** Displays the proposed organization without moving files.
- **Duplicate File Protection:** Prevents files from being overwritten when duplicates are encountered.
- **Error Handling:** Handles file-operation errors.
- **Logging:** Records application activity, warnings, and errors.
- **Organization Reports:** Generates a report summarizing the results.
- **Configurable Settings:** Uses a configuration file for default folder and report settings.
- **Unit Testing:** Includes automated tests to verify application functionality.

## Technologies Used

- Python
- pathlib
- shutil
- logging
- argparse
- unittest
- TypedDict and type hints

## Project Structure

```text
01. File Organizer/
│
├── sample_files/
│   └── Example files for testing
│
├── tests/
│   └── test_organizer.py
│
├── config.py
├── main.py
├── organizer.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── organization_report.txt
└── organizer.log
```

Generated reports and log files are excluded from Git using `.gitignore`.

## Getting Started

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd "01. File Organizer"
```

### 3. Run Preview Mode

Preview the organization process without moving files:

```bash
python main.py --preview
```

### 4. Organize Files

Run the organizer:

```bash
python main.py --organize
```

### 5. Organize a Specific Folder

Use the `--folder` argument to select a different directory:

```bash
python main.py --preview --folder "path/to/folder"
```

## Running Tests

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

The project currently includes **14 passing unit tests** covering file extensions, category identification, file organization, preview mode, duplicate protection, and report generation.

## What I Learned

Through this project, I practiced:

- Working with files and directories using Python.
- Building reusable functions and modules.
- Implementing command-line arguments.
- Applying type hints and structured data types.
- Handling exceptions and preventing accidental file overwrites.
- Implementing application logging.
- Writing and running unit tests.
- Organizing a Python project using a modular structure.

## Future Improvements

- Add a graphical user interface.
- Support custom file categories.
- Add scheduled automatic organization.
- Improve reporting with additional statistics.
- Add more advanced file-management options.

## Author

**Freelance Developer Portfolio**

A practical Python automation project demonstrating software development skills and problem-solving.
