
import unittest
import tempfile

from pathlib import Path

from organizer import (
    get_files,
    get_file_extension,
    get_file_category,
    organize_file,
    preview_organization,
    generate_organization_report
)
from organizer import preview_organization


class TestFileOrganizer(unittest.TestCase):

    # Test 1: Identify file extensions
    def test_file_extension(self):
        self.assertEqual(
            get_file_extension("report.pdf"),
            ".pdf"
        )

    # Test 2: Recognize uppercase extensions
    def test_uppercase_extension(self):
        self.assertEqual(
            get_file_extension("PHOTO.JPG"),
            ".jpg"
        )

    # Test 3: Categorize documents
    def test_document_category(self):
        self.assertEqual(
            get_file_category("report.pdf"),
            "Documents"
        )

    # Test 4: Categorize spreadsheets
    def test_spreadsheet_category(self):
        self.assertEqual(
            get_file_category("sales.xlsx"),
            "Spreadsheets"
        )

    # Test 5: Handle unsupported extensions
    def test_other_category(self):
        self.assertEqual(
            get_file_category("unknown.xyz"),
            "Other"
        )

    # Test 6: Retrieve files
    def test_get_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            folder = Path(temp_dir)

            (folder / "report.pdf").touch()
            (folder / "notes.txt").touch()

            files = get_files(folder)

            self.assertEqual(len(files), 2)

    # Test 7: Move a file successfully
    def test_organize_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            folder = Path(temp_dir)

            source = folder / "report.pdf"
            destination = folder / "Documents"

            source.write_text("Sample document")

            result = organize_file(source, destination)

            self.assertTrue(result)
            self.assertTrue(
                (destination / "report.pdf").exists()
            )

    # Test 8: Prevent duplicate files
    def test_duplicate_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            folder = Path(temp_dir)

            source = folder / "report.pdf"
            destination = folder / "Documents"

            destination.mkdir()

            source.write_text("New document")

            existing_file = destination / "report.pdf"
            existing_file.write_text("Existing document")

            result = organize_file(source, destination)

            self.assertEqual(result, "skipped")
            self.assertTrue(source.exists())


    # Test 9: Preview identifies files
    def test_preview_organization(self):

        with tempfile.TemporaryDirectory() as temp_dir:

            folder = Path(temp_dir)

            source = folder / "report.pdf"
            source.write_text("Sample document")

            results = preview_organization(folder)

            self.assertEqual(len(results), 1)
            self.assertEqual(
                results[0]["category"],
                "Documents"
            )
            self.assertEqual(
                results[0]["status"],
                "Would move"
            )

    # Test 10: Preview does not move files
    def test_preview_does_not_move_files(self):

        with tempfile.TemporaryDirectory() as temp_dir:

            folder = Path(temp_dir)

            source = folder / "report.pdf"
            source.write_text("Sample document")

            preview_organization(folder)

            self.assertTrue(source.exists())
            self.assertFalse(
                (folder / "Documents").exists()
            )


if __name__ == "__main__":
    unittest.main()




