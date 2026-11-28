#!/usr/bin/env python3
"""Fit a straight-line trend to US birth rates and project to 2035.

Reads yearly birth rates (births per 1,000 people), fits a least-squares
line by hand, prints the trend and projected values, and saves a chart as
birth_rate.png.

Usage:
    pip install matplotlib
    python main.py

Reads: data/birth_rate.csv
Columns: year, births_per_1000, source

Source data: CDC National Center for Health Statistics (NCHS).
"""

import csv
import os
import sys

DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "data", "birth_rate.csv"
)
CHART_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "charts", "birth_rate.png"
)
PROJECT_TO = 2035


def load_data(path):
    """Return a sorted list of (year, rate) tuples. Empty on failure."""
    if not os.path.exists(path):
        print("Data file not found: %s" % path)
        print("Add rows to it and run again. See README.md for the format.")
        return []
    points = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            try:
                year = int(row["year"])
                rate = float(row["births_per_1000"])
            except (KeyError, TypeError, ValueError):
                continue
            points.append((year, rate))
    points.sort(key=lambda p: p[0])
    return points


def least_squares(points):
    """Return (slope, intercept) of the best-fit line, or None."""
    n = len(points)
    if n < 2:
        return None
    sum_x = sum(p[0] for p in points)
    sum_y = sum(p[1] for p in points)
    sum_xy = sum(p[0] * p[1] for p in points)
    sum_xx = sum(p[0] * p[0] for p in points)
    denom = n * sum_xx - sum_x * sum_x
    if denom == 0:
        return None
    slope = (n * sum_xy - sum_x * sum_y) / denom
    intercept = (sum_y - slope * sum_x) / n
    return slope, intercept


def main():
    points = load_data(DATA_FILE)
    if len(points) < 2:
        print("Need at least 2 data rows to fit a trend. Found %d." % len(points))
        return 0

    fit = least_squares(points)
    if fit is None:
        print("Could not fit a trend (all years identical?).")
        return 0
    slope, intercept = fit

    first_year = points[0][0]
    last_year = points[-1][0]

    print("US Birth Rate Trend")
    print("-" * 46)
    print("Data points: %d (%d-%d)" % (len(points), first_year, last_year))
    print("Trend: %.4f births per 1,000 per year" % slope)
    print("Fitted line: rate = %.4f * year + %.2f" % (slope, intercept))
    print("\nProjected values to %d:" % PROJECT_TO)
    for year in range(last_year + 1, PROJECT_TO + 1):
        print("  %d: %.2f" % (year, slope * year + intercept))

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nmatplotlib not installed -- skipping chart.")
        print("Install it with: pip install matplotlib")
        return 0

    actual_years = [p[0] for p in points]
    actual_rates = [p[1] for p in points]
    trend_years = list(range(first_year, PROJECT_TO + 1))
    trend_rates = [slope * y + intercept for y in trend_years]
    proj_years = list(range(last_year + 1, PROJECT_TO + 1))
    proj_rates = [slope * y + intercept for y in proj_years]

    plt.figure(figsize=(10, 6))
    plt.scatter(actual_years, actual_rates, color="#c1440e",
                label="Actual (CDC NCHS)", zorder=3)
    plt.plot(trend_years, trend_rates, "--", color="#14110f",
             label="Linear trend", zorder=2)
    plt.scatter(proj_years, proj_rates, facecolors="none",
                edgecolors="#14110f", marker="o", label="Projected", zorder=3)
    plt.title("US Birth Rate and Linear Projection to %d" % PROJECT_TO)
    plt.xlabel("Year")
    plt.ylabel("Births per 1,000 people")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    os.makedirs(os.path.dirname(CHART_FILE), exist_ok=True)
    plt.savefig(CHART_FILE, dpi=150)
    print("\nChart saved to %s" % CHART_FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
