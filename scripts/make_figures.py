"""Draw the report figures from the committed pool and grid results.

Writes pool_composition.png.

Example:
  python3 scripts/make_figures.py
"""
import argparse
import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
POOLS = ("C0", "C1_50", "C3")
DPI = 300


def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def pool_composition(pool_stats, out):
    rows = {r["pool_name"]: r for r in read_rows(pool_stats)}
    fig, axes = plt.subplots(len(POOLS), 1, figsize=(3.4, 4.2), sharex=True)
    for ax, pool in zip(axes, POOLS):
        counts = json.loads(rows[pool]["source_counts"])
        heights = sorted(counts.values(), reverse=True)
        ax.bar(range(len(heights)), heights)
        ax.set_title(f"{pool} ({rows[pool]['total']} records)", fontsize=9)
    axes[-1].set_xlabel("Development task")
    fig.supylabel("Times in pool")
    fig.tight_layout()
    fig.savefig(out, dpi=DPI)
    plt.close(fig)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "figures", help="folder for the PNG files")
    args = parser.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)

    pool_composition(ROOT / "pools" / "grid" / "pool_stats.csv", args.out / "pool_composition.png")
    print(args.out / "pool_composition.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
