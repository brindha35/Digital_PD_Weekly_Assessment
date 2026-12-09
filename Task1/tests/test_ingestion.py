
import unittest
from pathlib import Path

from app.hashing import calculate_file_hash
from app.chunking import create_chunks
from app.metadata import add_metadata


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


class TestIngestion(unittest.TestCase):

    def test_sample_files_exist(self):
        files = [
            file for file in DATA_DIR.rglob("*")
            if file.is_file()
        ]

        self.assertGreaterEqual(len(files), 4)

    def test_hashing(self):
        sample_file = next(
            file for file in DATA_DIR.rglob("*")
            if file.is_file()
        )

        file_hash = calculate_file_hash(sample_file)

        self.assertEqual(len(file_hash), 64)

    def test_chunking(self):
        documents = [{
            "text": "This is a sample document for testing.",
            "source": "sample.pdf",
            "page_or_section": "Page 1"
        }]

        chunks = create_chunks(documents)

        self.assertGreater(len(chunks), 0)
        self.assertEqual(chunks[0]["source"], "sample.pdf")

    def test_metadata(self):
        chunks = [{
            "text": "Sample text",
            "source": "sample.pdf",
            "page_or_section": "Page 1"
        }]

        result = add_metadata(chunks)

        self.assertIn("created_date", result[0])
        self.assertIn("last_synced_at", result[0])
        self.assertIn("allowed_roles", result[0])


if __name__ == "__main__":
    unittest.main()
