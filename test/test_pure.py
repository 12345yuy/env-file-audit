import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from env_file_audit import parse_env, find_duplicates

class TestParse(unittest.TestCase):
    def test_duplicates_and_empty(self):
        keys, empty, bad = parse_env("A=1\nB=\nA=2\nC=3\n")
        self.assertEqual(find_duplicates(keys), ["A"])
        self.assertEqual(empty, ["B"]); self.assertEqual(bad, [])
    def test_malformed_and_comments(self):
        keys, empty, bad = parse_env("# note\n\nBADLINE\nX=ok\n")
        self.assertEqual(keys, ["X"]); self.assertEqual(bad, [3])
    def test_export_prefix_and_quotes(self):
        keys, empty, bad = parse_env('export A="1"\nB=""\n')
        self.assertEqual(keys, ["A", "B"]); self.assertEqual(empty, ["B"])
    def test_values_never_returned(self):
        keys, empty, bad = parse_env("SECRET=hunter2\n")
        self.assertEqual(keys, ["SECRET"])
        self.assertNotIn("hunter2", repr((keys, empty, bad)))

if __name__ == "__main__":
    unittest.main()
