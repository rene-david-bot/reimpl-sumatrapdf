import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from docspark.preview import read_preview


class PreviewTests(unittest.TestCase):
    def test_text_preview_normalizes_whitespace(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.txt"
            path.write_text("Hello\n\n  World", encoding="utf-8")
            self.assertEqual(read_preview(path), "Hello World")

    def test_text_preview_respects_max_chars(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.txt"
            path.write_text("x" * 1000, encoding="utf-8")
            self.assertEqual(len(read_preview(path, max_chars=120)), 120)

    def test_epub_preview_extracts_html(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "book.epub"
            with ZipFile(path, "w") as zf:
                zf.writestr("OEBPS/chapter1.xhtml", "<h1>Intro</h1><p>Readable text.</p>")
            preview = read_preview(path)
            self.assertIn("Intro", preview)
            self.assertIn("Readable text.", preview)

    def test_cbz_preview_lists_images(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "comic.cbz"
            with ZipFile(path, "w") as zf:
                zf.writestr("001.png", b"fake")
                zf.writestr("002.jpg", b"fake")
            preview = read_preview(path)
            self.assertIn("2 image pages", preview)
            self.assertIn("001.png", preview)

    def test_binary_format_message(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "file.pdf"
            path.write_bytes(b"%PDF-1.4")
            preview = read_preview(path)
            self.assertIn("PDF recognized", preview)


if __name__ == "__main__":
    unittest.main()
