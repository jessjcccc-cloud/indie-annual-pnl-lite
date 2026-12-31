import subprocess, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

class TestLite(unittest.TestCase):
    def test_lite_decimal_pnl(self):
        res = subprocess.run([sys.executable, str(ROOT / "indie_pnl_lite.py"), str(ROOT / "samples" / "transactions_2026.csv")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0)
        self.assertIn("25887.48", res.stdout)
        self.assertIn("Not tax, accounting, or legal advice", res.stdout)


    def test_utf8_bom_and_currency_format(self) -> None:
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "bom.csv"
            p.write_bytes('\ufeffamount_usd\n"$1,000.00"\n(50.25)\n'.encode("utf-8"))
            res = subprocess.run([sys.executable, str(ROOT / "indie_pnl_lite.py"), str(p)], capture_output=True, text=True, check=False)
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertIn("Net Profit: $949.75", res.stdout)

if __name__ == "__main__":
    unittest.main()
