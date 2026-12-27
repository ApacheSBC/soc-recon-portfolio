"""Regression tests for the offline documentation verifier."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from scripts.verify_portfolio import ROOT, safe_path, verify


class VerifyPortfolioTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for folder in ("Recon", "docs"):
            shutil.copytree(ROOT / folder, self.root / folder)
        shutil.copyfile(ROOT / "README.md", self.root / "README.md")

    def change(self, name, mutate):
        path = self.root / "docs" / name
        document = json.loads(path.read_text())
        mutate(document)
        path.write_text(json.dumps(document))

    def test_complete_repository(self):
        self.assertEqual(verify(self.root), (27, 7))

    def test_duplicate_evidence_id(self):
        self.change("evidence-index.json", lambda d: d["evidence"][0].update(id=d["evidence"][1]["id"]))
        with self.assertRaisesRegex(ValueError, "Duplicate or missing evidence"):
            verify(self.root)

    def test_missing_evidence(self):
        entry = json.loads((self.root / "docs/evidence-index.json").read_text())["evidence"][0]
        (self.root / entry["path"]).unlink()
        with self.assertRaisesRegex(ValueError, "missing evidence file"):
            verify(self.root)

    def test_changed_evidence(self):
        entry = json.loads((self.root / "docs/evidence-index.json").read_text())["evidence"][0]
        (self.root / entry["path"]).write_bytes(b"synthetic test corruption")
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            verify(self.root)

    def test_untracked_evidence(self):
        (self.root / "Recon" / "synthetic.txt").write_text("test")
        with self.assertRaisesRegex(ValueError, "inventory does not match"):
            verify(self.root)

    def test_path_traversal(self):
        with self.assertRaisesRegex(ValueError, "Unsafe"):
            safe_path(self.root, "../outside")

    def test_invalid_finding_reference(self):
        self.change("findings.json", lambda d: d["findings"][0].update(evidence_ids=["E99"]))
        with self.assertRaisesRegex(ValueError, "Invalid evidence reference"):
            verify(self.root)

    def test_duplicate_finding_id(self):
        self.change("findings.json", lambda d: d["findings"][0].update(id=d["findings"][1]["id"]))
        with self.assertRaisesRegex(ValueError, "Duplicate or missing finding"):
            verify(self.root)

    def test_invalid_confidence(self):
        self.change("findings.json", lambda d: d["findings"][0].update(confidence="confirmed"))
        with self.assertRaisesRegex(ValueError, "Invalid confidence"):
            verify(self.root)

    def test_broken_local_link(self):
        doc = self.root / "README.md"
        doc.write_text(doc.read_text() + "\n[Missing](docs/not-here.md)\n")
        with self.assertRaisesRegex(ValueError, "Missing local link"):
            verify(self.root)


if __name__ == "__main__":
    unittest.main()
