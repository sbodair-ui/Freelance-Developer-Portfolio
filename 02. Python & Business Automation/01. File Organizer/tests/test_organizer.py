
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


    def test_empty_report(self):
        """Test report generation with no files."""

        with tempfile.TemporaryDirectory() as temp_dir:
            report_path = Path(temp_dir) / "report.txt"

            generate_organization_report([], report_path)

            report = report_path.read_text(encoding="utf-8")

            self.assertIn("Total files scanned: 0", report)
            self.assertIn("No files were organized.", report)


    def test_report_contains_end_message(self):
        """Test that the report contains its ending message."""

        with tempfile.TemporaryDirectory() as temp_dir:
            report_path = Path(temp_dir) / "report.txt"

            generate_organization_report([], report_path)

            report = report_path.read_text(encoding="utf-8")

            self.assertIn("END OF REPORT", report)


if __name__ == "__main__":
    unittest.main()




