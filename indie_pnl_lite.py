#!/usr/bin/env python3
"""MIT Lite: Indie P&L Quick Decimal Summarizer (Not tax, accounting, or legal advice)."""
from __future__ import annotations
import argparse, csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

Q2 = Decimal("0.01")


def parse_amount(raw: str | None) -> Decimal:
    s = str(raw or "0").strip().replace("$", "").replace(",", "").replace(" ", "")
    if s.startswith("(") and s.endswith(")"):
        s = "-" + s[1:-1]
    return Decimal(s or "0")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Lite offline Indie P&L Decimal summarizer (Not tax, accounting, or legal advice).")
    ap.add_argument("csv_file", help="Path to transactions CSV with amount_usd column.")
    args = ap.parse_args(argv)
    rev, exp = Decimal("0"), Decimal("0")
    with Path(args.csv_file).open("r", encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            amt = parse_amount(row["amount_usd"])
            if amt > 0:
                rev += amt
            else:
                exp += abs(amt)
    rev_q = rev.quantize(Q2, rounding=ROUND_HALF_UP)
    exp_q = exp.quantize(Q2, rounding=ROUND_HALF_UP)
    net = (rev - exp).quantize(Q2, rounding=ROUND_HALF_UP)
    print("DISCLAIMER: Not tax, accounting, or legal advice.")
    print("Revenue: $" + str(rev_q) + " | Expenses: $" + str(exp_q) + " | Net Profit: $" + str(net))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
