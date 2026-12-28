import subprocess, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

class TestLite(unittest.TestCase):
    def test_lite_decimal_pnl(self):
        res = subprocess.run([sys.executable, str(ROOT / "indie_pnl_lite.py"), str(ROOT / "samples" / "transactions_2026.csv")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0)
        self.assertIn("25887.48", res.stdout)
        self.assertIn("Not tax, accounting, or legal advice", res.stdout)

if __name__ == "__main__":
    unittest.main()
