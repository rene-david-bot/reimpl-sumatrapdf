import json
import tempfile
import unittest
from pathlib import Path

from docspark.core import DocSparkCore


class CoreTests(unittest.TestCase):
    def test_inspect_missing_file(self):
        core = DocSparkCore()
        with self.assertRaises(FileNotFoundError):
            core.inspect("missing.pdf")

    def test_inspect_returns_metadata(self):
        core = DocSparkCore()
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "guide.txt"
            f.write_text("alpha beta gamma", encoding="utf-8")
            data = core.inspect(str(f))
            self.assertEqual(data["file_format"], "text")
            self.assertEqual(data["title"], "guide")
            self.assertGreater(data["size_bytes"], 0)

    def test_save_position_creates_catalog(self):
        core = DocSparkCore()
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / "book.pdf"
            doc.write_bytes(b"%PDF-1.4")
            catalog = Path(tmp) / "catalog.json"
            data = core.save_position(str(doc), str(catalog), page=3, total_pages=10)
            self.assertEqual(data["state"]["page"], 3)
            payload = json.loads(catalog.read_text(encoding="utf-8"))
            self.assertEqual(len(payload), 1)

    def test_save_position_clamps_bounds(self):
        core = DocSparkCore()
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / "book.pdf"
            doc.write_bytes(b"%PDF-1.4")
            catalog = Path(tmp) / "catalog.json"
            data = core.save_position(str(doc), str(catalog), page=999, total_pages=12)
            self.assertEqual(data["state"]["page"], 12)

    def test_save_position_normalizes_total_pages(self):
        core = DocSparkCore()
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / "book.pdf"
            doc.write_bytes(b"%PDF-1.4")
            catalog = Path(tmp) / "catalog.json"
            data = core.save_position(str(doc), str(catalog), page=0, total_pages=0)
            self.assertEqual(data["state"]["total_pages"], 1)
            self.assertEqual(data["state"]["page"], 1)
            self.assertEqual(data["state"]["progress"], 0.0)

    def test_get_saved_position(self):
        core = DocSparkCore()
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / "story.pdf"
            doc.write_bytes(b"%PDF-1.4")
            catalog = Path(tmp) / "catalog.json"
            core.save_position(str(doc), str(catalog), page=2, total_pages=5)
            state = core.get_saved_position(str(doc), str(catalog))
            self.assertEqual(state["page"], 2)
            self.assertAlmostEqual(state["progress"], 0.25)

    def test_get_saved_position_none_for_unknown_doc(self):
        core = DocSparkCore()
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / "story.pdf"
            doc.write_bytes(b"%PDF-1.4")
            catalog = Path(tmp) / "catalog.json"
            state = core.get_saved_position(str(doc), str(catalog))
            self.assertIsNone(state)

    def test_invalid_view_mode_falls_back(self):
        core = DocSparkCore()
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / "guide.pdf"
            doc.write_bytes(b"%PDF-1.4")
            catalog = Path(tmp) / "catalog.json"
            data = core.save_position(
                str(doc),
                str(catalog),
                page=2,
                total_pages=10,
                view_mode="totally-unknown",
            )
            self.assertEqual(data["state"]["view_mode"], "continuous")


if __name__ == "__main__":
    unittest.main()
