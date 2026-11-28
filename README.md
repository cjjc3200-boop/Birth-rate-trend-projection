# Birth Rate Trend Projection

A small Python script that fits a straight-line trend to US birth rates and projects forward to **2035**.

## How it works

1. Reads yearly birth rates from `data/birth_rate.csv`.
2. Fits a straight line through the points using a **hand-written least-squares** function (no numpy or pandas) — the standard closed form:

   ```
   slope     = (n*Σxy - Σx*Σy) / (n*Σx² - (Σx)²)
   intercept = (Σy - slope*Σx) / n
   ```

3. Prints the fitted trend and the projected value for every year from the last data year up to 2035.
4. Saves a chart to `birth_rate.png` — actual points as dots, the trend as a dashed line, projections as open circles.

If the file has fewer than 2 rows, it says so and stops.

## How to run it

```bash
pip install matplotlib
python main.py
```

Python 3.7+. `matplotlib` is the only dependency; the trend math itself is pure standard library.

## Where the data comes from

**Birth rates (births per 1,000 people) are published by the CDC's National Center for Health Statistics (NCHS).** Look for their annual birth/natality data and provisional reports at [cdc.gov/nchs](https://www.cdc.gov/nchs/). Put one row per year into the CSV.

## File format

`data/birth_rate.csv` — one row per year, with this header:

```
year,births_per_1000,source
```

Example row:

```
2015,12.4,CDC NCHS
```

## Files

```
Birth-rate-trend-projection/
├── README.md
├── main.py
└── data/
    └── birth_rate.csv
```

Running the script also produces `birth_rate.png` in the project folder.
