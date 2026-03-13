import unittest

from docspark.intake import UnsupportedDocumentError, infer_format, supported_extensions


class IntakeTests(unittest.TestCase):
    def test_infer_format_case_insensitive(self):
        self.assertEqual(infer_format("Manual.PDF"), "pdf")

    def test_infer_format_alias(self):
        self.assertEqual(infer_format("scan.DJV"), "djvu")

    def test_unsupported_raises(self):
        with self.assertRaises(UnsupportedDocumentError):
            infer_format("archive.exe")

    def test_supported_extensions_contains_expected(self):
        exts = supported_extensions()
        for ext in (".pdf", ".epub", ".cbz", ".djvu"):
            self.assertIn(ext, exts)


if __name__ == "__main__":
    unittest.main()
