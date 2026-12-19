import unittest
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from verify_pdf import verify, PDF_NAME

class VerifyPdfTest(unittest.TestCase):
    def test_matches_then_detects_changed_bytes(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            pdf = root / PDF_NAME
            pdf.write_bytes(b"test fixture")
            (root / "SHA256SUMS.txt").write_text(hashlib.sha256(pdf.read_bytes()).hexdigest()+"  "+PDF_NAME+"\n")
            self.assertTrue(verify(root))
            pdf.write_bytes(b"changed fixture")
            self.assertFalse(verify(root))

    def test_rejects_wrong_manifest_name_or_duplicate(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            pdf = root / PDF_NAME
            pdf.write_bytes(b"fixture")
            sha = hashlib.sha256(pdf.read_bytes()).hexdigest()
            manifest = root / "SHA256SUMS.txt"
            manifest.write_text(sha+"  ../other.pdf\n")
            self.assertFalse(verify(root))
            manifest.write_text((sha+"  "+PDF_NAME+"\n")*2)
            self.assertFalse(verify(root))

if __name__ == "__main__":
    unittest.main()
