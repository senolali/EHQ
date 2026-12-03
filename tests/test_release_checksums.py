import hashlib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ReleaseChecksumTests(unittest.TestCase):
    def test_public_data_files_match_published_checksums(self):
        lines = (ROOT / "data" / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines()
        for line in filter(None, (x.strip() for x in lines)):
            expected, rel = line.split(maxsplit=1)
            actual = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
            self.assertEqual(actual, expected, rel)

    def test_bundled_dataset_is_byte_identical_to_release(self):
        bundled = ROOT / "src" / "ehq" / "resources" / "project" / "data" / "releases" / "EHQ-3000.json"
        release = ROOT / "data" / "releases" / "EHQ-3000.json"
        self.assertEqual(bundled.read_bytes(), release.read_bytes())


if __name__ == "__main__":
    unittest.main()
