"""Reproduce the Dataset A outcome counts and credit summaries."""

import argparse
import csv
from pathlib import Path
from statistics import median

import matplotlib.pyplot as plt

OUTCOMES = ("Dropout", "Enrolled", "Graduate")
APPROVED = "Curricular units 1st sem (approved)"
COLORS = ("#8c1d18", "#c9a227", "#1f3b57")


def read_groups(path):
    groups = {label: [] for label in OUTCOMES}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        dialect = csv.Sniffer().sniff(stream.read(8192), delimiters=",;")
        stream.seek(0)
        for row in csv.DictReader(stream, dialect=dialect):
            groups[row["Target"].strip()].append(int(row[APPROVED]))
    return groups


def outcome_chart(groups, destination):
    total = sum(len(values) for values in groups.values())
    fig, axis = plt.subplots(figsize=(8, 2.6), layout="constrained")
    left = 0.0
    for label, color in zip(OUTCOMES, COLORS):
        count = len(groups[label])
        share = count / total
        axis.barh(0, share, left=left, color=color, edgecolor="white")
        axis.text(left + share / 2, 0, f"{label}\n{count:,} ({share:.1%})",
                  color="#182015" if label == "Enrolled" else "white",
                  ha="center", va="center")
        left += share
    axis.set(yticks=[], xlim=(0, 1), xlabel="Share of student records",
             title=f"Academic outcome mix (UCI 697, n={total:,})")
    axis.xaxis.set_major_formatter(plt.matplotlib.ticker.PercentFormatter(1))
    fig.savefig(destination / "outcome-mix.png", dpi=170)
    plt.close(fig)


def credit_chart(groups, destination):
    fig, axis = plt.subplots(figsize=(7, 4), layout="constrained")
    boxes = axis.boxplot(list(groups.values()), patch_artist=True, showfliers=False,
                         medianprops={"color": "#ffffff", "linewidth": 2})
    for box, color in zip(boxes["boxes"], COLORS):
        box.set_facecolor(color)
    axis.set(xticks=range(1, 4), xticklabels=list(groups),
             ylabel="First-semester units approved",
             title="First-semester credits by recorded outcome")
    fig.savefig(destination / "first-semester-credits.png", dpi=170)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--out", type=Path, default=Path("generated"))
    args = parser.parse_args()
    groups = read_groups(args.csv)
    args.out.mkdir(parents=True, exist_ok=True)
    print("Outcome\tRecords\tMedian approved units")
    for label, values in groups.items():
        print(f"{label}\t{len(values):,}\t{median(values):g}")
    outcome_chart(groups, args.out)
    credit_chart(groups, args.out)


if __name__ == "__main__":
    main()
