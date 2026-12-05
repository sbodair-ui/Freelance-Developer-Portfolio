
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


class TestFileOrganizer(unittest.TestCase):

    # Test 1: Retrieve files recursively
    def test_get_files_recursively(self):
        """Test that files inside nested folders are discovered."""

        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)

            # Create a nested folder structure
            nested_folder = folder / "Documents" / "Reports"
            nested_folder.mkdir(parents=True)

            # Create files at different folder levels
            (folder / "main.txt").touch()
            (folder / "Documents" / "notes.txt").touch()
            (nested_folder / "report.pdf").touch()

            files = get_files(folder)

            self.assertEqual(len(files), 3)

    # Test 2: Identify file extensions
    def test_file_extension(self):
        self.assertEqual(
            get_file_extension("report.pdf"),
            ".pdf"
        )

    # Test 3: Recognize uppercase extensions
    def test_uppercase_extension(self):
        self.assertEqual(
            get_file_extension("PHOTO.JPG"),
            ".jpg"
        )

    # Test 4: Categorize documents
    def test_document_category(self):
        self.assertEqual(
            get_file_category("report.pdf"),
            "Documents"
        )

    # Test 5: Categorize spreadsheets
    def test_spreadsheet_category(self):
        self.assertEqual(
            get_file_category("sales.xlsx"),
            "Spreadsheets"
        )

    # Test 6: Handle unsupported extensions
    def test_other_category(self):
        self.assertEqual(
            get_file_category("unknown.xyz"),
            "Other"
        )

    # Test 7: Retrieve files
    def test_get_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)

            (folder / "report.pdf").touch()
            (folder / "notes.txt").touch()

            files = get_files(folder)

            self.assertEqual(len(files), 2)

    # Test 8: Move a file successfully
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

  
    # Test 9: Preserve duplicate files with unique filenames
    def test_duplicate_file(self):
        """Test that duplicate files receive unique filenames."""

        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)

            source = folder / "report.pdf"
            destination = folder / "Documents"

            destination.mkdir()

            source.write_text("New document")

            existing_file = destination / "report.pdf"
            existing_file.write_text("Existing document")

            result = organize_file(source, destination)

            self.assertEqual(result, "organized")

            self.assertFalse(source.exists())

            self.assertTrue(existing_file.exists())

            duplicate_file = destination / "report_1.pdf"

            self.assertTrue(duplicate_file.exists())

            self.assertEqual(
                duplicate_file.read_text(),
                "New document"
            )

            self.assertEqual(
                existing_file.read_text(),
                "Existing document"
            )

    # Test 10: Preview identifies files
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

    # Test 11: Preview does not move files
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

    # Test 12: Generate organization report
    def test_generate_report(self):
        """Test that an organization report is created."""

        with tempfile.TemporaryDirectory() as temp_dir:
            report_path = Path(temp_dir) / "report.txt"

            results = [
                {
                    "filename": "notes.txt",
                    "category": "Documents",
                    "status": "organized"
                },
                {
                    "filename": "photo.jpg",
                    "category": "Images",
                    "status": "organized"
                }
            ]

            generate_organization_report(results, report_path)

            self.assertTrue(report_path.exists())

            report = report_path.read_text(encoding="utf-8")

            self.assertIn("Total files scanned: 2", report)
            self.assertIn("Files organized: 2", report)
            self.assertIn("Documents: 1", report)
            self.assertIn("Images: 1", report)

    # Test 13: Count skipped and failed files
    def test_report_counts_skipped_and_failed(self):
        """Test skipped and failed file counts."""

        with tempfile.TemporaryDirectory() as temp_dir:
            report_path = Path(temp_dir) / "report.txt"

            results = [
                {
                    "filename": "notes.txt",
                    "category": "Documents",
                    "status": "organized"
                },
                {
                    "filename": "photo.jpg",
                    "category": "Images",
                    "status": "skipped"
                },
                {
                    "filename": "video.mp4",
                    "category": "Videos",
                    "status": "failed"
                }
            ]

            generate_organization_report(results, report_path)

            report = report_path.read_text(encoding="utf-8")

            self.assertIn("Total files scanned: 3", report)
            self.assertIn("Files organized: 1", report)
            self.assertIn("Files skipped: 1", report)
            self.assertIn("Files failed: 1", report)

    # Test 14: Generate an empty report
    def test_empty_report(self):
        """Test report generation with no files."""

        with tempfile.TemporaryDirectory() as temp_dir:
            report_path = Path(temp_dir) / "report.txt"

            generate_organization_report([], report_path)

            report = report_path.read_text(encoding="utf-8")

            self.assertIn("Total files scanned: 0", report)
            self.assertIn("No files were organized.", report)

    # Test 15: Check report ending message
    def test_report_contains_end_message(self):
        """Test that the report contains its ending message."""

        with tempfile.TemporaryDirectory() as temp_dir:
            report_path = Path(temp_dir) / "report.txt"

            generate_organization_report([], report_path)

            report = report_path.read_text(encoding="utf-8")

            self.assertIn("END OF REPORT", report)


if __name__ == "__main__":
    unittest.main()





