"""Offline turnover ranking and reconciliation using synthetic data only."""
import argparse

PRIMARY = [
    ("SIM-04", 81), ("SIM-08", 48), ("SIM-01", 120),
    ("SIM-12", 13), ("SIM-06", 69), ("SIM-09", 42),
    ("SIM-03", 95), ("SIM-11", 15), ("SIM-02", 106),
    ("SIM-05", 81), ("SIM-10", 28), ("SIM-07", 56),
]
REFERENCE_TOP10 = [
    ("SIM-01", 120), ("SIM-02", 106), ("SIM-03", 95),
    ("SIM-04", 81), ("SIM-05", 81), ("SIM-06", 69),
    ("SIM-07", 56), ("SIM-08", 48), ("SIM-09", 42),
    ("SIM-10", 28),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mismatch", action="store_true")
    args = parser.parse_args()
    primary = PRIMARY.copy()
    if args.mismatch:
        primary[2] = ("SIM-01", 118)
    ids = [symbol for symbol, _ in primary]
    if len(ids) != len(set(ids)) or any(turnover < 0 for _, turnover in primary):
        raise SystemExit("WITHHELD: invalid primary extract")
    ranked = sorted(primary, key=lambda row: (-row[1], row[0]))[:10]
    if ranked != REFERENCE_TOP10:
        raise SystemExit("WITHHELD: primary and reference top 10 disagree")
    print("Synthetic data | top 10 reconciled | arbitrary turnover units")
    for rank, (name, turnover) in enumerate(ranked, start=1):
        print(f"{rank:2d}  {name}  {turnover:3d}")


if __name__ == "__main__":
    main()
