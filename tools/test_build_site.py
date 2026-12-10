"""Fast, dependency-free tests of the Pages assembler."""
import tempfile
import unittest
from pathlib import Path

from build_site import CSS, JS, build, enhance


class BuildSiteTest(unittest.TestCase):
    def test_preserves_every_original_byte(self):
        original = '<html><head></head><body>ζ(s) = 0 · 中文</body></html>\n'.encode()
        result = enhance(original)
        self.assertEqual(result.replace(CSS, b"").replace(JS, b""), original)
        self.assertIn(CSS + b"</head>", result)
        self.assertIn(JS + b"</body>", result)

    def test_rejects_invalid_or_already_enhanced_input(self):
        for data in (b"", b"<head></head><body>", b"<head>" + CSS + b"</head><body></body>"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                enhance(data)

    def test_copies_the_complete_static_site(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source"
            source.mkdir()
            assets = root / "web"
            assets.mkdir()
            original = b"<html><head></head><body>proof</body></html>"
            for name in ("index.html", "reader.html"):
                (source / name).write_bytes(original)
            (source / "journal.html").write_bytes(b"unchanged journal")
            (source / "vendor").mkdir()
            (source / "vendor" / "test.js").write_bytes(b"original")
            for name in ("mobile-reader.css", "mobile-reader.js"):
                (assets / name).write_bytes(b"local asset")
            out = root / "_site"
            build(source, out, assets)
            self.assertEqual((out / "index.html").read_bytes(), enhance(original))
            self.assertEqual((out / "reader.html").read_bytes(), enhance(original))
            self.assertEqual((out / "journal.html").read_bytes(), b"unchanged journal")
            self.assertEqual((out / "vendor" / "test.js").read_bytes(), b"original")
            self.assertEqual((out / "mobile-reader.js").read_bytes(), b"local asset")
            self.assertTrue((out / ".nojekyll").exists())
            self.assertEqual((source / "index.html").read_bytes(), original)
            with self.assertRaises(FileExistsError):
                build(source, out, assets)

    def test_rejects_mismatched_readers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_bytes(b"one")
            (root / "reader.html").write_bytes(b"two")
            with self.assertRaises(ValueError):
                build(root, root.parent / ("output-" + root.name))


if __name__ == "__main__":
    unittest.main()
