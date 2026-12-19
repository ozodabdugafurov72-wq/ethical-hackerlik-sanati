"""Verify the published PDF against its recorded SHA-256 (not editorial quality)."""
from pathlib import Path
import hashlib
import hmac
import re
import sys

PDF_NAME = "Ethical_Hackerlik_Sanati_320_Bet_TUZATILGAN_2026.pdf"

def verify(root: Path) -> bool:
    lines = (root / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines()
    if len(lines) != 1:
        return False
    match = re.fullmatch(r"([a-fA-F0-9]{64})  " + re.escape(PDF_NAME), lines[0])
    if not match:
        return False
    path = root / PDF_NAME
    if not path.is_file() or path.is_symlink():
        return False
    with path.open("rb") as source:
        digest = hashlib.file_digest(source, "sha256").hexdigest()
    return hmac.compare_digest(digest, match.group(1).lower())

if __name__ == "__main__":
    try:
        ok = verify(Path(__file__).resolve().parent)
    except (OSError, UnicodeError):
        ok = False
    print("PDF_SHA256=PASS" if ok else "PDF_SHA256=FAIL")
    sys.exit(0 if ok else 1)
