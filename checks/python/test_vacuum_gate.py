"""VD14. Inject changes in memory only. Never alter the accepted evidence."""
import unittest
from pathlib import Path
from unittest.mock import patch
import publish
import vacuum_records


class VacuumGate(unittest.TestCase):
    def test_sample(self):
        read = Path.read_bytes
        target = vacuum_records.data/"damped.csv"
        with patch.object(Path,"read_bytes",lambda p: read(p)+(b"1" if p==target else b"")):
            with self.assertRaisesRegex(ValueError,"damped.csv"):
                vacuum_records.verify_vacuum()

    def test_claim(self):
        publish.exact,publish.counts = publish.sources()
        read = Path.read_text
        # Include the handoff and each subsequent registered vacuum report.
        for name in publish.ledger:
            if not name.startswith("M31-vacuum-"):
                continue
            for suffix in (".md",".tex"):
                target = publish.docs/(name+suffix)
                def edited(path):
                    return read(path)+("Additional claim." if path==target else "")
                with self.subTest(target=target), patch.object(Path,"read_text",edited):
                    with self.assertRaisesRegex(ValueError,"unregistered change in "+name+suffix):
                        publish.gate()


if __name__=="__main__":
    unittest.main()
