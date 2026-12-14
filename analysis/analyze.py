"""Descriptive stats, one-way ANOVA, Tukey HSD, and the bar chart.

Reads data/results.csv, prints everything, and writes the same text to
analysis/summary.txt. Saves figures/collisions_by_range.png.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats  # noqa: E402
from statsmodels.stats.multicomp import pairwise_tukeyhsd  # noqa: E402

from src import config  # noqa: E402

ALPHA = 0.05


def build_summary(df):
    order = [name for name, _ in config.CONDITIONS]
    lines = []

    lines.append("SENSOR RANGE VS. COLLISION RATE - ANALYSIS SUMMARY")
    lines.append("=" * 52)
    lines.append(f"Trials: {len(df)}  (source: {config.RESULTS_CSV.name})")
    lines.append("")

    # ---- descriptive statistics
    lines.append("Descriptive statistics (collisions per trial)")
    lines.append("-" * 52)
    header = (f"{'condition':<9}{'range':>6}{'n':>5}{'mean':>8}{'std':>8}"
              f"{'min':>6}{'max':>6}{'median':>8}{'goal %':>8}")
    lines.append(header)
    for name in order:
        sub = df[df["condition"] == name]
        col = sub["collisions"]
        lines.append(
            f"{name:<9}{sub['sensor_range'].iloc[0]:>6.1f}{len(sub):>5}"
            f"{col.mean():>8.3f}{col.std():>8.3f}{col.min():>6}{col.max():>6}"
            f"{col.median():>8.1f}{100 * sub['reached_goal'].mean():>8.1f}"
        )
    lines.append("")

    # ---- one-way ANOVA
    groups = [df.loc[df["condition"] == name, "collisions"] for name in order]
    f_stat, p_value = stats.f_oneway(*groups)
    lines.append("One-way ANOVA (collisions by sensor range)")
    lines.append("-" * 52)
    lines.append(f"F = {f_stat:.4f}, p = {p_value:.6g}")
    if p_value < ALPHA:
        lines.append(f"Result: significant at alpha = {ALPHA}.")
    else:
        lines.append(f"Result: not significant at alpha = {ALPHA}.")
    lines.append("")

    # ---- Tukey HSD (only if the ANOVA is significant)
    if p_value < ALPHA:
        tukey = pairwise_tukeyhsd(endog=df["collisions"],
                                  groups=df["condition"], alpha=ALPHA)
        lines.append("Tukey HSD post-hoc test")
        lines.append("-" * 52)
        lines.append(str(tukey))
    else:
        lines.append("Tukey HSD not run (ANOVA p >= 0.05).")

    return "\n".join(lines)


def make_bar_chart(df, path):
    order = [name for name, _ in config.CONDITIONS]
    ranges = {name: rng for name, rng in config.CONDITIONS}
    means = [df.loc[df["condition"] == n, "collisions"].mean() for n in order]
    stds = [df.loc[df["condition"] == n, "collisions"].std() for n in order]
    labels = [f"{n.capitalize()}\n({ranges[n]} m)" for n in order]

    fig, ax = plt.subplots(figsize=(6, 4.5), facecolor="white")
    ax.bar(labels, means, yerr=stds, capsize=6, color="#4C78A8",
           edgecolor="none", error_kw={"elinewidth": 1.2})
    ax.set_ylabel("Collisions per trial (mean ± SD)")
    ax.set_xlabel("Maximum sensor range")
    ax.set_title("Collisions by Sensor Range")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()

    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=200)
    plt.close(fig)


def main():
    df = pd.read_csv(config.RESULTS_CSV)
    summary = build_summary(df)

    print(summary)
    config.SUMMARY_TXT.write_text(summary + "\n")
    make_bar_chart(df, config.BAR_CHART_PNG)

    print(f"\nSummary written to {config.SUMMARY_TXT}")
    print(f"Bar chart saved to {config.BAR_CHART_PNG}")


if __name__ == "__main__":
    main()
