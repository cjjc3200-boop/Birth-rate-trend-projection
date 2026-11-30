# Birth Rate Trend Projection

Fits a straight-line trend to 34 years of US birth rates (1990–2023) and projects it forward to **2035**.

![US birth rate and linear projection to 2035](charts/birth_rate.png)

## What it shows

US birth rates fell from **16.7 per 1,000 people in 1990 to 10.7 in 2023** — a decline of roughly 36%. The fitted trend falls about **0.15 per 1,000 each year**, which projects to **~9.2 by 2035** if the recent pattern continues.

Note the plateau: the steep decline of 2007–2020 has flattened since. A straight line can't capture that, which is exactly why the projection is labelled a baseline, not a forecast.

## How it works

1. Reads yearly birth rates from `data/birth_rate.csv` (real CDC NCHS data, 1990–2023).
2. Fits a straight line with a **hand-written least-squares** function — no numpy or pandas:

   ```
   slope     = (n*Σxy - Σx*Σy) / (n*Σx² - (Σx)²)
   intercept = (Σy - slope*Σx) / n
   ```

3. Prints the trend and the projected value for every year through 2035.
4. Saves `charts/birth_rate.png` — actual points as filled dots, trend as a dashed line, projections as open circles.

## How to run it

```bash
pip install matplotlib
python main.py
```

Python 3.7+. `matplotlib` is the only dependency; the trend math is pure standard library. If the data file has fewer than 2 rows, it says so and stops.

## Data source

**Birth rates come from the CDC's National Center for Health Statistics (NCHS)**, National Vital Statistics System — [cdc.gov/nchs](https://www.cdc.gov/nchs/). The per-1,000 figures are NCHS crude birth rates.

> A note on sources: some aggregator sites report a 2023 birth rate near 12.0. That is a *different measure* (or an unadjusted estimate). NCHS's own published crude birth rate for 2023 is **10.7**, and NCHS is the primary source, so this project uses NCHS figures throughout.

## File format

`data/birth_rate.csv` — one row per year:

```
year,births_per_1000,source
```

## Files

```
Birth-rate-trend-projection/
├── README.md
├── main.py
├── charts/
│   └── birth_rate.png
└── data/
    └── birth_rate.csv
```
